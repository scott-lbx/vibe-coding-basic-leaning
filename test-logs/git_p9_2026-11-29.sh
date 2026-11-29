#!/usr/bin/env bash
# 重現 conflict-rebase、conflict-stash 卡：rebase 中途因衝突停下、--continue、--skip、--abort；
# 對照 merge 與 rebase 的衝突標記（ours／theirs 相反）；stash pop 衝突後 stash 不會被刪。
# 環境：Git Bash。跳過系統與使用者 gitconfig（GIT_CONFIG_NOSYSTEM、暫用 global）；
# 遠端用本機 bare repo，不連網路。commit 時間固定，讓代號每次都一樣。
# GIT_EDITOR 換成 echo，只印出「編輯器被打開了」，不會真的開編輯器。
# 用法：bash test-logs/git_p9_2026-11-29.sh <暫存資料夾>/gitlab-p9 2>&1 | sed 去掉 \x1b[K、把 \r 換成換行、把暫存路徑換成 <tmp> > test-logs/git_p9_2026-11-29.log
set -u
W="$1"
rm -rf "$W"; mkdir -p "$W"
export GIT_CONFIG_NOSYSTEM=1
export GIT_CONFIG_GLOBAL="$W/gitconfig"
export GIT_AUTHOR_DATE="2026-11-29T10:00:00+08:00"
export GIT_COMMITTER_DATE="2026-11-29T10:00:00+08:00"
export GIT_EDITOR='echo "（編輯器被打開，確認 commit 訊息）"'
git config --global user.name tester
git config --global user.email tester@example.invalid
git config --global init.defaultBranch main
git config --global core.autocrlf false
cd "$W"
echo "### git version"; git --version

git init -q a && cd a
echo "樓層數：4" > README.md
echo "面積：100" > notes.txt
git add . && git commit -qm "初始版本"
git switch -qc feature
echo "樓層數：6" > README.md && git commit -qam "改成 6 層"
echo "面積：120" > notes.txt && git commit -qam "面積改 120"
git switch -q main
echo "樓層數：8" > README.md && git commit -qam "改成 8 層"
echo "面積：150" > notes.txt && git commit -qam "面積改 150"
git switch -q feature
git init -q --bare ../remote.git
git remote add origin ../remote.git && git push -q -u origin feature
ORIG=$(git rev-parse HEAD)
echo '$ git log --oneline --graph --all'
git log --oneline --graph --all

echo; echo "### 1 對照：在 feature 上 git merge main，HEAD 那半是 feature 自己的"
echo '$ git merge main'
git merge main
echo "--- README.md 內容："; cat README.md
echo '$ git merge --abort'
git merge --abort

echo; echo "### 2 在 feature 上 git rebase main：第一筆就停下"
echo '$ git rebase main'
git rebase main
echo '$ git status'
git status
echo "--- README.md 內容（HEAD 那半變成 main 的 8）："; cat README.md

echo; echo "### 3 還沒解完就 --continue"
echo '$ git rebase --continue'
git rebase --continue

echo; echo "### 4 解完 README.md、git add、git rebase --continue：第二筆又停下"
echo "樓層數：6" > README.md
echo '$ git add README.md'
git add README.md
echo '$ git rebase --continue'
git rebase --continue
echo "--- notes.txt 內容："; cat notes.txt
echo '$ git status'
git status

echo; echo "### 5 git rebase --skip：跳過這一筆（面積改 120 不要了）"
echo '$ git rebase --skip'
git rebase --skip
echo '$ git log --oneline --graph --all'
git log --oneline --graph --all
echo "--- README.md、notes.txt 內容："; cat README.md notes.txt
echo "--- feature 之前 push 過，rebase 後歷史改寫了，直接 push 會被拒"
echo '$ git push'
git push 2>&1 | grep -v '^hint:'

echo; echo "### 6 git rebase --abort：回到 rebase 之前"
git reset -q --hard "$ORIG"
echo '$ git log --oneline'
git log --oneline
echo '$ git rebase main'
git rebase main >/dev/null 2>&1; echo "（停在衝突，輸出同第 2 段，略）"
echo '$ git rebase --abort'
git rebase --abort
echo '$ git status'
git status
echo '$ git log --oneline'
git log --oneline
cd ..

echo; echo "### 7 git stash pop 有衝突：檔案出現衝突標記，stash 留著"
git init -q b && cd b
echo "樓層數：4" > README.md && git add README.md && git commit -qm "初始版本"
echo "樓層數：6" > README.md
echo '$ git stash'
git stash
echo "樓層數：8" > README.md && git commit -qam "改成 8 層"
echo '$ git stash pop'
git stash pop
echo "--- 結束碼：$?"
echo '$ git stash list'
git stash list
echo "--- README.md 內容："; cat README.md

echo; echo "### 8 解完：git add 或 git restore --staged，再手動 git stash drop"
echo "樓層數：6" > README.md
echo '$ git add README.md'
git add README.md
echo '$ git status'
git status
echo '$ git restore --staged README.md'
git restore --staged README.md
echo '$ git status --short'
git status --short
echo '$ git stash list'
git stash list
echo '$ git stash drop'
git stash drop
echo '$ git stash list（空的）'
git stash list

echo; echo "### 9 另一種：同一個檔還有沒存的修改，pop 直接拒絕"
git restore README.md
echo "樓層數：6" > README.md && git stash -q
echo "樓層數：10" > README.md
echo '$ git stash pop'
git stash pop
echo '$ git stash list'
git stash list
cd ..
rm -rf "$W"

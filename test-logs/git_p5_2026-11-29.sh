#!/usr/bin/env bash
# 重現 github-push、github-pull 卡：push、push -u（upstream）、push 被拒、fetch、status 落後、pull、pull --rebase、--force-with-lease。
# 環境：Git Bash。跳過系統與使用者 gitconfig（GIT_CONFIG_NOSYSTEM、暫用 global），不設 pull.rebase；
# 遠端用本機 bare repo，不連網路。commit 時間固定，讓代號每次都一樣。
# a、b 是同一個 repo 的兩份本機副本（例如兩台電腦）。
# 用法：bash test-logs/git_p5_2026-11-29.sh <暫存資料夾>/gitlab-p5 2>&1 | sed 把暫存路徑換成 <tmp>、把 CR 換成換行、去掉 ESC[K 控制碼 > test-logs/git_p5_2026-11-29.log
set -u
W="$1"
rm -rf "$W"; mkdir -p "$W"
export GIT_CONFIG_NOSYSTEM=1
export GIT_CONFIG_GLOBAL="$W/gitconfig"
export GIT_AUTHOR_DATE="2026-11-29T10:00:00+08:00"
export GIT_COMMITTER_DATE="2026-11-29T10:00:00+08:00"
git config --global user.name tester
git config --global user.email tester@example.invalid
git config --global init.defaultBranch main
git config --global core.autocrlf false
cd "$W"
echo "### git version"; git --version

git init -q --bare remote.git
git init -q a && cd a
echo "第一版" > README.md && git add README.md && git commit -qm "初始版本"
git remote add origin ../remote.git

echo; echo "### 1 還沒設 upstream 就 git push"
echo '$ git push'
git push 2>&1

echo; echo "### 2 第一次 git push -u origin main：上傳並設 upstream"
echo '$ git push -u origin main'
git push -u origin main 2>&1
echo '$ git status'
git status
echo '$ git branch -vv'
git branch -vv

echo; echo "### 3 之後 commit，git status 顯示領先，git push 不用再加參數"
echo "第二版" > README.md && git commit -qam "第二版"
echo '$ git status'
git status
echo '$ git push'
git push 2>&1
echo '$ git status'
git status | head -2

echo; echo "### 4 另一份副本 b 推了新 commit；a 還沒 fetch 前 git status 看不出來"
cd "$W" && git clone -q remote.git b && cd b
echo "筆記" > notes.txt && git add notes.txt && git commit -qm "加入筆記" && git push -q 2>&1
cd "$W/a"
echo '$ git status'
git status | head -2

echo; echo "### 5 git fetch：只下載，不合併"
echo '$ git fetch'
git fetch 2>&1
echo '$ git status'
git status
echo '$ ls'
ls
echo '$ git log --oneline --all'
git log --oneline --all

echo; echo "### 6 git pull：下載並合併（這裡是 fast-forward）"
echo '$ git pull'
git pull 2>&1
echo '$ ls'
ls
echo '$ git status'
git status | head -2

echo; echo "### 7 兩邊都有新 commit：push 被拒"
cd "$W/b" && git pull -q 2>&1
echo "b 的修改" >> notes.txt && git commit -qam "b 改筆記" && git push -q 2>&1
cd "$W/a"
echo "a 的修改" >> README.md && git commit -qam "a 改說明"
echo '$ git push'
git push 2>&1
echo '$ git fetch'
git fetch 2>&1
echo '$ git status'
git status

echo; echo "### 8 沒設 pull.rebase 時 git pull（分岔）"
echo '$ git pull'
git pull 2>&1

echo; echo "### 9 git pull --rebase：把自己的 commit 接到最新版後面"
echo '$ git pull --rebase'
git pull --rebase 2>&1
echo '$ git log --oneline'
git log --oneline
echo '$ git push'
git push 2>&1

echo; echo "### 10 對照：git pull --no-rebase（fetch + merge，產生合併 commit）"
cd "$W/b" && git pull -q 2>&1
echo "b 再改" >> notes.txt && git commit -qam "b 再改筆記" && git push -q 2>&1
cd "$W/a"
echo "a 再改" >> README.md && git commit -qam "a 再改說明"
echo '$ git pull --no-rebase --no-edit'
git pull --no-rebase --no-edit 2>&1
echo '$ git log --oneline --graph'
git log --oneline --graph
git push -q 2>&1

echo; echo "### 11 還沒 commit 的修改擋住 pull"
cd "$W/b" && git pull -q 2>&1
echo "b 改說明" >> README.md && git commit -qam "b 改說明" && git push -q 2>&1
cd "$W/a"
echo "a 沒存的修改" >> README.md
echo '$ git pull'
git pull 2>&1
git checkout -q -- README.md && git pull -q 2>&1

echo; echo "### 12 --force-with-lease：別人推了新 commit、你還沒 fetch，會被擋"
cd "$W/a"
echo "a 想重寫" >> README.md && git commit -qam "a 的 commit" && git push -q 2>&1
cd "$W/b" && git pull -q 2>&1
echo "b 的新 commit" >> notes.txt && git commit -qam "b 的新 commit" && git push -q 2>&1
cd "$W/a"
git commit -q --amend -m "a 的 commit（改過訊息）"
echo '$ git push'
git push 2>&1 | grep -v '^hint:'
echo '$ git push --force-with-lease'
git push --force-with-lease 2>&1

echo; echo "### 13 fetch 之後再 --force-with-lease：通過，b 的 commit 從遠端消失"
echo '$ git fetch'
git fetch 2>&1
echo '$ git push --force-with-lease'
git push --force-with-lease 2>&1
echo '$ git log --oneline origin/main'
git log --oneline origin/main
echo '--- 遠端還有「b 的新 commit」嗎？'
git --git-dir="$W/remote.git" log --oneline main | grep "b 的新 commit" || echo "（沒有了）"
cd "$W/.."
rm -rf "$W"

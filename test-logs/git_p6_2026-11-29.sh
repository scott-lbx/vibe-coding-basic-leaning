#!/usr/bin/env bash
# 重現 git-merge、git-stash、git-cherry-pick 三張卡：
#   merge：fast-forward、產生合併 commit、衝突與 --abort；
#   stash：push -m、list、pop、apply、drop、-u、pop 衝突；
#   cherry-pick：複製一個 commit（新代號）、衝突時 --abort 與 --continue。
# 環境：Git Bash。跳過系統與使用者 gitconfig（GIT_CONFIG_NOSYSTEM、暫用 global）；
# 不連網路、不用遠端。commit 時間固定，讓代號每次都一樣。
# GIT_EDITOR=true：腳本裡不開編輯器（git-merge 官方文件：少了 --no-edit 會開編輯器改合併訊息）。
# C3 的 --continue --no-edit 用 GIT_EDITOR=false 跑，確認這個寫法不需要編輯器（腳本沒有互動終端機，無法實測不加時會不會開）。
# 用法：bash test-logs/git_p6_2026-11-29.sh <暫存資料夾>/gitlab-p6 2>&1 | sed 把暫存路徑換成 <tmp> > test-logs/git_p6_2026-11-29.log
set -u
W="$1"
rm -rf "$W"; mkdir -p "$W"
export GIT_CONFIG_NOSYSTEM=1
export GIT_CONFIG_GLOBAL="$W/gitconfig"
export GIT_AUTHOR_DATE="2026-11-29T10:00:00+08:00"
export GIT_COMMITTER_DATE="2026-11-29T10:00:00+08:00"
export GIT_EDITOR=true
git config --global user.name tester
git config --global user.email tester@example.invalid
git config --global init.defaultBranch main
git config --global core.autocrlf false
cd "$W"
echo "### git version"; git --version

# ---------------- merge ----------------
git init -q m && cd m
echo "第一版" > README.md && git add README.md && git commit -qm "初始版本"

echo; echo "### M1 fast-forward：main 沒有新 commit，直接前進"
git switch -q -c ai-try
echo "AI 加的說明" > notes.txt && git add notes.txt && git commit -qm "加入筆記"
echo '$ git switch main'
git switch main
echo '$ git merge ai-try'
git merge ai-try
echo '$ git log --oneline --graph'
git log --oneline --graph

echo; echo "### M2 兩邊都有新 commit：產生合併 commit"
git switch -q -c layout
echo "新版面" > layout.txt && git add layout.txt && git commit -qm "調整版面"
git switch -q main
echo "主線修正" > fix.txt && git add fix.txt && git commit -qm "主線修正"
echo '$ git merge --no-edit layout'
git merge --no-edit layout
echo '$ git log --oneline --graph'
git log --oneline --graph

echo; echo "### M3 --no-ff：就算能直接前進也產生合併 commit"
git switch -q -c small
echo "小改" > small.txt && git add small.txt && git commit -qm "小改動"
git switch -q main
echo '$ git merge --no-ff --no-edit small'
git merge --no-ff --no-edit small
echo '$ git log --oneline --graph -3'
git log --oneline --graph -3

echo; echo "### M4 同一行兩邊都改：衝突，用 --abort 回到合併前"
git switch -q -c clash
echo "支線改的第一行" > README.md && git commit -qam "支線改 README"
git switch -q main
echo "主線改的第一行" > README.md && git commit -qam "主線改 README"
echo '$ git merge clash'
git merge clash
echo '$ git status --short'
git status --short
echo '$ git merge --abort'
git merge --abort
echo '$ git status --short'
git status --short
echo "--- README.md 內容："; cat README.md

cd ..

# ---------------- stash ----------------
git init -q s && cd s
echo "第一版" > README.md && git add README.md && git commit -qm "初始版本"
git switch -q -c other
echo "other 的版本" > README.md && git commit -qam "other 改 README"
git switch -q main

echo; echo "### S1 有修改沒 commit，切分支被擋"
echo "寫到一半" > README.md
echo '$ git switch other'
git switch other

echo; echo "### S2 stash push -m：先收起來，工作資料夾變乾淨"
echo '$ git stash push -m "寫到一半的說明"'
git stash push -m "寫到一半的說明"
echo '$ git status --short'
git status --short
echo '$ git stash list'
git stash list
echo '$ git switch other'
git switch other
echo '$ git switch main'
git switch main

echo; echo "### S3 stash pop：拿回來，並從清單刪掉"
echo '$ git stash pop'
git stash pop
echo '$ git stash list'
git stash list
echo "--- README.md 內容："; cat README.md

echo; echo "### S4 stash apply：拿回來但清單留著，再用 drop 刪"
git stash push -q -m "第二次收起"
echo '$ git stash apply'
git stash apply
echo '$ git stash list'
git stash list
echo '$ git stash drop'
git stash drop
echo '$ git stash list'
git stash list
git restore README.md

echo; echo "### S5 新檔（untracked）預設不收，要加 -u"
echo "新檔" > draft.txt
echo '$ git stash push -m "只有新檔"'
git stash push -m "只有新檔"
echo '$ git stash push -u -m "連新檔一起"'
git stash push -u -m "連新檔一起"
echo '$ git status --short'
git status --short
echo '$ git stash pop'
git stash pop
rm draft.txt

echo; echo "### S6 pop 時同一個檔被改過：衝突，stash 留在清單"
echo "收起來的修改" > README.md
git stash push -q -m "收起來的修改"
echo "這段時間 commit 的修改" > README.md && git commit -qam "同時改了 README"
echo '$ git stash pop'
git stash pop
echo '$ git stash list'
git stash list
echo '$ git status --short'
git status --short
echo "--- 手動解完衝突：留收起來的版本"
echo "收起來的修改" > README.md
echo '$ git add README.md'
git add README.md
echo '$ git stash drop'
git stash drop
echo '$ git stash list'
git stash list
cd ..

# ---------------- cherry-pick ----------------
git init -q c && cd c
echo "第一版" > README.md && git add README.md && git commit -qm "初始版本"
git switch -q -c ai-try
echo "AI 試的版面" > layout.txt && git add layout.txt && git commit -qm "試新版面"
echo "修正錯字" > typo.txt && git add typo.txt && git commit -qm "修正錯字"
git switch -q main

echo; echo "### C1 只要支線上「修正錯字」那一筆"
echo '$ git log --oneline ai-try'
git log --oneline ai-try
FIX=$(git rev-parse --short ai-try)
echo "\$ git cherry-pick $FIX"
git cherry-pick "$FIX"
echo '$ git log --oneline'
git log --oneline
echo '$ ls'
ls

echo; echo "### C2 衝突：--abort 放棄"
git switch -q ai-try
echo "支線改的第一行" > README.md && git commit -qam "支線改 README"
git switch -q main
echo "主線改的第一行" > README.md && git commit -qam "主線改 README"
PICK=$(git rev-parse --short ai-try)
echo "\$ git cherry-pick $PICK"
git cherry-pick "$PICK"
echo '$ git status --short'
git status --short
echo '$ git cherry-pick --abort'
git cherry-pick --abort
echo '$ git log --oneline -1'
git log --oneline -1
echo "--- README.md 內容："; cat README.md

echo; echo "### C3 衝突：解完後 add，再 --continue"
echo "\$ git cherry-pick $PICK"
git cherry-pick "$PICK" 2>&1 | grep -v '^hint:'
echo "--- 手動解完衝突：留支線的版本"
echo "支線改的第一行" > README.md
echo '$ git add README.md'
git add README.md
echo '$ git cherry-pick --continue --no-edit'
GIT_EDITOR=false git cherry-pick --continue --no-edit
echo '$ git log --oneline -2'
git log --oneline -2

cd ..
rm -rf "$W"

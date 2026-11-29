#!/usr/bin/env bash
# 重現 git-restore 卡：restore、restore --staged、reset --soft／--mixed／--hard、revert。
# 環境：Git Bash。跳過系統與使用者 gitconfig（GIT_CONFIG_NOSYSTEM、暫用 global）；
# 遠端用本機 bare repo，不連網路。commit 時間固定，讓代號每次都一樣。
# 用法：bash test-logs/git_p3_2026-11-29.sh <暫存資料夾>/gitlab-p3 2>&1 | sed 把暫存路徑換成 <tmp> > test-logs/git_p3_2026-11-29.log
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
git remote add origin ../remote.git && git push -q -u origin main

echo; echo "### 1 git restore <檔>：丟掉還沒 add 的修改"
echo "改壞了" > README.md
echo '$ git status'
git status
echo '$ git restore README.md'
git restore README.md
echo '$ git status --short'
git status --short; echo "--- README.md 內容："; cat README.md

echo; echo "### 2 git restore --staged <檔>：從準備區拿出來，修改保留"
echo "第二版" > README.md && git add README.md
echo '$ git status'
git status
echo '$ git restore --staged README.md'
git restore --staged README.md
echo '$ git status'
git status
echo "--- README.md 內容："; cat README.md

echo; echo "### 3 reset --soft HEAD~1：取消 commit，改動留在準備區"
git add README.md && git commit -m "第二版"
echo '$ git log --oneline'
git log --oneline
echo '$ git reset --soft HEAD~1'
git reset --soft HEAD~1
echo '$ git log --oneline'
git log --oneline
echo '$ git status --short'
git status --short

echo; echo "### 4 reset --mixed HEAD~1（預設）：取消 commit，改動退回 Changes"
git commit -qm "第二版"
echo '$ git reset --mixed HEAD~1'
git reset --mixed HEAD~1
echo '$ git log --oneline'
git log --oneline
echo '$ git status --short'
git status --short
echo "--- 不寫模式（等於 --mixed）"
git add README.md && git commit -qm "第二版"
echo '$ git reset HEAD~1'
git reset HEAD~1
echo '$ git status --short'
git status --short

echo; echo "### 5 reset --hard HEAD~1：commit 與還沒存的修改一起消失"
git add README.md && git commit -qm "第二版"
echo "還沒存的修改" > note.txt && git add note.txt
echo "第三版（沒 commit）" > README.md
echo '$ git status --short'
git status --short
echo '$ git reset --hard HEAD~1'
git reset --hard HEAD~1
echo '$ git log --oneline'
git log --oneline
echo '$ git status --short'
git status --short; echo "--- README.md 內容："; cat README.md
echo "--- note.txt 還在嗎？"; ls note.txt 2>&1

echo; echo "### 6 revert：已 push 的 commit 用新 commit 抵銷"
echo "壞掉的改動" > README.md && git commit -qam "壞掉的改動" && git push -q
echo '$ git log --oneline'
git log --oneline
echo '$ git revert --no-edit HEAD'
git revert --no-edit HEAD
echo '$ git log --oneline'
git log --oneline
echo "--- README.md 內容："; cat README.md
echo '$ git push'
git push 2>&1 | tail -1

echo; echo "### 7 對照：已 push 的 commit 用 reset --hard 退回，再 push 會被拒"
echo '$ git reset --hard HEAD~2'
git reset --hard HEAD~2
echo '$ git push'
git push 2>&1 | grep -v '^hint:'
cd ..
rm -rf "$W"

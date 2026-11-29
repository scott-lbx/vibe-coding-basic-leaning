#!/usr/bin/env bash
# 重現 git-init 與 git-status 卡：init（沒設與設了主線名稱、在已是 repo 的資料夾再 init）、
# status 的 untracked／modified／staged 三種狀態、status --short、diff、diff --staged。
# 環境：Git Bash。跳過系統與使用者 gitconfig（GIT_CONFIG_NOSYSTEM、暫用 global）；不連網路。
# commit 時間固定，讓代號每次都一樣。
# 用法：bash test-logs/git_p1_2026-11-29.sh <暫存資料夾>/gitlab-p1 2>&1 | sed 把暫存路徑換成 <tmp> > test-logs/git_p1_2026-11-29.log
set -u
W="$1"
rm -rf "$W"; mkdir -p "$W"
export GIT_CONFIG_NOSYSTEM=1
export GIT_CONFIG_GLOBAL="$W/gitconfig"
export GIT_AUTHOR_DATE="2026-11-29T10:00:00+08:00"
export GIT_COMMITTER_DATE="2026-11-29T10:00:00+08:00"
git config --global user.name tester
git config --global user.email tester@example.invalid
git config --global core.autocrlf false
cd "$W"
echo "### git version"; git --version

echo; echo "### 1 沒設 init.defaultBranch 時 git init"
mkdir p0 && cd p0
echo '$ git status'
git status
echo '$ git init'
git init
echo '$ git branch --show-current'
git branch --show-current
cd ..

echo; echo "### 2 設好 init.defaultBranch main 後 git init"
git config --global init.defaultBranch main
mkdir my-project && cd my-project
echo '$ git init'
git init
echo '$ ls -a'
ls -a
echo '$ ls .git'
ls .git
echo '$ git branch --show-current'
git branch --show-current
echo '$ git status'
git status

echo; echo "### 3 已經是 repo 的資料夾再 git init"
echo "第一版" > README.md && git add README.md && git commit -qm "初始版本"
echo '$ git log --oneline'
git log --oneline
echo '$ git init'
git init
echo '$ git log --oneline'
git log --oneline
echo '$ git status --short'
git status --short
echo "--- 子資料夾裡再 init（會變成另一個 repo）"
mkdir sub && cd sub
echo '$ git init'
git init
cd ..
echo '$ git status --short'
git status --short
rm -rf sub

echo; echo "### 4 untracked：新檔還沒 add"
echo "筆記" > notes.txt
echo '$ git status'
git status
echo '$ git status --short'
git status --short
echo '$ git diff'
git diff
echo "--- （git diff 沒有輸出：untracked 的檔不列）"

echo; echo "### 5 modified：改了已追蹤的檔、還沒 add"
echo "第二版" >> README.md
echo '$ git status'
git status
echo '$ git status --short'
git status --short
echo '$ git diff'
git diff

echo; echo "### 6 staged：add 之後"
git add README.md
echo '$ git status'
git status
echo '$ git status --short'
git status --short
echo '$ git diff'
git diff
echo "--- （git diff 沒有輸出：改動已經在準備區）"
echo '$ git diff --staged'
git diff --staged

echo; echo "### 7 同一個檔 add 後又改：同時是 staged 與 modified"
echo "第三版" >> README.md
echo '$ git status --short'
git status --short
echo '$ git diff'
git diff
echo '$ git diff --staged'
git diff --staged
echo '$ git diff --cached --stat'
git diff --cached --stat

echo; echo "### 8 commit 之後"
git add README.md notes.txt && git commit -qm "加入筆記"
echo '$ git status'
git status

echo; echo "### 9 .gitignore 排除的檔：status 不列"
echo "*.bak" > .gitignore && git add .gitignore && git commit -qm "加入 .gitignore"
echo "暫存" > site.bak
echo '$ git status --short'
git status --short
echo "--- （沒有輸出：site.bak 被 .gitignore 排除）"
echo '$ git status --short --ignored'
git status --short --ignored
cd ..
rm -rf "$W"

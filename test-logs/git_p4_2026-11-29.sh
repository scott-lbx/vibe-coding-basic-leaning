#!/usr/bin/env bash
# 重現 github-remote、github-clone、github-fork 卡：remote -v／add／set-url／rename／remove、clone、
# fork 後加 upstream、從 upstream 同步。
# 環境：Git Bash。跳過系統與使用者 gitconfig（GIT_CONFIG_NOSYSTEM、暫用 global）；
# 遠端全部用本機 bare repo，不連網路。GitHub 的 Fork 按鈕在本機用「把 upstream.git 複製成另一個 bare repo」模擬。
# commit 時間固定，讓代號每次都一樣。
# 用法：bash test-logs/git_p4_2026-11-29.sh <暫存資料夾>/gitlab-p4 2>&1 | sed 把暫存路徑換成 <tmp> > test-logs/git_p4_2026-11-29.log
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

echo; echo "########## github-remote ##########"
git init -q --bare remote.git
git init -q my-project && cd my-project
echo "第一版" > README.md && git add README.md && git commit -qm "初始版本"

echo; echo "### R1 還沒設遠端：git remote -v 什麼都不印"
echo '$ git remote -v'
git remote -v
echo "(以上沒有輸出)"

echo; echo "### R2 git remote add origin <網址>"
echo '$ git remote add origin ../remote.git'
git remote add origin ../remote.git
echo '$ git remote -v'
git remote -v

echo; echo "### R3 再 add 一次同名的 origin"
echo '$ git remote add origin ../remote.git'
git remote add origin ../remote.git
echo "exit=$?"

echo; echo "### R4 網址打錯：push 失敗"
echo '$ git remote set-url origin ../remot.git'
git remote set-url origin ../remot.git
echo '$ git push -u origin main'
git push -u origin main
echo "exit=$?"

echo; echo "### R5 git remote set-url 改回正確網址，再 push"
echo '$ git remote set-url origin ../remote.git'
git remote set-url origin ../remote.git
echo '$ git remote -v'
git remote -v
echo '$ git push -u origin main'
git push -u origin main

echo; echo "### R6 git remote rename"
echo '$ git remote rename origin backup'
git remote rename origin backup
echo '$ git remote -v'
git remote -v
echo '$ git branch -vv'
git branch -vv

echo; echo "### R7 git remote remove：只拿掉本機記的網址，遠端 repo 還在"
echo '$ git remote remove backup'
git remote remove backup
echo '$ git remote -v'
git remote -v
echo "(以上沒有輸出)"
echo '$ git log --oneline'
git log --oneline
echo "--- 遠端 bare repo 還在嗎？"
git --git-dir=../remote.git log --oneline

echo; echo "### R8 對不存在的 remote 做 set-url、remove"
echo '$ git remote set-url origin ../remote.git'
git remote set-url origin ../remote.git
echo "exit=$?"
echo '$ git remote remove origin'
git remote remove origin
echo "exit=$?"
cd ..

echo; echo "########## github-clone ##########"
echo; echo "### C1 git clone <網址>：自動建資料夾、自動設 origin"
echo '$ git clone ../remote.git'
mkdir -p clones && cd clones
git clone ../remote.git
echo '$ ls'
ls
cd remote
echo '$ git remote -v'
git remote -v
echo '$ git log --oneline'
git log --oneline
echo '$ git status'
git status
echo '$ ls -A'
ls -A
cd ..

echo; echo "### C2 git clone <網址> <資料夾名>：自己取資料夾名"
echo '$ git clone ../remote.git site-copy'
git clone ../remote.git site-copy
echo '$ ls'
ls

echo; echo "### C3 目的資料夾已存在而且不是空的"
echo '$ git clone ../remote.git site-copy'
git clone ../remote.git site-copy
echo "exit=$?"

echo; echo "### C4 clone 下來的可以直接 push 回去（origin 已設好）"
cd site-copy
echo "第二版" > README.md && git commit -qam "第二版"
echo '$ git push'
git push
cd ../..

echo; echo "########## github-fork ##########"
# 原作者的 repo（upstream）
git init -q --bare upstream.git
git clone -q upstream.git author 2>/dev/null && cd author
echo "原作者的第一版" > README.md && git add README.md && git commit -qm "原作者：初始版本" && git push -q origin main
cd ..
echo; echo "### F0 模擬 GitHub 的 Fork：把 upstream.git 複製成自己的 my-fork.git"
git clone -q --bare upstream.git my-fork.git
echo "(GitHub 上是按 Fork 按鈕；這裡只是本機模擬)"

echo; echo "### F1 clone 自己那份 fork"
echo '$ git clone ../my-fork.git'
mkdir -p me && cd me
git clone ../my-fork.git
cd my-fork
echo '$ git remote -v'
git remote -v

echo; echo "### F2 加 upstream remote（指向原作者的 repo）"
echo '$ git remote add upstream ../../upstream.git'
git remote add upstream ../../upstream.git
echo '$ git remote -v'
git remote -v

echo; echo "### F3 原作者又 commit 了一筆"
cd ../../author
echo "原作者的第二版" > README.md && git commit -qam "原作者：第二版" && git push -q
cd ../me/my-fork
echo '$ git log --oneline --all'
git log --oneline --all

echo; echo "### F4 git fetch upstream、git merge upstream/main：把原作者的新 commit 拿進來"
echo '$ git fetch upstream'
git fetch upstream
echo '$ git merge upstream/main'
git merge upstream/main
echo '$ git log --oneline'
git log --oneline
echo '$ git push origin main'
git push origin main

echo; echo "### F5 自己的改動放在 branch，push 到自己的 fork（之後到 GitHub 開 Pull Request）"
git switch -q -c fix-typo
echo "修正錯字" > NOTE.md && git add NOTE.md && git commit -qm "修正錯字"
echo '$ git push -u origin fix-typo'
git push -u origin fix-typo
echo "--- 原作者的 upstream.git 有沒有 fix-typo？"
git --git-dir=../../upstream.git branch --list
cd ../..
rm -rf "$W"

#!/usr/bin/env bash
# 重現 git-rebase、git-worktree 兩張卡：rebase main、和 merge 比較、pull --rebase、
# 已 push 的分支 rebase 後 push 被拒、rebase 衝突與 --abort；
# worktree add／list／remove、同一條分支不能在兩個 worktree。
# 環境：Git Bash。跳過系統與使用者 gitconfig（GIT_CONFIG_NOSYSTEM、暫用 global）；
# 遠端用本機 bare repo，不連網路。commit 時間固定，讓代號每次都一樣。
# 用法：bash test-logs/git_p7_2026-11-29.sh <暫存資料夾>/gitlab-p7 2>&1 | tr 把 CR 換成換行 | sed 去掉 ESC[K、
#       把暫存路徑換成 <tmp> > test-logs/git_p7_2026-11-29.log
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
git config --global advice.detachedHead false
cd "$W"
echo "### git version"; git --version

git init -q --bare remote.git
git init -q a && cd a
echo "第一版" > README.md && git add README.md && git commit -qm "初始版本"
git remote add origin ../remote.git && git push -q -u origin main

echo; echo "### 1 準備：feature 上兩筆 commit，main 之後又多一筆"
git switch -q -c feature
echo "窗戶" > window.txt && git add window.txt && git commit -qm "加入窗戶"
echo "門" > door.txt && git add door.txt && git commit -qm "加入門"
git push -q -u origin feature
git switch -q main
echo "第二版" > README.md && git commit -qam "更新說明"
git push -q
echo '$ git log --oneline --graph --all'
git log --oneline --graph --all

echo; echo "### 2 對照：用 merge 把 main 併進來（在複本 feature-m 上做）"
git switch -q -c feature-m feature
echo '$ git merge --no-edit main'
git merge --no-edit main
echo '$ git log --oneline --graph'
git log --oneline --graph

echo; echo "### 3 git rebase main：把 feature 的 commit 改接到最新的 main 後面"
git switch -q feature
echo '$ git rebase main'
git rebase main
echo '$ git log --oneline --graph'
git log --oneline --graph

echo; echo "### 4 feature 已經 push 過：rebase 後直接 push 會被拒"
echo '$ git status'
git status
echo '$ git push'
git push 2>&1 | grep -v '^hint:'

echo; echo "### 5 git pull --rebase：別人先 push，你的 commit 接到他的後面"
cd ..
git clone -q remote.git b && cd b
echo "別人的修改" > other.txt && git add other.txt && git commit -qm "別人的修改" && git push -q
cd ../a
git switch -q main
echo "我的修改" > mine.txt && git add mine.txt && git commit -qm "我的修改"
echo '$ git pull --rebase'
git pull --rebase
echo '$ git log --oneline --graph'
git log --oneline --graph

echo; echo "### 6 rebase 衝突：同一行兩邊都改；--abort 回到 rebase 前"
git switch -q -c roof
echo "屋頂：紅" > README.md && git commit -qam "屋頂改紅"
git switch -q main
echo "屋頂：藍" > README.md && git commit -qam "屋頂改藍"
git switch -q roof
echo '$ git rebase main'
git rebase main 2>&1 | grep -v '^hint:'
echo '$ git status --short'
git status --short
echo '$ git rebase --abort'
git rebase --abort
echo '$ git log --oneline -1'
git log --oneline -1
git switch -q main

echo; echo "### 7 git worktree add：同一個 repo 開第二個資料夾，放 ai-try 分支"
git branch ai-try
echo '$ git worktree add ../a-ai ai-try'
git worktree add ../a-ai ai-try
echo '$ git worktree list'
git worktree list
echo '$ ls ..'
ls ..

echo; echo "### 8 在第二個資料夾 commit，原本的資料夾馬上看得到這筆"
cd ../a-ai
echo '$ git branch --show-current'
git branch --show-current
echo "AI 改的" > ai.txt && git add ai.txt && git commit -qm "AI 改的"
cd ../a
echo '$ git log --oneline -1 ai-try   （在原本的資料夾 a 看）'
git log --oneline -1 ai-try
echo '$ ls ai.txt   （a 的檔案不受影響）'
ls ai.txt 2>&1

echo; echo "### 9 同一條分支不能同時在兩個 worktree"
echo '$ git switch ai-try   （在 a 裡）'
git switch ai-try
echo '$ git worktree add ../a-main2 main'
git worktree add ../a-main2 main

echo; echo "### 10 git worktree remove：有沒存的修改會被擋"
echo "還沒存" > ../a-ai/draft.txt
echo '$ git worktree remove ../a-ai'
git worktree remove ../a-ai
rm ../a-ai/draft.txt
echo '$ git worktree remove ../a-ai   （清乾淨後）'
git worktree remove ../a-ai
echo '$ git worktree list'
git worktree list
echo '$ git branch'
git branch
echo '$ ls ..'
ls ..
cd ..
cd "$W/.."
rm -rf "$W"

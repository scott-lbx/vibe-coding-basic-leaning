#!/usr/bin/env bash
# 重現 git-first-push、git-divergent、git-index-lock、git-repo-not-found 的錯誤原文。
# 環境：Git Bash。跳過系統與使用者 gitconfig（GIT_CONFIG_NOSYSTEM、暫用 global），
# 所以 pull.rebase 沒設——這是 git-divergent 會出現的條件；
# Git for Windows 安裝程式預設 pull.rebase=false 時不會出現。
# 用法：bash test-logs/git_repro_2026-11-29.sh > test-logs/git_repro_2026-11-29.log 2>&1
set -u
W=$(mktemp -d)
export GIT_CONFIG_NOSYSTEM=1
export GIT_CONFIG_GLOBAL="$W/gitconfig"
git config --global user.name tester
git config --global user.email tester@example.invalid
git config --global init.defaultBranch master
cd "$W"
echo "### git version"; git --version

echo; echo "### 1 src refspec main（本機是 master）"
git init -q --bare r1.git
git init -q a && cd a && echo x > f.txt && git add f.txt && git commit -qm init
git remote add origin ../r1.git
git push origin main
echo; echo "### 2 remote origin already exists"
git remote add origin ../r1.git
cd ..

echo; echo "### 3 unrelated histories"
git init -q --bare -b main r2.git
git init -q b && cd b && echo y > g.txt && git add g.txt && git commit -qm remote-init && git push -q ../r2.git master:main && cd ..
git init -q c && cd c && git checkout -qb main && echo z > h.txt && git add h.txt && git commit -qm local-init
git remote add origin ../r2.git
git config pull.rebase false   # 同 Git for Windows 安裝預設
git pull origin main
echo "--- 加 --allow-unrelated-histories"
git pull origin main --allow-unrelated-histories --no-edit && git push origin main
cd ..

echo; echo "### 4 divergent branches（pull.rebase 未設）"
git clone -q r2.git d1 && git clone -q r2.git d2
(cd d1 && echo 1 >> g.txt && git commit -qam d1 && git push -q)
cd d2 && echo 2 > k.txt && git add k.txt && git commit -qm d2
git pull
echo "--- 設 pull.rebase false 後"
git config pull.rebase false && git pull --no-edit && git push -q && echo "push ok"
cd ..

echo; echo "### 5 index.lock"
cd d2 && touch .git/index.lock && echo 3 > m.txt && git add m.txt
rm .git/index.lock && git add m.txt && echo "刪掉 index.lock 後 add ok"
cd ..
rm -rf "$W"

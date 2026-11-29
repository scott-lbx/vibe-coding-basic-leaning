#!/usr/bin/env bash
# 重現 git-log 卡（log、log --oneline --graph、show、分頁畫面）與 git-tag 卡（tag、tag -a、push tag、tag -d）。
# 環境：Git Bash。跳過系統與使用者 gitconfig（GIT_CONFIG_NOSYSTEM、暫用 global）；
# 遠端用本機 bare repo，不連網路。commit 時間固定，讓代號每次都一樣。
# 輸出不是終端機，Git 不會開分頁畫面，也不會自動加 branch／tag 名稱（--decorate=auto），所以 log 指令明寫 --decorate。
# 用法：bash test-logs/git_p2_2026-11-29.sh <暫存資料夾>/gitlab-p2 2>&1 | sed 把暫存路徑換成 <tmp> > test-logs/git_p2_2026-11-29.log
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
git config --global core.quotepath false
cd "$W"
echo "### git version"; git --version

git init -q --bare remote.git
git init -q a && cd a
echo "第一版" > README.md && git add README.md && git commit -qm "初始版本"
echo "柱網" > grid.txt && git add grid.txt && git commit -qm "加入柱網"
git remote add origin ../remote.git && git push -q -u origin main
git switch -q -c try-roof
echo "屋頂" > roof.txt && git add roof.txt && git commit -qm "試做屋頂"
git switch -q main
echo "第二版" > README.md && git commit -qam "更新專案說明"
git merge -q --no-ff -m "合併屋頂" try-roof

echo; echo "### 1 git log：完整歷史，新的在最上面"
echo '$ git log -2'
git log -2

echo; echo '$ git log（只看前 4 行）'
git log | head -4

echo; echo "### 2 git log --oneline：一行一筆"
echo '$ git log --oneline'
git log --oneline
echo '--- 終端機上會自動加 branch／tag 名稱，等於加 --decorate：'
echo '$ git log --oneline --decorate'
git log --oneline --decorate

echo; echo "### 3 git log --oneline --graph：畫出分岔與合併"
echo '$ git log --oneline --graph'
git log --oneline --graph
echo '$ git log --oneline --graph --decorate'
git log --oneline --graph --decorate

echo; echo "### 4 git show <代號>：一筆 commit 改了什麼"
C=$(git log --format=%h -1 --grep="更新專案說明")
echo "\$ git show $C"
git show "$C"
echo; echo "\$ git show --stat $C"
git show --stat "$C"

echo; echo "### 5 分頁畫面（less）：按 q 離開"
echo '$ less --help | grep -i "exit"'
less --help | grep -i "exit"
echo '$ git --no-pager log --oneline -1'
git --no-pager log --oneline -1

echo; echo "### 6 git tag v1.0：輕量 tag（只是名字）"
echo '$ git tag v1.0'
git tag v1.0
echo '$ git tag v1.0（同名再建一次）'
git tag v1.0 2>&1

echo; echo "### 7 git tag -a：附註 tag（有作者、日期、說明）"
echo '$ git tag -a v1.1 -m "期中交件"'
git tag -a v1.1 -m "期中交件"
echo '$ git tag'
git tag
echo '$ git log --oneline --decorate -3'
git log --oneline --decorate -3
echo '$ git show v1.1 --stat'
git show v1.1 --stat
echo '$ git show v1.0 --stat（輕量 tag 沒有 Tagger 那幾行）'
git show v1.0 --stat | head -3

echo; echo "### 8 一般 push 不會帶 tag"
echo '$ git push'
git push 2>&1
echo '$ git ls-remote --tags origin'
git ls-remote --tags origin
echo "（沒有輸出：遠端還沒有任何 tag）"

echo; echo "### 9 git push origin v1.0：只推一個 tag"
echo '$ git push origin v1.0'
git push origin v1.0 2>&1
echo '$ git ls-remote --tags origin'
git ls-remote --tags origin

echo; echo "### 10 git push origin --tags：推全部 tag"
echo '$ git push origin --tags'
git push origin --tags 2>&1
echo '$ git ls-remote --tags origin'
git ls-remote --tags origin

echo; echo "### 11 git tag -d：只刪本機的 tag"
git tag v2.0-test
echo '$ git tag -d v2.0-test'
git tag -d v2.0-test
echo '$ git tag -d v1.0'
git tag -d v1.0
echo '$ git tag'
git tag
echo '$ git ls-remote --tags origin（遠端的 v1.0 還在）'
git ls-remote --tags origin
echo '$ git push origin --delete v1.0'
git push origin --delete v1.0 2>&1
echo '$ git ls-remote --tags origin'
git ls-remote --tags origin

echo; echo "### 12 切到 tag 看舊版：變成 detached HEAD"
echo '$ git switch --detach v1.1'
git switch --detach v1.1 2>&1
echo '$ git status'
git status | head -2
git switch -q main
cd ..
rm -rf "$W"

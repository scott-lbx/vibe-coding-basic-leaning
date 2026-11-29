#!/usr/bin/env bash
# 重現 conflict-why、conflict-merge 卡：哪些情況自動合併、哪些衝突；merge 衝突的處理與 merge --abort；pull 衝突。
# 環境：Git Bash。跳過系統與使用者 gitconfig（GIT_CONFIG_NOSYSTEM、暫用 global）；
# 遠端用本機 bare repo，不連網路。commit 時間固定，讓代號每次都一樣。
# 用法：bash test-logs/git_p8_2026-11-29.sh <暫存資料夾>/gitlab-p8 2>&1 | sed 把暫存路徑換成 <tmp> > test-logs/git_p8_2026-11-29.log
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

# 共用起點：README.md 有 6 行，另有 notes.txt
git init -q a && cd a
printf '# 專案名稱\n樓層數：6\n\n結構：RC\n\n外牆：清水模\n' > README.md
echo "筆記" > notes.txt
git add . && git commit -qm "初始版本" && git tag base

echo; echo "### 1 兩邊改不同檔：自動合併"
git switch -qc b1
echo "b1 的筆記" >> notes.txt && git commit -qam "b1 改 notes.txt"
git switch -q main
printf '# 專案名稱\n樓層數：8\n\n結構：RC\n\n外牆：清水模\n' > README.md && git commit -qam "main 改 README.md"
echo '$ git merge b1 -m "合併 b1"'
git merge b1 -m "合併 b1"
git reset -q --hard base; git branch -qD b1

echo; echo "### 2 同一個檔、不同段落：自動合併"
git switch -qc b1
printf '# 專案名稱\n樓層數：6\n\n結構：RC\n\n外牆：玻璃帷幕\n' > README.md && git commit -qam "b1 改外牆（第 6 行）"
git switch -q main
printf '# 專案名稱\n樓層數：8\n\n結構：RC\n\n外牆：清水模\n' > README.md && git commit -qam "main 改樓層數（第 2 行）"
echo '$ git merge b1 -m "合併 b1"'
git merge b1 -m "合併 b1"
echo "--- README.md 內容（第 2 行來自 main、第 6 行來自 b1）："; cat README.md
git reset -q --hard base; git branch -qD b1

echo; echo "### 3 同一個檔、同一段：merge 衝突"
git switch -qc b1
printf '# 專案名稱\n樓層數：4\n\n結構：RC\n\n外牆：清水模\n' > README.md && git commit -qam "b1 改樓層數為 4"
git switch -q main
printf '# 專案名稱\n樓層數：8\n\n結構：RC\n\n外牆：清水模\n' > README.md && git commit -qam "main 改樓層數為 8"
git log --oneline --graph --all
echo '$ git merge b1'
git merge b1
echo "--- exit code: $?"
echo '$ git status'
git status
echo "--- README.md 內容："; cat README.md

echo; echo "### 4 放棄合併：git merge --abort"
echo '$ git merge --abort'
git merge --abort
echo '$ git status'
git status
echo "--- README.md 內容："; cat README.md
echo '$ git log --oneline'
git log --oneline

echo; echo "### 5 處理衝突：改好檔案 → git add → git commit"
git merge b1 > /dev/null
printf '# 專案名稱\n樓層數：8\n\n結構：RC\n\n外牆：清水模\n' > README.md
echo '$ git add README.md'
git add README.md
echo '$ git status'
git status
echo '$ git commit -m "merge: 合併 b1，樓層數採 8"'
git commit -m "merge: 合併 b1，樓層數採 8"
echo '$ git log --oneline --graph'
git log --oneline --graph

echo; echo "### 6 pull 衝突：遠端和本機改了同一段"
cd "$W"
git clone -q --bare a remote.git
git clone -q remote.git me
git clone -q remote.git mate
cd mate
sed -i 's/結構：RC/結構：鋼構/' README.md && git commit -qam "同學改結構為鋼構" && git push -q
cd ../me
git config pull.rebase false
sed -i 's/結構：RC/結構：SRC/' README.md && git commit -qam "我改結構為 SRC"
echo '$ git pull'
git pull
echo "--- exit code: $?"
echo '$ git status'
git status
echo "--- README.md 內容："; cat README.md
echo '$ git merge --abort'
git merge --abort
echo '$ git status'
git status

echo; echo "### 7 二進位檔（假的 .gh）：兩邊都改就衝突"
cd "$W/a"
printf 'GH\0\0v1' > site.gh && git add site.gh && git commit -qm "加入 site.gh"
git switch -qc b2
printf 'GH\0\0b2' > site.gh && git commit -qam "b2 改 site.gh"
git switch -q main
printf 'GH\0\0main' > site.gh && git commit -qam "main 改 site.gh"
echo '$ git merge b2'
git merge b2
git merge --abort
cd "$W/.."
rm -rf "$W"

# gh-vibe-handbook 規劃書（v1.2，2026-11-29）

> 取代 v1.0 草稿與 `archive/PLAN_v0.2_階梯版.md`。v0.2 只留作事實與來源的出處；v1.0 草稿在 M0 存進 `archive/`。兩份審查意見的處理方式見附錄。

> **2026-11-29 使用者決定（優先於本文）**：
> - 定位改為自學手冊（`curriculum.yml` 4 部 10 章）。
> - 只講 Rhino 8：刪 `gh-pep723`，`gh-runtime` 改寫為 Rhino 8，其他卡刪 Rhino 9 內容；本文提到 Rhino 9、R9 之處作廢。
> - 實機截圖（M1、§5、截圖數量）取消，由每張卡的動畫「實際操作」視圖取代。
> - 卡片標題一律名詞片語，錯誤原文放括號（見 `AGENTS.md`）。
> - Git 擴充為完整教學（覆蓋 §0 張數上限與附錄 R1-08、R1-09 的合併）：拆成 Git 基礎、GitHub 同步與協作、分支三章，新增進階章「Git 衝突處理」；涵蓋 init、status、diff、add、commit、log、show、restore、reset、revert、tag、remote、clone、fetch、pull、push、fork、Pull Request、branch、switch、merge、rebase、stash、worktree、cherry-pick 與各種衝突處理。不收：clean、bisect、submodule、blame、reflog。另有「Git 指令總表」頁。
> - 初學者審查後的調整（2026-11-29，仍是 4 部 10 章、10 個區）：
>   - 第 5 章改名「GitHub 同步」，第 6 章改名「分支與協作」；`github-share`、`github-fork` 搬到 `docs/branch/`（都需要 branch），`git-tag` 搬到 `docs/github/`（一半內容是 push）。
>   - 第 4 章 `git-commit` 排到 `git-status` 之前；第 6 章順序是 branch、merge、stash、PR、fork，rebase、worktree、cherry-pick 排最後。
>   - 新增兩張觀念卡：`win-start`（開始之前的準備）、`github-first-upload`（第一次上傳到 GitHub）。共 87 張。
>   - 新增選用欄 `errors_when`；「次要」標籤只顯示在狀況卡；用詞表見 `AGENTS.md`。
>   - 沒做：把 rebase、worktree、cherry-pick 移到進階章，把衝突的成因、merge 衝突、預防併入第二部（會動到 10 個區的劃分，留待決定）。
> - 停用 Zensical（2026-11-29 晚上）：刪 `zensical.toml`、`overrides/`、`tools/build_offline.py`，改由 `tools/build.py` 把 `docs/` 轉成 `site/`（Python-Markdown＋pymdown-extensions，外框在 `theme/`），網址維持目錄式。本文提到 Zensical、`zensical.toml`、`zensical new` 之處作廢；§6 的「退路」與 M4「Zensical 去留」不再適用。

## 0 結論

- 這本手冊是 zh-TW 的 GitHub Pages 網站，只有兩種卡片：**觀念卡**（一張圖加三句話）、**狀況卡**（看到這個畫面怎麼解）。以實機截圖為主，錯誤訊息照原文收進 `errors` 欄，彙整成錯誤訊息總表，用瀏覽器 Ctrl+F 找原文。全站不放搜尋框（決定 14）。不教演算法、不教寫程式，沒有練習。
- Rhino／GH 只收兩件事：**Script 元件怎麼用**、**Script 元件怎麼接 VS Code**。腳本裡面要寫什麼一律不收。
- 製作順序：先在乾淨的 Windows 帳號實測，邊測邊截圖，最後才寫卡。P1 卡內容未驗證、實測又沒過的，降為 P2，或在卡內標「（未驗證）」。建站用 Zensical（目前 0.1.4），M0 釘版本；網站從第一天就公開，截圖一律去識別化。

| 數量 | 上限 | 實際 |
|---|---|---|
| 卡片總數 | 70（2026-11-29 起不設上限） | 85 |
| P1（開站前完成） | 45 | 45 |
| 實機截圖 | 120 | 106（P1 佔 81；另有自繪圖 3 張） |
| AI 區卡片 | 12 | 10 |

## 1 定位

| | 是 | 不是 |
|---|---|---|
| 形式 | 自學手冊（2026-11-29 改）：觀念卡依 `curriculum.yml` 排成 4 部 10 章的課程，可照順序自學；狀況卡留在各章「常見狀況」當解答書 | 課本式長文、課程講義、練習題 |
| 呈現 | 每張卡一個動畫圖解（簡易觀念／實際操作）＋實機截圖，文字只補圖說不清的 | 長篇文字 |
| 讀者 | (a) 用 AI 寫東西的新手（vibe coder）；(b) 熟 Rhino／GH、但沒用過 Script 元件的人。兩者都當作零程式基礎；Windows 使用者 | 已熟命令列的開發者；想學寫程式的人 |
| 主題 | Git／GitHub、Windows 終端機、VS Code、Python 環境（venv、pip、uv、conda）、GH Script 元件與 VS Code 的連接、AI agentic 工具、專案結構、GitHub Pages | 演算法、程式語法、腳本內容、GH 基本操作 |
| 用法 | 從封面的課程目錄照章節讀；卡關時從各章「常見狀況」或錯誤訊息總表找到一張卡；左側目錄隨時跳轉 | 一定要依序讀完 |
| 語言 | 只有繁體中文（zh-TW） | 英文版（決定 10） |

**已移除（v0.2 或 v1.0 有，v1.1 不做）**

- 演算法教學（Boids、尋路、場、柱網）與 `examples/`；程式課（變數、迴圈、類別、函式、資料樹）；階梯與學習路線（`ladder.yml`、`glossary.yml`、`lint_ladder.py`、`gen_nav.py`）；練習、專題、lab、自我檢核、「試試看」與相關里程碑。
- `gh-vibe-starter` 範本 repo；課程流程；`github-template`；GitHub Classroom（2026-08-28 停止服務 [G31]）；GitHub Desktop（`github-desktop`，本手冊只用 VS Code）；`ai-layers`、`ai-plans`（價格頁連結併進 `ai-usage`）。
- **GH 基本操作**：元件、連線、Panel、資料樹都不解釋，只拿來當比喻。
- **腳本內容**：RhinoCommon／Rhino API、SDK、編譯錯誤除錯（CS0117、CS0246、CS1061 等）、GhPython 2→3 移植。刪除 `cs-cs0117`、`rpy-py3-errors`、`cs-missing-method`；AI 區只留一句「AI 會編出不存在的 API」（在 `ai-rhino-version`）。**外掛與開發工具**：Script→外掛（.gha）、Visual Studio、Rhino.Templates、GH1／GH2 外掛相容。刪除 `cs-plugin`、`cs-template-r8`、`cs-gha-missing`、`cs-dotnet`、`cs-locked`、`cs-gh1-gh2`。
- **RhinoAI 面板與 MCPConnect**（`ai-rhinoai`、`ai-mcp-missing`）：不在「Script 元件＋VS Code」的範圍內，見決定 13。

## 2 兩種卡片

| 項目 | 觀念卡（`concept`） | 狀況卡（`problem`） |
|---|---|---|
| 標題（≤25 字，英文名詞與錯誤原文不計） | 名詞或問句，盡量不用術語 | 讀者看到的現象或錯誤原文關鍵字 |
| 固定順序 | ① 一句結論（≤40 字）→ ② 圖 → ③ 說明 → ④「常見狀況」連到狀況卡 → ⑤ 來源 | ①「你會看到」截圖 → ② 原因 → ③ 解法 → ④「解好了」截圖（預設不拍）→ ⑤ 預防（一句，可省）→ ⑥ 來源 |
| 字數（不含指令、錯誤原文） | 說明 ≤3 句、≤90 字 | 原因 ≤2 句；解法 ≤4 步，一步一句 |
| 圖 | 實機截圖 1–3 張；或自繪圖 1 張代替。兩種都做不出有意義的圖，就刪卡 | 實機截圖 1–3 張；「解好了」只在成功畫面不明顯時補 |

- 一張卡只解一個現象；同一時機、同一解法的幾則訊息可併成一張（例如 git-harmless、git-first-push）。標題括號只用來補範圍或錯誤關鍵字，不塞附帶項目。`lint_cards` 檢查標題與說明字數。
- 零程式基礎寫法：每一步都寫「點哪裡、會看到什麼、錯的時候長什麼樣」。步驟要能光看文字做完，截圖只是輔助 [S11]。GH 比喻規則：gh 區的卡用讀者熟悉的 GH 觀念當錨點（例：Item／List／Tree Access ＝「這個輸入端一次拿一個值、一串、還是整棵樹」），但不解釋 GH 本身。
- 術語第一次出現時，括號附一句 ≤12 字的白話，例如「PATH（系統找程式的路徑清單）」；不另做名詞頁。滑鼠移上顯示說明（abbr）在 T8 測。
- 按鈕與選單名稱照 §5 介面語言規則寫成「英文名（中文介面名）」。指令放程式碼區塊，可一鍵複製，標明終端機（PowerShell、cmd 或 Git Bash）。工具或語言不同時用連動分頁（C#｜Python、Rhino 8｜Rhino 9、git｜python｜claude）。
- `errors` 欄逐字收錯誤原文；合併來的卡保留每個來源的字串。Windows 產生的訊息要收三種寫法：PowerShell 中文、cmd 中文、英文，原文在 T4 記下。

**frontmatter（CI 檢查）**

```yaml
slug: git-rejected          # 上線後不改
type: problem               # concept | problem
title: "push 被拒：rejected（fetch first）"
area: git                   # win | git | pages | py | gh | ai | proj
rhino: []                   # 例如 [8, 9]；和 Rhino 無關留空
errors: ["! [rejected] main -> main (fetch first)", "hint: Updates were rejected"]
verified: tested            # tested | official-doc | untested
verified_env: "Win11 24H2、Git for Windows 2.56.1、VS Code 1.xx、Rhino 9.1.xxxxx"
verified_date: 2026-12-05
sources: [L1, G20]          # §9 代號
priority: P1
related: [git-publish, git-conflict]
```

- 頁首色塊：`tested` 成功色、`official-doc` 資訊色、`untested` 警告色。`verified_date` 超過 6 個月，或 `verified_env` 的大版本比現行舊，改顯示「待重測」。內文未驗證的句子標「（未驗證）」。

## 3 目錄

- 型：觀＝觀念卡，狀＝狀況卡。圖＝實機截圖張數（「＋繪」是另計的自繪圖）。截圖內容寫成「畫面／狀態／框哪裡」，①②③ 對應各張，M1 照這欄拍。待測＝§7 的 T 編號。
- P1 取捨：審查二新增的三張 Git 卡裡，`git-repo-not-found` 排 P1（照 AI 給的網址操作、帳號錯時最常碰到）；`git-divergent`、`git-index-lock` 受 P1 上限 45 張限制排 P2（L1 記 Git for Windows 預設 `pull.rebase=false`，divergent 在本手冊環境下可能少見，未驗證，T1）。兩份審查之外，為守上限另降 P2：`ai-shell`、`pages-stale`、`git-overwritten`、`vsc-settings`、`ai-verify`、`ai-forms`、`git-harmless`。
- v1.0 舊 slug 去向：win-cp950、win-ps-redirect、vsc-encoding→win-encoding；git-identity→git-setup；git-email-blocked→git-who；git-main-master、git-unrelated→git-first-push；git-wrong-account→git-repo-not-found；github-collaborator、github-pr→github-share；pages-source、pages-nojekyll→pages-what；py-install、py-requirements→py-three；py-interpreter→py-no-module；py-conda-base→py-conda；rpy-versions、rpy-r8-packages→gh-runtime；rpy-header→gh-script；rpy-init-failed→gh-init-failed；rpy-stubs、cs-red-lines→gh-autocomplete；cs-link→gh-link；cs-rhinocode→gh-rhinocode；ai-no-cli→ai-forms；ai-plan-mode→ai-permissions；ai-delete、ai-approve-fatigue→ai-auto-acted；ai-rules-content→ai-rules；ai-trust→vsc-trust；win-cloud-folder→proj-path。其餘見附錄。

| slug | 型 | 標題 | P | 圖 | 截圖內容 | 來源 | 待測 |
|---|---|---|---|---|---|---|---|
| **win** | | **終端機與 VS Code**（9 張，P1 6 張） | | | | | |
| win-terminal | 觀 | 終端機有三種：PowerShell、cmd、Git Bash | P1 | 2 | ① VS Code 終端機／「+」旁下拉／框三種 ② PowerShell 與 cmd 並排／提示字元／框 PS C:\> | V6 | T4 |
| win-not-found | 狀 | 打指令說找不到：git、python、pip、claude、uv | P1 | 3 | ① PowerShell／剛裝完沒重開／框中文錯誤行 ② 環境變數 Path／編輯中／框新增列 ③ 應用程式執行別名／python.exe 開著／框開關 | W3 W4 W7 A8 A28 L1 | T4 T7 |
| win-exec-policy | 狀 | running scripts is disabled（venv、conda 啟用失敗） | P1 | 1 | ① PowerShell／執行 Activate.ps1／框紅字錯誤 | W1 W12 | T4 |
| win-zh-username | 狀 | 使用者名稱是中文，Rhino Python 或 conda 起不來 | P2 | 1 | ① 中文帳號下的 ScriptEditor／初始化失敗（重現得到才拍）／框訊息 | RH14（未驗證） | T5 |
| win-encoding | 狀 | 中文變亂碼或檔案讀不了（cp950、UTF-16、Big5） | P2 | 2 | ① VS Code 狀態列／Big5 檔亂碼／框編碼標籤 ② 終端機／cp950 traceback／框 codec 名稱 | W2 W5 V8 L1 | T4 |
| vsc-open-folder | 狀 | 開錯資料夾：not a git repository、AI 找不到檔 | P1 | 2 | ① File 選單／開啟中／框 Open Folder ② Explorer／只開檔 vs 開資料夾／①② 標差別 | V9 L1 A25 | T1 |
| vsc-trust | 狀 | VS Code 或 Claude Code 問「信任這個資料夾嗎」 | P1 | 2 | ① VS Code Workspace Trust 對話框／第一次開／框兩個按鈕 ② Claude Code 信任提示／預設選 No／框路徑 | V5 A6 A7 | T7 |
| vsc-settings | 觀 | 使用者設定與工作區設定（.vscode/settings.json） | P2 | 1 | ① Settings 頁／User 分頁／框 User 與 Workspace 切換處 | V7 | — |
| vsc-extensions | 觀 | 要裝的擴充套件：Python、C# Dev Kit | P1 | 1 | ① Extensions 面板／搜 Python／框 ms-python.python 與發行者 | V11 V12 | — |
| **git** | | **Git 與 GitHub**（24 張，P1 15 張） | | | | | |
| git-what | 觀 | Git、GitHub、VS Code 差在哪（repo 與 .git） | P1 | 1 | ① 三格並排：終端機 git status／VS Code Source Control／github.com repo，框同一個 repo 名稱 | L1 | T1 |
| git-commit | 觀 | commit 與歷史（Source Control Graph） | P1 | 2 | ① Graph／展開一個 commit／框代號、訊息、作者、時間 ② Changes 清單／寫好訊息／框 Commit 鈕 | L1 V2 | T1 |
| git-setup | 觀 | 裝好 Git 先設：版本、編輯器、身分（noreply） | P1 | 3 | ① 安裝程式 Choosing the default editor 頁／框下拉選單 ② GitHub Settings > Emails／框 noreply 地址 ③ 終端機 git config／框 user.email | L1 G2 G4 G5 G8 G30 | T1 T2 |
| git-ignore | 觀 | .gitignore：什麼進 Git、什麼不進 | P1 | 1 | ① Explorer＋Source Control／已忽略 .venv／框 .gitignore 內容與清單 | G3 G21 W10 A7 L3 | — |
| git-who | 狀 | Please tell me who you are／push 會公開 email | P1 | 1 | ① VS Code／按 Commit 後／框錯誤對話框 | L1 G9 | T1 T2 |
| git-login | 狀 | push 要我打密碼、登入視窗沒跳出來 | P1 | 2 | ① Credential Manager 視窗／第一次 push／框瀏覽器登入 ② 認證管理員／已登入／框 git:https://github.com | G10 | T2 |
| git-publish | 狀 | commit 了 GitHub 看不到：Publish 與 Sync Changes | P1 | 3 | ① 無遠端／框 Publish to GitHub ② 新 branch／框 Publish Branch ③ 有遠端／框 Sync Changes 與狀態列 ↑1 | V1 V4 G20 | T1 |
| git-rejected | 狀 | push 被拒：rejected（fetch first） | P1 | 1 | ① VS Code／push 失敗／框對話框訊息與按鈕 | L1 G20 | T1 |
| git-conflict | 狀 | 檔案裡出現 <<<<<<< 和 ======= | P1 | 2 | ① 衝突檔／框四個 Accept 選項 ② Merge Editor／三欄／標 Incoming、Current、Result | V3 L1 | T1 |
| git-conflict-gh | 狀 | .gh 衝突：Cannot merge binary files | P1 | 1 | ① Merge Changes 區／.gh 衝突中／標「沒有 Accept，只能二選一」 | L1 G22 G23 | T1 |
| git-first-push | 狀 | 第一次 push：src refspec main、unrelated histories | P1 | 1 | ① 終端機／push 失敗／框錯誤與 branch 名稱 master | G2 G26 G27 L1 | T1 T2 |
| git-secret | 狀 | 密鑰進了 commit 或對話：GH013 | P1 | 2 | ① 終端機／GH013（假 key）／框路徑行號，unblock 網址標「不要點」 ② VS Code／push 失敗／框 Open Git Log | G14 L1 | T2 |
| git-still-tracked | 狀 | 寫進 .gitignore 了，檔案還在變更清單 | P1 | 1 | ① Source Control／.env 已列在 .gitignore／框仍顯示 M 的檔 | L1 G3 L3 | T1 |
| git-undo | 狀 | 改壞了想回到之前（自己改的、AI 改的） | P1 | 3 | ① Discard Changes 確認框／框「無法復原」 ② Graph 右鍵／框 Revert ③ Claude Code /rewind 選單／框還原範圍 | L1 V4 G28 A2 L4 | T1 T7 |
| git-repo-not-found | 狀 | remote: Repository not found（網址或帳號不對） | P1 | 1 | ① 終端機／push 或 clone 失敗／框 remote 那行 | G10 G11（錯誤原文未驗證） | T2 |
| git-branch | 觀 | branch：先在支線上試 | P2 | 1 | ① VS Code 狀態列／新 branch／框 branch 名稱 | L1 | T1 |
| git-overwritten | 狀 | pull 說 local changes would be overwritten | P2 | 1 | ① 終端機／pull 失敗／框檔名與建議 | L1 | T1 |
| git-harmless | 狀 | 嚇人但不是錯：CRLF 警告、檔名變碼、黑底編輯器 | P2 | 2 | ① 終端機／git add／框 LF will be replaced ② merge 後的 Vim／框第一行與狀態列 | L1（Vim 段未驗證） | T1 |
| git-divergent | 狀 | You have divergent branches | P2 | 1 | ① 終端機／pull 失敗／框 hint 那幾行 | L1 | T1 |
| git-index-lock | 狀 | index.lock: File exists | P2 | 1 | ① 終端機／操作中斷後／框錯誤路徑 | 未驗證 | T1 |
| git-too-large | 狀 | push 被擋：檔案太大（.3dm、影片放哪） | P2 | 1 | ① 終端機／push 大檔（假檔）／框錯誤、檔名與大小 | G6 G7 | T2 |
| git-dubious | 狀 | detected dubious ownership | P2 | 1 | ① 終端機／框錯誤與建議指令 | G25 | — |
| git-detached | 狀 | VS Code 左下只剩一串代號 | P2 | 1 | ① 狀態列／切到舊 commit 後／框代號 | V2 | T1 |
| github-share | 觀 | 和別人共用 repo：協作者與 Pull Request | P2 | 2 | ① Collaborators 頁／邀請待接受／框 Pending ② PR 頁／框 Files changed 與 Merge 鈕 | G12 L1 | T2 |
| **pages** | | **網站發布**（5 張，P1 3 張） | | | | | |
| pages-what | 觀 | GitHub Pages：網址、一律公開、發布來源 | P1 | 2 | ① Settings > Pages／Source 下拉展開／框兩個選項 ② 瀏覽器／網站上線／框網址 | G15 G16 G17 | T3 |
| pages-404 | 狀 | 網站顯示 404 | P1 | 2 | ① 瀏覽器 404 頁／框網址 ② repo 檔案清單／框入口檔位置 | G18 | T3 |
| pages-actions-failed | 狀 | 部署失敗：Get Pages site failed 等 | P1 | 2 | ① Actions 分頁／紅叉／框失敗的 run ② run 記錄／展開失敗步驟／框錯誤行 | G29 G16 | T3 |
| pages-stale | 狀 | push 了，網站沒更新 | P2 | 1 | ① Actions 分頁／部署中／框黃點、綠勾或紅叉 | G17 | T3 |
| pages-images | 狀 | 本機正常，網站上破圖 | P2 | 1 | ① 開發者工具 Network／圖片 404／框錯的那段路徑 | 未驗證 | T3 |
| **py** | | **Python 環境**（5 張，P1 4 張） | | | | | |
| py-three | 觀 | 三個 Python，與 venv、uv、conda 怎麼選 | P1 | 1＋繪 | 繪：系統、.venv、Rhino 三個框 ① 終端機 where.exe python／框各行路徑（遮蔽） | RH7 W6 W8 W15 | T4 |
| py-uv | 觀 | 用 uv 開新專案 | P1 | 2 | ① 終端機 uv init、add、run／標 ①②③ ② Explorer／框 pyproject.toml、uv.lock、.venv | W10 | T4 |
| py-no-module | 狀 | 裝了套件還是黃線或 No module named | P1 | 2 | ① 編輯器／import 有黃線／框提示 ② Select Interpreter 清單／框 .venv 那一項 | W9 V10 | T4 |
| py-build-failed | 狀 | Microsoft Visual C++ 14.0 or greater is required／Failed building wheel | P1 | 1 | ① 終端機或 ScriptEditor／pip 安裝失敗／框錯誤行 | RH29 | T4 T5 |
| py-conda | 觀 | conda 與 Miniforge：(base)、服務條款錯誤 | P2 | 2 | ① 終端機／提示字元 (base)／框 ② 終端機／CondaToSNonInteractiveError／框錯誤行 | W11 W13 W16 | T4 |
| **gh** | | **GH Script 與 VS Code**（11 張，P1 10 張） | | | | | |
| gh-runtime | 觀 | Rhino 8 與 9 的 Script 執行環境不一樣 | P1 | 2 | ① R8、R9 ScriptEditor 並排／印 sys.version／框版本 ② 檔案總管 .rhinocode／框兩個環境資料夾（遮蔽） | RH1 RH17 RH28 | T5 |
| gh-script | 觀 | Script 元件：放上畫布、開編輯器、改輸入輸出 | P1 | 3 | ① Maths > Script 面板／框 C# Script 與 Python 3 Script ② 編輯器／開啟中／框編輯區 ③ 輸入端右鍵選單／框改名與 Item／List／Tree Access | RH2 RH4（選單位置未驗證） | T5 T6 |
| gh-script-errors | 觀 | 元件變紅：錯誤在哪看、怎麼複製給 AI | P1 | 2 | ① 畫布／元件紅色＋氣泡／框訊息 ② 編輯器／錯誤輸出／框可複製的原文 | RH4（位置未驗證） | T5 T6 |
| gh-link | 觀 | VS Code 和 GH 怎麼接（總覽） | P1 | 1＋繪 | 繪：VS Code 與 Script 元件讀同一個 repo 檔 ① C#、Python 3 元件編輯器／只剩載入那幾行／框起 | L2 RH4 RH6 RH9 | T5 T6 |
| gh-path | 狀 | #load、# env: 找不到檔：路徑寫法 | P1 | 2 | ① C# 元件／#load 相對路徑失敗／框氣泡 ② Python 3 元件／# env: 絕對路徑＋import 成功／框兩行 | L2 RH4 RH6（中文路徑未驗證） | T5 T6 |
| gh-unchanged | 狀 | 在 VS Code 改了，GH 結果沒變 | P1 | 3 | ① VS Code 分頁／未存檔／框圓點 ② ScriptEditor Tools 選單／框 Reload Python 3 (CPython) Engine ③ C# 元件右鍵／框 Discard Cache | V8 RH2 RH3 RH10 | T5 T6 |
| gh-r-pkg | 狀 | GH 的 Python 說 No module named 'numpy' | P1 | 2 | ① 元件／紅色氣泡 ModuleNotFoundError／框 ② 編輯器／加上 #r: numpy／框那一行 | RH3 RH4 RH5 | T5 |
| gh-pep723 | 觀 | Rhino 9 的 Script Package References（PEP 723） | P1 | 2 | ① R9 Python 3 元件編輯器／PEP 723 區塊／框區塊 ② VS Code 終端機／uv run 同一檔／框輸出 | RH30 RH4（R8 未驗證） | T5 |
| gh-init-failed | 狀 | Python 3 failed initialization／environment is corrupted | P1 | 2 | ① ScriptEditor／初始化失敗／框訊息 ② Tools > Advanced／框 Reset Python 3 (CPython) Runtime | RH14 RH15 RH16 | T5 |
| gh-autocomplete | 狀 | VS Code 裡沒有 Rhino 的自動完成 | P1 | 2 | ① 編輯器／import Rhino 有黃線／框 ② 設好後／打 Rhino. 跳出清單／框補完清單 | RH20 V12（兩案都未驗證） | T5 T6 |
| gh-rhinocode | 觀 | rhinocode：從終端機叫 Rhino 跑腳本 | P2 | 2 | ① Rhino 指令列／StartScriptServer 回應／框 ② 終端機 rhinocode list／框 Rhino ID | RH8（R8；R9 未驗證） | T5 |
| **ai** | | **AI 工具**（10 張，P1 5 張） | | | | | |
| ai-permissions | 觀 | 權限模式與 Plan 模式（Shift+Tab） | P1 | 2 | ① Claude Code 底部模式列／各模式拼成一列／框模式名稱 ② plan 模式產出的計畫／框核准選項 | A1 A13 A16 | T7 |
| ai-auto-acted | 狀 | 它沒問就動手，或每一步都要我按允許 | P1 | 2 | ① 模式列／顯示 auto／框 ② 核准提示／框「以後都允許」與刪檔路徑 | A1 A4 A6 A16 | T7 |
| ai-rules | 觀 | 規則檔：AGENTS.md 寫什麼 | P1 | 2 | ① Explorer／專案根目錄／框 AGENTS.md ② /memory 畫面／框已載入清單 | A3 A4 A14 A19 A21 A26 A27 | T7 |
| ai-rules-ignored | 狀 | AI 不照規則做（含聊太久、deny） | P1 | 2 | ① /context／框 memory files 段 ② settings.json／框 permissions.deny（內容待決定 6） | A3 A4 A5 A7 A11 | T7 |
| ai-rhino-version | 狀 | AI 不知道我用哪版 Rhino | P1 | 1 | ① Rhino 關於視窗／框版本號 | RH1 | — |
| ai-shell | 狀 | AI 給 bash 指令，我的終端機是 PowerShell | P2 | 1 | ① Claude Code 工具呼叫／框工具名稱 Bash | A8 A28 | T7 |
| ai-forms | 觀 | 網頁對話、IDE、CLI：AI 碰得到的不一樣 | P2 | 0＋繪 | 繪：三種介面各碰得到什麼（檔案、終端機、網頁） | A16 A22 A23 | — |
| ai-verify | 狀 | AI 說測過了，GH 跑出來不對 | P2 | 1 | ① AI 回覆「已通過」卻沒附輸出／標「缺證據」 | A4 | — |
| ai-resume | 狀 | 想接著昨天的對話 | P2 | 1 | ① claude --resume 清單／框對話 | A9 | — |
| ai-usage | 狀 | 用量到上限 | P2 | 1 | ① /usage 畫面／框用量條 | A10 A12 | — |
| **proj** | | **專案結構**（2 張，P1 2 張） | | | | | |
| proj-layout | 觀 | 專案資料夾樣板：README 給人、AGENTS.md 給 AI | P1 | 1 | ① Explorer／樣板資料夾樹展開／每個資料夾旁註用途 | L3 A3 | — |
| proj-path | 狀 | 專案放雲端、中文或太深的路徑就出怪事 | P1 | 2 | ① 終端機／bad object refs/desktop.ini／框 ② .venv 內容視窗／框檔案數量 | G1 G24 W14 RH14 L1（長路徑未驗證） | T1 T5 |

**合併後的內容要點**（寫卡時照做，其餘依 §2）

| 卡 | 必收內容 |
|---|---|
| win-not-found | 分頁 git｜python｜pip｜claude｜uv。結論：重開終端機；在 VS Code 裡要把整個 VS Code 關掉重開（未驗證，T4）。python 段收 Microsoft Store 別名；pip 段收 `python -m pip`，以及 pip 警告「...which is not on PATH」；claude 段收 `.local\bin`、`'irm' is not recognized`、`&&` 貼錯終端機，以及舊版錯誤「Claude Code on Windows requires git-bash」與 `CLAUDE_CODE_GIT_BASH_PATH`（更新到新版就好）。`where` 與 `where.exe` 的差別寫一句 |
| git-setup、git-publish | git-setup：Git for Windows 2.56.1 以上（上游修了 6 個漏洞 [G4]，Windows 版以 [G30] release 頁為準）；安裝時把編輯器選成 VS Code，預防 Vim 畫面；先設兩行 `git config --global init.defaultBranch main`、`core.quotepath false`（後者也預防中文檔名變碼）[L1]；noreply 信箱 [G8]。git-publish：收 `ahead of 'origin/main'` 與 `has no upstream branch`；fetch 只寫一句 |
| git-undo、git-repo-not-found | git-undo：只講兩條路：還沒 commit 就 Discard（救不回），已經 commit 就 Revert。reset、reflog 縮成「找人或請 AI 協助」。一行提醒：checkpoint、rewind 不是 Git [A2]。git-repo-not-found：也收 `error: remote origin already exists`、`Permission denied (publickey)`（AI 常給 SSH 網址，改用 HTTPS 網址）、push 到錯帳號 [G11] |
| pages-actions-failed | errors 收 `Get Pages site failed. Please verify that the repository has Pages enabled and configured to build using GitHub Actions` [G29]；`Branch "x" is not allowed to deploy to github-pages due to environment protection rules.`（未驗證）；`Resource not accessible by integration`（未驗證）；workflow 權限 `pages: write`、`id-token: write` |
| proj-path | 專案放 `C:\gh-projects\英文名稱\`；收雲端硬碟、OneDrive、「文件」「桌面」；使用者資料夾被 OneDrive 重新導向也會讓 Rhino Python 起不來 [RH14]；`Filename too long` → `git config core.longpaths true`（未驗證，T1）；空資料夾不上 GitHub 寫在 proj-layout |
| py-three、py-conda | py-three：一張表比較 venv＋pip、uv、conda 各在什麼情況用；requirements.txt 寫一列。裝 Python 用 Python install manager（Microsoft Store 或 `winget install 9NQ7512CXL7T`；先移除舊的 Python launcher，兩者都用 `py`；只支援 Windows 10、Server 2022 以上）[W6][W15]。它預設裝最新版，不一定和 Rhino 9 的 3.13 相同；要用 uv 或 PEP 723 測給 R9 用的程式碼，就釘 3.13（未驗證，T5）。py-conda：`conda config --set auto_activate false`；`CondaToSNonInteractiveError: Terms of Service have not been accepted` → `conda tos accept` [W16] |
| gh-runtime、gh-script、gh-link | gh-runtime：Rhino 8 用 Python 3.9、Rhino 9 用 3.13 與 .NET 10，套件不共用 [RH1]；R8 新版套件裝不起來 [RH17]；**Windows 10 只能用 Rhino 8**（R9 官方系統需求列為不支援 [RH28]）。gh-script：找到元件、雙擊開編輯器、輸入輸出改名、Item／List／Tree Access；第一行 `#! python 3` 一句 [RH2]。gh-link：分頁 C#｜Python。自己的程式碼：C# `#load`、Python `# env:`；套件：C# `#r "nuget: 名稱, 版本"`、Python `#r:`、`#venv:`、R9 Script Package References（連到 gh-pep723）；從終端機跑：rhinocode（一句）。程式碼放 repo，元件只放載入那幾行 |
| gh-path、gh-unchanged | gh-path：`#load` 在 GH 元件只有絕對路徑可用（R8 實測 [L2]，R9 未驗證）；`# env:` 官方範例用 `/` [RH4]；中文、空格路徑（未驗證，T5、T6）。gh-unchanged：依序查：① 分頁上的未存檔圓點（File > Auto Save）② Python：Reload Python 3 (CPython) Engine，GH 元件是否因此重新 import 未驗證，備案 `importlib.reload` ③ C#：元件右鍵 Discard Cache |
| gh-r-pkg、gh-pep723 | gh-r-pkg：官方寫法 `#r: numpy`（另有 `#requirements:`）[RH4]；`#venv: 名稱` 只是在 Rhino 環境下另開 site-envs，不是標準 venv [RH5]；有空格、沒空格兩種寫法是否都接受，T5 測；編譯失敗連到 py-build-failed。gh-pep723：同一個 .py 在系統 Python 用 `uv run`、在 R9 自動裝套件；`#r "pip: --editable 路徑"`、git 來源、yak 各一句；R8 是否可用未驗證；官方網址 M0 由 RH4 頁面取得 |
| gh-init-failed、gh-autocomplete | gh-init-failed：errors 另收 `Error Initializing Python 3`、`Value cannot be null. (Parameter 'source')`；先跑 `_RhinoCodeLogs`、`_SystemInfo`；完全關閉 Rhino 後才刪 `.rhinocode` [RH14]；Anaconda 留下的 PYTHONPATH、pip.ini [RH16]。gh-autocomplete：分頁 Python｜C#。Python：stubs 用 `python.analysis.extraPaths`，資料夾名帶 SR 版號，放使用者設定，不進 Git；C#：要有 .csproj 加 NuGet 參考。兩案都未驗證 |
| ai-permissions、ai-auto-acted | ai-permissions：Claude Code v2.1.283 起，互動終端機與 VS Code 的 session 預設就是 auto；原生 Windows 需 v2.1.233 以上（T7 確認）；Shift+Tab 順序：auto → default → acceptEdits → plan → bypassPermissions（啟用時才有）[A1]；Codex、Copilot 各一列對照。ai-auto-acted 的原因寫「預設就是 auto」，要每步確認就切 default；每一步都要按允許，多半是 Copilot、Codex 或自己切到 default；AI 刪檔的確認框收在這張 |
| ai-rules、ai-rules-ignored | ai-rules：① 只有 AGENTS.md 就夠，Claude Code v2.1.277 起，沒有 CLAUDE.md 與 CLAUDE.local.md 時直接讀 AGENTS.md，但要抓得到 feature flag，部分舊 session 不支援 [A26][A27] ② 需要 Claude 專用規則或想保險時，再建 CLAUDE.md 寫一行 `@AGENTS.md`；以 A3 為準，M0 重讀；寫什麼、不寫什麼併在這張。ai-rules-ignored 三個原因：檔沒被讀（CLAUDE.local.md 讓 AGENTS.md 不被讀；不讀 AGENTS.local.md、AGENTS.override.md、.agents/）；聊太久（`/context`、`/compact`、`/clear`）；規則只是建議，deny 才是鎖（auto 模式下 deny 是唯一的硬鎖） |
| ai-rhino-version、ai-shell | ai-rhino-version：規則檔第一段寫 Rhino 版本、GH1、語言；一句「AI 可能編出不存在的 API，把錯誤原文和 Rhino 版本貼回給 AI」。ai-shell：裝了 Git for Windows，Claude Code 就用 Git Bash 跑指令，沒裝時用 PowerShell（v2.1.120 起，單一來源 [A28]） |

## 4 怎麼找答案

| 入口 | 做法 | 依據 |
|---|---|---|
| 首頁 ① | 錯誤訊息總表連結，提示用 Ctrl+F 找原文（`tools/gen.py` 收集所有 `errors` 欄，產生 `errors.md`）。不放搜尋框，站內搜尋關閉（決定 14） | 使用者 2026-11-29 |
| 首頁 ③ | 沒有錯誤訊息的現象三格，每格最多 6 張：**改了卻沒變**（gh-unchanged、pages-actions-failed、git-still-tracked、ai-rules-ignored、py-no-module、gh-r-pkg）；**東西不見**（pages-404、git-publish、vsc-open-folder、git-undo、proj-layout、gh-path）；全部是 P1，P2 上線後再補；**不知道選哪個**（py-three、pages-what、ai-permissions、win-terminal、gh-link、gh-runtime） | — |
| 首頁 ④ 兩個入口 | **我會 GH、第一次碰 Script**：gh-runtime → gh-script → gh-script-errors → gh-link → gh-path → gh-unchanged → gh-r-pkg。**我用 AI 寫東西、第一次碰 Git／環境**：win-terminal → win-not-found → git-what → git-setup → git-publish → git-undo → py-three → ai-permissions。只是起點清單，不是課程 | — |
| 首頁提示 | 三行：「本手冊以 GH1 為主」[RH13]；「Windows 10 只能用 Rhino 8」[RH28]；「截圖是亮色主題，你的畫面可能是深色，內容相同」（切換位置寫在 vsc-settings） | — |
| 側欄 | 7 區：終端機與 VS Code、Git 與 GitHub、網站發布、Python 環境、GH Script 與 VS Code、AI 工具、專案結構；區內觀念卡在前 | — |
| 分頁 | 連動分頁（`content.tabs.link`），選過一次全站記住：C#｜Python、Rhino 8｜Rhino 9；卡片標題旁依 `rhino` 欄顯示 R8、R9 徽章 | [S6] |
| 卡片之間 | 觀念卡的「常見狀況」連到狀況卡，狀況卡的原因連回觀念卡；還沒上線的卡不放連結 | — |

## 5 截圖規範

| 項目 | 規範 | 依據 |
|---|---|---|
| **介面語言**（M0 定，決定 1） | Windows 用 zh-TW（讀者的錯誤訊息是中文）；VS Code、Rhino／GH、Claude Code 用英文介面，不裝繁中語言包；GitHub 網頁用英文。卡片寫按鈕名一律「英文名（中文介面名）」，例如 Open Folder（開啟資料夾，僅示意）；中文名在 M1 暫時把顯示語言切成中文、照實機畫面抄下再切回（T4、T5），沒有中文介面的只寫英文 | 審查一 |
| 工具 | ShareX 22.x（M0 記下實際版本）：先確認自動上傳是關的；用內建編輯器的框線與步驟編號 | [S17] |
| 環境 | 另建英文名稱的 Windows 帳號 `handbook`，專案放 `C:\gh-projects\`；顯示縮放 100%；應用程式視窗 1280×800 | [S13] |
| 深淺色 | 只拍亮色主題；網站深色模式下，圖片加淺色外框 | [S16] |
| 裁切 | 只留相關區域，但至少保留上一層的標題列或選單列，讓讀者找得到位置 | 審查一 |
| 尺寸與格式 | 寬 1000 px 以內；無損 WebP 或壓縮過的 PNG；目標 150 KB，上限 250 KB；不用 GIF，必要時用 MP4／WebM 循環短片（每段 2 MB 內，全站 5 段內） | [S11][S12][S14] |
| 標註 | 方角外框，全站一種顏色 `#E5484D`，線寬 3 px；①②③ 對應解法步驟；框旁文字 ≤8 字 | [S12][S16] |
| 遮蔽 | 100% 不透明色塊，不用模糊：帳號名稱、email、頭像、`C:\Users\<名字>`、token、私人 repo 名稱 | [S13] |
| 檔名 | `<slug>__<兩位序號>-<內容>__<環境>.webp`，例如 `git-rejected__01-error__vsc1.xx.webp` | [S12] |
| 環境後綴（固定清單） | 每張只帶畫面主角的一個後綴：`win11`、`git<主.次>`、`vsc<主.次>`、`r8`、`r9`、`cc<主.次.修>`（Claude Code）、`uv<主.次>`、`py<主.次>`；網頁畫面用 `web-<YYYY-MM>` | 審查一 |
| alt 文字 | 以「截圖：」開頭，40–150 字，描述框起來的地方 | [S11] |
| 拍什麼、不拍什麼 | 照 §3「截圖內容」欄拍；「解好了」預設不拍；不拍「點 X > Y」的簡單導覽、經常變動的側欄 | [S15] |
| 儲存 | 直接 commit，不用 LFS（Pages 不能用 LFS） | [G7] |
| 更新 | ① 每學期開始或大版本更新時，`lint_cards` 依檔名後綴列出比現行版本舊的圖 ② 介面改名時，先改卡片文字並把 `verified` 改成 `untested` ③ 重拍、重測後改回 `tested` | — |

## 6 repo 與網站

```
gh-vibe-handbook/
├─ AGENTS.md         # 維護規則：只用繁中、frontmatter 必填、數字附來源、截圖去識別化
├─ CLAUDE.md         # 一行 @AGENTS.md：保險做法，不是必要（見 ai-rules）；不建 CLAUDE.local.md [A3]
├─ README.md  requirements.txt  curriculum.yml   # 維護說明；釘 Markdown 套件版本；課程結構與網站名稱（2026-11-29 停用 Zensical 後改）
├─ theme/            # 網站外框：base.css、site.js、anim-sprite.html（tools/build.py 套用）
├─ docs/  index.md  errors.md（產生）  win/ git/ pages/ py/ gh/ ai/ proj/  assets/shots/<slug>/
├─ test-logs/  tools/（lint_cards 含截圖檢查、check_zh_tw、check_deid、gen_errors）  archive/  .github/workflows/docs.yml
```

- **建站**：2026-11-29 起停用 Zensical，改用 `tools/build.py`（見開頭的決定）；以下 Zensical 的敘述只留作紀錄。原寫：Zensical 目前 0.1.4（2026-11-27 發布，beta，需要 Python 3.11 以上），M0 再看有沒有更新版 [S18][S2]。連動分頁 `content.tabs.link` [S6]；站內搜尋以 `[project.plugins.search] enabled = false` 關閉（決定 14）；截圖放大、亮暗兩版圖、圖片壓縮、提示框原生支援 [S4]；`zensical new` 產生 Actions workflow [S5]。
- **退路**：讀得懂 `mkdocs.yml`，理論上可退回 Material 9.8（2027-05-05 停止維護），未驗證 [S3][S1]。不選 Material 單獨用、MkDocs 2.0、Starlight、Docusaurus、VitePress（理由見 v1.0 草稿 §6）[S7][S8][S9][S10]。

**GitHub Pages 與公開**

| 事實 | 對策 | 依據 |
|---|---|---|
| Source 設 GitHub Actions；網址 `<帳號>.github.io/vibe-coding-basic-leaning`（2026-11-29 repo 改名，原為 gh-vibe-handbook）；限制：網站 1 GB、頻寬軟上限每月 100 GB、單次部署 10 分鐘逾時，自訂 workflow 不受每小時 10 次的限制 | workflow 以 `zensical new` 產生的為底，不抄舊教學；不設自訂網域 | [S5][G19] |
| GitHub Free 只能從 public repo 發布；Pro 可從 private 發布，但網站一樣公開 | repo 設 public；草稿另放 private | [G17] |
| 每筆 commit 都帶作者 email；截圖和文字可能有個資 | 維護者用 noreply；`check_deid` 掃 commit email、`C:\Users\`、`ghp_`、`sk-`；PR 勾選「已遮蔽」 | [G8][S13] |
| 廠商介面截圖的公開轉載授權 | 未查證，見決定 9 | — |

## 7 製作順序

時程從 2026-12-01 起算；115-2 開學日未查證，開站目標見決定 7。

| 里程碑 | 內容 | 完成條件 |
|---|---|---|
| **M0 骨架**（12/01–12/07） | 定決定 1（介面語言）；v1.0 草稿存進 `archive/`；建 repo、AGENTS.md、`mkdocs.yml`、兩種卡片樣板；CI：`lint_cards`、`check_zh_tw`、`check_deid`；設好 `handbook` 帳號與 ShareX；跑 T8；第一次部署 | 網站上線、CI 全綠，故意放錯的樣本會被擋下 |
| **M1 實測＋截圖**（12/08–01/04） | 依 T1–T7 實測，邊測邊照 §3「截圖內容」拍，錯誤原文記進 `test-logs/` | P1 的每個待測都有結論、都有截圖；沒過的降 P2 或寫備案 |
| **M2 寫 P1 卡**（01/05–01/25） | 依 §2 寫卡；填 `verified`、`errors`；產生 `errors.md`；做首頁 | P1 全部上線；截圖檢查與去識別化稽核通過；隨機抽 10 句錯誤原文都能在錯誤訊息總表用 Ctrl+F 找到對應的卡 |
| **M3 P2 卡**（開站後）／**M4 維護**（每學期、每次大版本） | M3 流程同 M1–M2；M4 依 §5 更新，2027-05-05 前決定 Zensical 的去留 | P2 全部上線；待重測清單清空 |

**實測項目**（Windows 11、`handbook` 帳號、Windows PowerShell 5.1、VS Code）

| 代號 | 內容 |
|---|---|
| T1 Git 本機 | Git for Windows 2.56.1（記下實際版本），PowerShell 與 VS Code Source Control 各跑一次：未設身分、push 被拒、文字衝突、.gh 衝突、中文檔名、CRLF 警告、main 與 master、Discard、Revert、divergent branches、index.lock、`Filename too long` 與 `core.longpaths`。截下安裝程式「Choosing the default editor」頁當作來源；記下 merge 訊息畫面的關鍵句（例如「Please enter a commit message to explain why this merge is necessary」）；確認 Graph 右鍵選單、Publish 系列按鈕的名稱、雲端資料夾的 desktop.ini。L1 是在 2.46.2、Git Bash 上測的，要重測 |
| T2 GitHub | 拋棄式 repo：瀏覽器登入（Credential Manager）、noreply、假 key 觸發 GH013、Repository not found、remote origin already exists、publickey；P2 順便測：檔案太大、email 被擋、錯帳號、協作者、PR |
| T3 Pages | 拋棄式 public repo：Actions 部署、404 情境、`.nojekyll`（只在 Deploy from a branch 才需要）、圖片路徑的大小寫與 `/` 開頭；Source 沒設成 GitHub Actions 就跑 workflow、從非 main 分支部署，取得錯誤原文 |
| T4 Windows／Python | 「找不到指令」的 PowerShell 中文、cmd 中文原文（英文寫法取自來源頁原文）；在 VS Code 裡裝新工具後，重開終端機夠不夠、還是要整個 VS Code 重開；Python install manager、`py list`、和舊 launcher 衝突時的訊息；App execution alias；pip 的 not on PATH 警告；執行原則錯誤的中文原文；`where` 與 `where.exe`；`py -m venv`、Select Interpreter、Pylance 黃線；uv 的 `init`、`add`、`run`；PowerShell `>` 產生的檔案編碼；cp950；conda ToS 錯誤；VS Code 暫時切中文顯示語言，抄下卡片用到的中文介面名 |
| T5 Rhino Python 與 Script 元件（R8 最新 SR、R9.1 各一次） | Rhino 暫時切中文介面，抄下用到的中文選單名；Script 元件的面板位置、開編輯器的方法、輸入輸出改名、Item／List／Tree Access 選單、錯誤氣泡與複製錯誤原文的方法；`sys.version`；`#r:` 與 `# r:`、`#venv:` 與 `# venv:` 是否都接受；PEP 723、`#r "pip: --editable"` 在 R9 與 R8 能否用；`# env:` 加 Reload Engine 後 GH 元件是否重新 import（不行就試 `importlib.reload`）；中文、空格路徑；stubs 兩案；Reset Runtime 選單位置；中文使用者名稱帳號能否初始化 `.rhinocode`；`py313-rh9` 資料夾名稱；`Rhino 9\System` 是否存在、R8 與 R9 並存時的 `rhinocode list` |
| T6 C# Script 元件（R8、R9） | `#load` 相對與絕對路徑、中文路徑；外部 .cs 改了是否一定要 Discard Cache；`#r "nuget: …"`；VS Code 沒存檔時 GH 是否讀到舊檔；.csproj 補完方案 |
| T7 AI | 截圖確認預設 auto 與 Shift+Tab 順序（default 在介面上是否顯示 Manual）；原生 Windows v2.1.233 的說法；AGENTS.md 直接讀取與 feature flag、CLAUDE.local.md 的影響；Git Bash 或 PowerShell（v2.1.120 說法）；信任提示；`/rewind` 救不回哪些改動、`/context`、`/compact`、Plan 的核准流程；Codex、Copilot 權限選單的實際名稱 |
| T8 Zensical | M0 最新版建 10 張樣本卡：① 錯誤訊息總表正確收錄含 `<<<<<<<`、`'cp950'`、`GH013` 的原文 ② 連動分頁 ③ 圖片放大 ④ abbr 滑鼠提示；Actions 部署到拋棄式 repo；同一份 `mkdocs.yml` 能否用 Material 9.8 建置 |

## 8 決定（2026-11-29 定案）

使用者 2026-11-29：「全部依照意見定案並且不需要增加任何搜尋框」。下表「定案」欄即原建議內容；決定 14 為同日新增。

| # | 決定 | 定案 |
|---|---|---|
| 1 | **介面語言**（M0 前要定，擋住 M1 開拍） | Windows zh-TW；VS Code、Rhino／GH、Claude Code、GitHub 網頁英文；按鈕寫「英文名（中文介面名）」（§5） |
| 2 | 預設用哪一版 Rhino 截圖 | Rhino 9＋GH1，只在步驟不同時補 R8 分頁。R9 不支援 Windows 10 是官方說法 [RH28]；讀者多數用 Win10 的話，改成 R8 為主 |
| 3 | AI 卡以哪個工具截圖 | Claude Code；Codex、Copilot 只出現在 `ai-permissions`、`ai-rules` 的對照列 |
| 4 | 只拍亮色主題 | 同意，首頁加一句說明（§4） |
| 5 | GitHub 畫面用哪個帳號截圖 | 先用本人帳號、事後遮蔽；服務條款對一人一個免費帳號的規定未查證，查過再決定要不要開示範帳號 |
| 6 | `ai-rules-ignored` 的 deny 範例內容 | 草案：deny `Read(./.env)`、`Read(./.env.local)`、`Read(./secrets/**)`；`Bash(git push *)` 執行前先問 [A4]。已定案，可在 `ai-rules-ignored` 放範例片段（只是範例，不在任何 repo 建檔） |
| 7 | 開站日與 P1 範圍 | 2027-01 底開站（開學日未查證）。時間不夠時先延 P1 中未驗證成分最多的：gh-autocomplete、gh-pep723 的 R8 段、proj-path 的長路徑段 |
| 8 | 這個 repo 要不要加進 `~/.claude/CLAUDE.md` 的 Ollama 分級清單 | 由使用者本人決定並自己修改，代理不得代改；卡片短，多半 Claude 直接寫較划算 |
| 9 | 廠商介面截圖公開轉載的授權 | 開站前查 McNeel、Microsoft、GitHub 的政策；在那之前只截自己的操作畫面，不搬官方文件裡的圖 |
| 10 | 英文版 | 不做；要做的話建站工具要重新評估 |
| 11 | repo 名稱與擁有者 | 2026-11-29 改名為 `vibe-coding-basic-leaning`（原為 `gh-vibe-handbook`，文件內的專案代號沿用舊名），放個人帳號；公開後改名會讓網址改變 |
| 12 | 舊素材（Git 草稿 L1、11 月建議文件 L2） | 內容拆進卡片後，原檔加一行「已由 gh-vibe-handbook 取代」，原檔不刪 |
| 13 | RhinoAI 面板與 MCPConnect 收不收 | 不收（本版範圍只有 Script 元件與 VS Code 的連接）；要收的話，在 AI 區加一張 P2，仍在 12 張上限內 |
| 14 | 搜尋框 | 不放：首頁不放搜尋框、站內搜尋關閉；錯誤原文改由錯誤訊息總表＋Ctrl+F 查（2026-11-29 新增） |

## 9 參考來源

類型：官＝官方文件、單＝單一來源（第三方或論壇）、本＝本機草稿（不公開，只寫簡稱）、課＝課程網站、多＝多來源。未寫日期者皆為 2026-11-28 讀取。代號沿用 v1.0，刪卡後不再引用的代號留空號，不重編。

**本機草稿（本）**：L1 Git 章草稿 `手冊草稿_git`（Git 2.46.2、Git Bash 實測）｜L2 `11月回顧_長期教學文件建議.md`｜L3 `1110_AI工具與專案開工_教學大綱.md`｜L4 `1117_AI協作實戰_教學大綱.md`｜L5 本 repo 的 `test-logs/`（2026-11-29 實測紀錄；Git for Windows 2.46.2、Git Bash）

**Git／GitHub**：G1 https://git-scm.com/docs/gitfaq （官）｜G2 https://git-scm.com/docs/git-init （官）｜G3 https://git-scm.com/docs/gitignore （官）｜G4 https://github.blog/open-source/git/git-security-vulnerabilities-announced-7 （官，2026-11-10）｜G5 https://git-scm.com/install/windows （官）｜G30 https://github.com/git-for-windows/git/releases （官）｜G6 https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github （官）｜G7 https://docs.github.com/repositories/working-with-files/managing-large-files/about-git-large-file-storage （官）｜G8 https://docs.github.com/en/account-and-profile/reference/email-addresses-reference （官）｜G9 https://docs.github.com/en/account-and-profile/how-tos/email-preferences/blocking-command-line-pushes-that-expose-your-personal-email-address （官）｜G10 https://docs.github.com/en/get-started/getting-started-with-git/caching-your-github-credentials-in-git ；https://docs.github.com/en/get-started/git-basics/why-is-git-always-asking-for-my-credentials （官）｜G11 https://github.blog/changelog/2026-11-19-github-desktop-now-supports-multiple-accounts-per-host （官）｜
G12 https://docs.github.com/en/account-and-profile/reference/permission-levels-for-a-personal-account-repository （官）｜G14 https://docs.github.com/en/code-security/concepts/secret-security/push-protection ；https://docs.github.com/en/code-security/how-tos/secure-your-secrets/work-with-leak-prevention/push-protection-on-the-command-line （官）｜G15 https://docs.github.com/en/pages/getting-started-with-github-pages/about-github-pages （官）｜G16 https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site （官）｜G17 https://docs.github.com/en/pages/getting-started-with-github-pages/creating-a-github-pages-site （官）｜G18 https://docs.github.com/en/enterprise-cloud@latest/pages/getting-started-with-github-pages/troubleshooting-404-errors-for-github-pages-sites （官）｜G19 https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits （官）｜G20 https://docs.github.com/en/desktop/making-changes-in-a-branch/pushing-changes-to-github-from-github-desktop ；https://docs.github.com/en/desktop/making-changes-in-a-branch/managing-branches-in-github-desktop （官）｜G21 https://github.com/github/gitignore （官）｜G22 https://discourse.mcneel.com/t/version-control-for-gh/128645 （單）｜G23 https://swcarpentry.github.io/git-novice/09-conflict.html （課）｜G24 https://stackoverflow.com/questions/74754620/git-bad-object-desktop-ini （單）｜
G25 https://support.atlassian.com/bitbucket-cloud/kb/git-command-returns-fatal-error-detected-dubious-ownership/ （單）｜G26 https://www.git-tower.com/learn/git/faq/fatal-refusing-to-merge-unrelated-histories （單）｜G27 https://jeffbailey.us/blog/2026/09/20/git-src-refspec-does-not-match-any （單）｜G28 https://happygitwithr.com/ （課）｜G29 https://github.com/actions/configure-pages/issues/83 （單）｜G31 https://github.blog/changelog/2026-08-27-github-classroom-deprecated ；https://github.blog/changelog/2026-05-26-github-classroom-sign-ups-are-no-longer-available （官）

**Git 課（2026-11-29 新增）**：G40 https://git-scm.com/docs/git-status （官）｜G41 https://git-scm.com/docs/git-diff （官）｜G45 https://git-scm.com/docs/git-log （官）｜G46 https://git-scm.com/docs/git-show （官）｜G47 https://git-scm.com/docs/git-tag （官）｜G49 https://git-scm.com/docs/git-config （官）｜G50 https://git-scm.com/docs/git-restore （官）｜G51 https://git-scm.com/docs/git-reset （官）｜G52 https://git-scm.com/docs/git-revert （官）｜G53 https://git-scm.com/docs/git （官）｜G55 https://git-scm.com/docs/git-remote （官）｜G56 https://git-scm.com/docs/git-clone （官）｜G57 https://docs.github.com/en/get-started/git-basics/managing-remote-repositories （官）｜G58 https://docs.github.com/en/repositories/working-with-files/using-files/downloading-source-code-archives （官）｜G59 https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks/fork-a-repo ；https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/working-with-forks/syncing-a-fork ；https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/creating-a-pull-request-from-a-fork （官）｜G60 https://git-scm.com/docs/git-push （官）｜G61 https://git-scm.com/docs/git-fetch （官）｜G62 https://git-scm.com/docs/git-pull （官）｜G63 https://docs.github.com/en/get-started/using-git/pushing-commits-to-a-remote-repository （官）｜G64 https://docs.github.com/en/get-started/using-git/getting-changes-from-a-remote-repository （官）｜G65 https://git-scm.com/docs/git-merge （官）｜G66 https://git-scm.com/docs/git-stash （官）｜G67 https://git-scm.com/docs/git-cherry-pick （官）｜G70 https://git-scm.com/docs/git-rebase （官）｜G72 https://git-scm.com/docs/git-worktree （官）｜G82 https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/addressing-merge-conflicts/about-merge-conflicts （官）｜G83 https://git-scm.com/docs/gitworkflows （官）｜G84 https://docs.github.com/en/get-started/using-github/github-flow （官）｜V20 https://code.visualstudio.com/docs/sourcecontrol/branches-worktrees （官）｜V26 https://code.visualstudio.com/docs/sourcecontrol/staging-commits （官）｜V29 https://code.visualstudio.com/docs/sourcecontrol/github （官）

**初學者審查後新增（2026-11-29 讀取）**：V30 https://code.visualstudio.com/docs/setup/windows （官）｜V31 https://code.visualstudio.com/docs/terminal/basics （官）｜V32 https://code.visualstudio.com/docs/editing/workspaces/workspaces （官）｜V33 https://code.visualstudio.com/docs/getstarted/userinterface （官）｜V34 https://code.visualstudio.com/download （官）｜G90 https://docs.github.com/en/get-started/start-your-journey/creating-an-account-on-github （官）｜G93 https://docs.github.com/en/repositories/creating-and-managing-repositories/creating-a-new-repository （官）｜G94 https://docs.github.com/en/migrations/importing-source-code/using-the-command-line-to-import-source-code/adding-locally-hosted-code-to-github （官）｜G95 https://docs.github.com/en/repositories/creating-and-managing-repositories/quickstart-for-repositories （官）｜W17 https://learn.microsoft.com/en-us/powershell/scripting/windows-powershell/starting-windows-powershell （官）

**VS Code（全部官方）**：V1 https://code.visualstudio.com/docs/sourcecontrol/repos-remotes｜V2 https://code.visualstudio.com/docs/sourcecontrol/history｜V3 https://code.visualstudio.com/docs/sourcecontrol/merge-conflicts｜V4 https://code.visualstudio.com/docs/sourcecontrol/quickstart｜V5 https://code.visualstudio.com/docs/editor/workspace-trust｜V6 https://code.visualstudio.com/docs/terminal/profiles｜V7 https://code.visualstudio.com/docs/configure/settings｜V8 https://code.visualstudio.com/docs/editing/codebasics｜V9 https://code.visualstudio.com/docs/python/python-tutorial｜V10 https://code.visualstudio.com/docs/python/environments｜V11 https://marketplace.visualstudio.com/items?itemName=ms-python.python｜V12 https://marketplace.visualstudio.com/items?itemName=ms-dotnettools.csdevkit

**Windows／Python**：W1 https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.security/set-executionpolicy?view=powershell-7.6 （官）｜W2 https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_character_encoding?view=powershell-5.1 （官）｜W3 https://stackoverflow.com/questions/67693360/command-where-python-does-not-return-anything-in-powershell （單）｜W4 https://dev.to/kausarraza/python-is-not-recognized-as-an-internal-or-external-command-every-fix-3ii7 （單）｜W5 https://vervecode.dev/workflow/python-cp950-utf8 （單）｜W6 https://docs.python.org/3/using/windows.html （官）｜W7 https://nilaykabariya.blog/fixes/python-was-not-found-microsoft-store-windows （單）｜W8 https://packaging.python.org/en/latest/guides/installing-using-pip-and-virtual-environments （官）｜W9 https://github.com/microsoft/pylance-release/blob/main/docs/howto/unresolved-imports.md （官）｜W10 https://docs.astral.sh/uv/guides/projects ；https://docs.astral.sh/uv/concepts/projects/layout （官）｜W11 https://www.anaconda.com/legal ；https://github.com/conda-forge/miniforge （官）｜W12 https://github.com/conda/conda/issues/15762 （單）｜
W13 https://docs.conda.io/projects/conda/en/latest/configuration.html （官）｜W14 https://discuss.python.org/t/venvs-silently-install-25-000-files-a-real-problem-for-users-on-google-drive/106492 （單）｜W15 https://www.python.org/downloads/release/pymanager-262/ （官）｜W16 https://www.anaconda.com/docs/getting-started/tos-plugin （官）

**Rhino／Grasshopper**：RH1 https://developer.rhino3d.com/guides/general/new-in-v9/ （官）｜RH2 https://developer.rhino3d.com/guides/scripting/scripting-python （官）｜RH3 https://developer.rhino3d.com/guides/rhinopython/python-3-in-rhino （官）｜RH4 https://developer.rhino3d.com/guides/scripting/scripting-component （官）｜RH5 https://developer.rhino3d.com/guides/scripting/advanced-pyvenvs （官）｜RH6 https://developer.rhino3d.com/guides/rhinopython/python-packages （官）｜RH7 https://developer.rhino3d.com/guides/scripting/advanced-langinit （官）｜RH8 https://developer.rhino3d.com/guides/scripting/advanced-cli （官）｜RH9 https://developer.rhino3d.com/guides/scripting/scripting-csharp （官）｜RH10 https://developer.rhino3d.com/guides/scripting/scripting-gh-csharp （官）｜RH13 https://www.rhino3d.com/en/stories/grasshopper-2/ （官）｜RH14 https://discourse.mcneel.com/t/python3-c-failing-in-rhino-9-beta-even-after-deleting-rhinocode/220716 （單，未下結論）｜
RH15 https://discourse.mcneel.com/t/script-editor-python-3-9-10-initialization-fails/203491 （單）｜RH16 https://discourse.mcneel.com/t/rhino-fails-to-install-python-runtime/191900 （單）｜RH17 https://discourse.mcneel.com/t/rhino-wip-feature-python-3-13/205209 （單）｜RH20 https://www.applicraft.com/tips/rhinoceros/rhino_pythonide （單）｜RH28 https://www.rhino3d.com/9/system-requirements （官，取代 RH27）｜RH29 https://discourse.mcneel.com/t/scripteditor-rhino-wip-9/214039 （單）｜RH30 https://developer.rhino3d.com/guides/scripting/advanced-packages （官，Script Package References；v1.2 新增，寫卡代理在研究筆記找到）

**AI 工具**：A1 https://code.claude.com/docs/en/permission-modes （官）｜A2 https://code.claude.com/docs/en/checkpointing （官）｜A3 https://code.claude.com/docs/en/memory （官）｜A4 https://code.claude.com/docs/en/best-practices （官）｜A5 https://code.claude.com/docs/en/context-window （官）｜A6 https://code.claude.com/docs/en/security （官）｜A7 https://code.claude.com/docs/en/permissions （官）｜A8 https://code.claude.com/docs/en/setup ；https://code.claude.com/docs/en/troubleshoot-install ；https://code.claude.com/docs/en/quickstart （官）｜A9 https://code.claude.com/docs/en/sessions （官）｜A10 https://code.claude.com/docs/en/commands （官）｜A11 https://code.claude.com/docs/en/debug-your-config （官）｜A12 https://claude.com/pricing （官）｜
A13 https://developers.openai.com/codex/sandboxing ；https://developers.openai.com/codex/permission-modes （官）｜A14 https://developers.openai.com/codex/guides/agents-md （官）｜A16 https://code.visualstudio.com/docs/agents/run/approvals ；https://code.visualstudio.com/docs/agents/planning ；https://code.visualstudio.com/docs/copilot/reference/copilot-vscode-features ；https://code.visualstudio.com/docs/copilot/chat/chat-checkpoints （官）｜A19 https://docs.github.com/en/copilot/how-tos/configure-custom-instructions/add-repository-instructions （官）｜A21 https://www.linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation （官）｜A22 https://missing.csail.mit.edu/2026/agentic-coding （課）｜A23 https://academy.claude.com/courses/claude-code-101 （官）｜A25 https://support.claude.com/en/articles/14553413-claude-code-cheatsheet （官）｜A26 https://infoworld.com/article/4224410/claude-code-now-also-accepts-instructions-in-openais-agents-md-format.html （單）｜A27 https://devops.com/claude-code-adds-agents-md-fallback-cutting-instruction-file-sprawl/ （單）｜A28 https://github.com/anthropics/claude-code/issues/53068 （單，引用 changelog v2.1.120）

**建站與截圖**：S1 https://squidfunk.github.io/mkdocs-material/changelog （官）｜S2 https://github.com/zensical/zensical/releases ；https://zensical.org/upcoming-changes （官）｜S3 https://zensical.org/docs/compatibility/mkdocs/plugins （官）｜S4 https://zensical.org/docs/authoring/diagrams （官）｜S5 https://zensical.org/docs/publish-your-site （官）｜S6 https://zensical.org/docs/authoring/content-tabs ；https://github.com/zensical/zensical/releases/tag/v0.0.52 （官）｜S7 https://starlight-changelog.netlify.app/ ；https://github.com/Pagefind/pagefind/issues/1237 （多）｜S8 https://docusaurus.io/docs/markdown-features/tabs （官）｜S9 https://vitepress.dev/reference/default-theme-search （官）｜S10 https://squidfunk.github.io/mkdocs-material/blog/2026/02/18/mkdocs-2.0 （官）｜S11 https://docs.github.com/en/contributing/writing-for-github-docs/creating-screenshots （官）｜S12 https://docs.gitlab.com/development/documentation/styleguide/images_and_diagrams （官）｜
S13 https://developers.google.com/style/images （官）｜S14 https://web.dev/articles/replace-gifs-with-videos （官）｜S15 https://developers.cloudflare.com/style-guide/documentation-content-strategy/component-attributes/images-and-diagrams （官）｜S16 https://support.mozilla.org/en-US/kb/how-to-make-screenshots （官）｜S17 https://getsharex.com/changelog （官）｜S18 https://pypi.org/project/zensical/ （官）

**不再引用的 v1.0 代號**：G13、RH11、RH12、RH18、RH19、RH21–RH27、A15、A17、A18、A20、A24（所屬卡已刪或已合併）。

## 附錄 修訂紀錄

審查一＝精簡／新手觀點（R1-xx），審查二＝事實／涵蓋觀點（R2-xx）。「使用者」指這次新增的使用者限制。

| # | 審查意見 | 處理 |
|---|---|---|
| R1-01 | 沒規定截圖的介面語言 | 採用：§5 加「介面語言」列與按鈕命名規則；列為決定 1（M0） |
| R1-02 | 「找不到指令」錯誤原文寫法不一 | 採用：§2 規定 Windows 訊息收三種寫法；併進 win-not-found；原文 T4 取得 |
| R1-03 | 規模太大 | 採用：§0 改成上限（70／45／120）並列實際數 |
| R1-04 | PATH 類六張重複 | 採用：win-path、win-where、git-not-found、py-pip-missing、py-not-found、ai-install 併成 win-not-found |
| R1-05 | 「改了卻沒變」三張重複 | 採用：vsc-autosave、rpy-reload、cs-cache 併成 gh-unchanged |
| R1-06 | Git 身分四張重複 | 採用：git-setup（觀）＋git-who（狀，收 email-blocked）；git-update、git-defaults 也併進 git-setup |
| R1-07 | 同步與上傳三張重複 | 採用：git-sync、git-ahead、github-publish 併成 git-publish |
| R1-08 | 退回與 AI 改壞三張重複 | 採用：git-undo、ai-undo、ai-safety-net 併成 git-undo，只講 Discard 與 Revert |
| R1-09 | Git 觀念卡太細 | 採用：留 git-what（併 git-repo）、git-commit；git-areas 刪；git-branch 降 P2，不寫 fast-forward |
| R1-10 | .gh 兩張重複 | 採用：git-gh-binary 併進 git-conflict-gh |
| R1-11 | .gitignore、大檔、專案結構重疊 | 採用：proj-outputs 併進 git-still-tracked；proj-empty-dir 成為 proj-layout 一句；git-large 併進 git-too-large |
| R1-12 | 無害警告各開一張 | 採用：git-crlf、git-quotepath、git-vim 併成 git-harmless，因 P1 上限排 P2 |
| R1-13 | 編碼三張重複 | 採用：併成 win-encoding（P2） |
| R1-14 | Python 環境卡太多 | 採用：py-three（含 requirements、install manager）、py-uv、py-conda（含 conda-base）；rpy-venv 成為 gh-r-pkg 一句 |
| R1-15 | GH 外部連結重複 | 採用：gh-link 當總覽；rpy-env、cs-nuget 刪；rpy-r→gh-r-pkg；cs-load→gh-path |
| R1-16 | 外掛載入三張合併 | 不需處理：使用者限制把外掛排除，三張全刪 |
| R1-17 | 程式課殘留 | 採用：rpy-py3-errors、cs-missing-method 刪；cs-cs0117 改成 ai-rhino-version 一句。例外：cs-red-lines 併進 gh-autocomplete（使用者把補完列入範圍），不併 vsc-extensions |
| R1-18 | AI 區太大 | 採用：10 張；權限兩張、規則兩張；ai-context、ai-deny 併進 ai-rules-ignored；ai-layers 刪；ai-forms 縮成表（P2） |
| R1-19 | ai-plans 變動快、有授權疑慮 | 採用：刪卡，官方價格頁連結併進 ai-usage |
| R1-20 | 課程殘留與 GitHub Desktop | 採用：github-desktop、github-template 刪；collaborator、pr 併成 github-share（P2） |
| R1-21 | rhinocode、.nojekyll | 部分採用：.nojekyll 成為 pages-what、T3 一句；rhinocode 不刪，因使用者明列 rhinocode CLI，保留為 P2 |
| R1-22 | 硬性要求實機截圖 | 採用：觀念卡可用一張自繪圖代替，做不出圖就刪卡；「解好了」預設不拍 |
| R1-23 | 字數規則無法檢查 | 採用並調整：說明 ≤3 句 ≤90 字；標題 ≤25 字，但英文名詞與錯誤原文不計（否則錯誤原文標題都超標）；一卡一現象，同時機同解法的訊息可併；由 lint_cards 檢查 |
| R1-24 | §5 太模糊 | 採用：1280×800、`#E5484D`、裁切保留上一層標題列、固定後綴清單；§3 加「截圖內容」欄 |
| R1-25 | VS Code 預設深色 | 採用：只拍亮色；首頁提示一句，切換位置寫在 vsc-settings |
| R1-26 | 首頁五格重疊 | 採用：搜尋框＋錯誤總表＋三格（每格 ≤6）；側欄 7 區；另依使用者加兩個入口 |
| R1-27 | 刪 glossary 後術語無處解釋 | 採用：術語首次出現附 ≤12 字白話；abbr 排進 T8；git-detached 標題不用術語 |
| R1-28 | frontmatter 與工具太重 | 採用：刪 `track`、`review_by`；check_images 併進 lint_cards，工具剩 4 支 |
| R1-29 | §6「不選」太長、§9 有孤兒代號 | 採用：「不選」縮成一行；§9 只列仍被引用的代號，其餘列為空號 |
| R1-30 | 未驗證卡排 P1 | 採用：git-vim 併進 P2 的 git-harmless；pages-images 降 P2；deny 範例在決定 6 前只用文字 |
| R2-01 | AGENTS.md 讀取行為已改 | 採用：ai-rules 改兩段，寫明 v2.1.277 與 feature flag；§6 CLAUDE.md 註明是保險做法；不讀的檔名寫進 ai-rules-ignored |
| R2-02 | 預設 auto 模式 | 採用：ai-permissions 寫 v2.1.283 預設 auto 與 Shift+Tab 順序；ai-auto-acted 原因改成預設 auto。ai-approve-fatigue 依 R1-18 併進 ai-auto-acted，不單獨留 P2 |
| R2-03 | R9 不支援 Win10 有官方來源 | 採用：新增 RH28 取代 RH27；決定 2 改成事實；gh-runtime 與首頁提示 |
| R2-04 | `# r:` 的官方寫法 | 採用：卡片用 `#r:`、`#venv:`；兩種空格寫法排進 T5 |
| R2-05 | 缺 R9 Script Package References | 採用：新增 gh-pep723（P1）。`#r "pip: --editable"` 不另開 P2，改成同卡一句（控制張數）；官方網址 M0 補 |
| R2-06 | 缺 Actions 部署錯誤 | 採用：新增 pages-actions-failed（P1），新增 G29；T3 加測 |
| R2-07 | 缺常見 Git 錯誤 | 採用：git-repo-not-found P1；git-divergent、git-index-lock 因 P1 上限排 P2；no upstream 併進 git-publish；remote origin already exists、publickey 併進 git-repo-not-found |
| R2-08 | 缺 C# 編譯錯誤 | 不採用：使用者把編譯錯誤除錯排除；只新增 gh-script-errors（錯誤在哪看、怎麼複製給 AI） |
| R2-09 | 缺安裝套件的錯誤 | 採用：新增 py-build-failed（P1，RH29）；ToS 錯誤併進 py-conda（W16）；pip PATH 警告併進 win-not-found |
| R2-10 | win-zh-username 來源太弱 | 採用：標未驗證、降 P2，待 T5；兩句錯誤原文與 `_RhinoCodeLogs` 併進 gh-init-failed；OneDrive 重新導向寫進 proj-path |
| R2-11 | 缺路徑問題 | 採用：新增 proj-path（P1），併入 win-cloud-folder；`core.longpaths` 標未驗證，排進 T1 |
| R2-12 | Windows 不再必須 Git Bash | 採用：舊錯誤與 `CLAUDE_CODE_GIT_BASH_PATH` 收進 win-not-found；ai-shell 寫明（單一來源 A28）；T7 只確認 |
| R2-13 | Zensical 版號已可確定 | 採用：§6 寫 0.1.4（S18） |
| R2-14 | pages-images 引錯來源 | 採用：來源改「未驗證」，待 T3 |
| R2-15 | rhinocode 只寫 Rhino 8 | 採用：gh-rhinocode 標 R8、R9 未驗證；T5 加測 `Rhino 9\System` 與並存 |
| R2-16 | install manager 細節 | 採用：併進 py-three（W15）；`py` 衝突訊息排進 T4 |
| R2-17 | VS Code 要整個重開 PATH 才更新 | 採用：寫成 win-not-found 的結論，標未驗證，T4 實測 |
| R2-18 | git-vim 可查來源 | 採用：T1 截下安裝程式編輯器頁；merge 訊息關鍵句 T1 取原文；預防寫進 git-setup |
| R2-19 | ShareX 小版本無出處 | 採用：改成 22.x，M0 記實際版本 |
| R2-20 | Git for Windows 2.56.1 缺一手來源 | 採用：新增 G30 release 頁；T1 記實際版本 |
| R2-21 | GitHub Classroom 已停止服務 | 採用：§1 已移除加一行（G31）。「Template 加協作者」的建議不採用，因 github-template 已刪 |
| R2-22 | 已核對無誤的事實 | 照舊保留；gh-runtime 引 RH1；`py313-rh9` 照舊在 T5 確認 |
| v1.2 | 使用者 2026-11-29 定案 §8 全部建議並取消搜尋框 | 採用：§0、§4、§6、M2、T8 改寫；新增決定 14；設定檔改 `zensical.toml`；第一版網站（66 張卡，未實測、截圖佔位）建於 `docs/` |

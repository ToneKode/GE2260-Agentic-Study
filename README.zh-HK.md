# GE2260 財務學溫習助手

[English](README.md) · [简体中文](README.zh-CN.md) · [環境指南](docs/setup.md)

現已覆蓋全部 9 章（32 個考核課題），支援單一數值計算題（Python 精確核對，TVM、債券及股息貼現模型自動診斷 Plot → Pin → Hop 定位與跳步誤差）、選擇題（MCQ）及 Section B 三分制是非題（≤ 3 句解釋）。每日三節，每節約 15 分鐘。你可以要求用廣東話解釋，保留英文考試用語。

**全部 9 章獨立原創溫習筆記：**
[第 1 章 財務與貨幣](notes/01-financial-management.md) · [第 2 章 單筆現金流](notes/02-tvm-lump-sums.md) · [第 3 章 年金與貸款](notes/03-time-value-of-money.md) · [第 4 章 利率與通脹](notes/04-interest-rates-and-loans.md) · [第 5 章 金融市場與孖展](notes/05-financial-markets-and-margin.md) · [第 6 章 債券估值](notes/06-bonds.md) · [第 7 章 股票估值與 EMH](notes/07-stock-valuation-and-emh.md) · [第 8 章 風險與投資組合](notes/08-risk-and-returns.md) · [第 9 章 國際金融與匯率](notes/09-international-finance-and-fx.md)

## 先試全課程本機示範

用支援 Python 的本機 AI 工具開啟本項目，輸入：

> 請睇 AGENTS.md，喺 Git 儲存庫以外開一個全新嘅全 9 章本機自適應示範計劃（`--adaptive --chapters all`）。溫習 14 日，每日三節，每節 15 分鐘。每次只出一題，等我答完先用廣東話解釋（保留英文術語），TVM/債券/DDM 錯題請用時間軸講解。進度只儲存喺本機。

你亦可以指定考試範圍（例如 `--chapters 2,3,6-7`），或者提供考試日期 `--exam-date YYYY-MM-DD`。最後一個溫習日及考前兩日自動轉為閉卷練習。現有舊計劃會保留原來的次序同版本。

## 重溫錯題

練習幾節後，可以問「我成日喺邊一步出錯？」助手會指出數值或概念上的規律（例如漏咗半年計息、終值折現多計一年、樣本方差誤除以 $T$ 等），再請你解釋思路，並跟進連續答對的次數。進度檔案只會記錄評分結果同簡短特徵代碼，唔會儲存你輸入的答案或文字解釋。

如果你用多部裝置溫習，請在下次評分前更新每部裝置上的公開教學項目。新版可讀取舊紀錄，舊版無法讀取新紀錄。

## 跨裝置儲存

1. 在 GitHub [建立個人儲存庫](https://github.com/new?name=my-study)，命名為 my-study，選擇 **Private**，預設分支使用 main。如果工具支援空儲存庫，可以略過 **Add a README**，首次同步會建立 main。
2. 按[環境指南](docs/setup.md)連接本項目和個人儲存庫。請 AI 先檢查 Python、Git 及 GitHub CLI 登入狀態。切勿在對話貼上密鑰。
3. 在兩個儲存庫以外準備本學期獲准使用的完整公式表，按[匯入指南](docs/import.md)執行 `draft --full` 並逐項核對全部公式編號（期初年金、補倉價、實質匯率會自動標明為 `UNLISTED` 須背誦）。只有核對後的編號會寫入溫習計劃。
4. 將下方的 OWNER 換成你的 GitHub 用戶名稱，再輸入：

> 請睇公開項目嘅 AGENTS.md，檢查我嘅私人儲存庫 OWNER/my-study，安排 14 日全 9 章自適應溫習（`--adaptive --chapters all`），每日三節，每節 15 分鐘。帶我核對完整公式表編號，確認後同步進度，再開始第一題。

確認私人儲存庫已同步才關閉對話。建議每個溫習日開新對話說「繼續 GE2260」以節省上下文。如果只儲存在本機，轉換雲端對話可能會失去進度。

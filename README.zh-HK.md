# GE2260 金融學複習助手

[English](README.md) · [简体中文](README.zh-CN.md) · [環境指南](docs/setup.md)

現已覆蓋全部 9 章（32 個考核知識點），支持單一數值計算題（Python 精確核對，TVM、債券與股利貼現模型自動診斷 Plot → Pin → Hop 定位與跳步誤差）、選擇題（MCQ）及 Section B 三分制是非題（≤ 3 句說明）。每天三輪，每輪約 15 分鐘。可用繁體中文講解，保留英文考試術語。

**全部 9 章獨立原創複習筆記：**
[第 1 章 金融與貨幣](notes/01-financial-management.md) · [第 2 章 單筆現金流](notes/02-tvm-lump-sums.md) · [第 3 章 年金與貸款](notes/03-time-value-of-money.md) · [第 4 章 利率與通脹](notes/04-interest-rates-and-loans.md) · [第 5 章 金融市場與保證金](notes/05-financial-markets-and-margin.md) · [第 6 章 債券估值](notes/06-bonds.md) · [第 7 章 股票估值與 EMH](notes/07-stock-valuation-and-emh.md) · [第 8 章 風險與投資組合](notes/08-risk-and-returns.md) · [第 9 章 國際金融與匯率](notes/09-international-finance-and-fx.md)

## 先試全課程本地演示

在支持 Python 的本地智能體中打開本項目，發送：

> 請閱讀 AGENTS.md，在 Git 倉庫外新建一個全 9 章本地自適應演示計劃（`--adaptive --chapters all`）。練習 14 天，每天三輪，每輪 15 分鐘。每次只給一道題，等我作答後再用繁體中文講解（保留英文術語），TVM/債券/DDM 錯題請用時間軸分析。進度只保存在本地。

也可以只練部分考試範圍（例如 `--chapters 2,3,6-7`），或附上考試日期 `--exam-date YYYY-MM-DD`。最後一個學習日及考前兩天自動切換為閉卷練習。已有舊計劃保持原來的進度與版本不變。

## 回顧錯題

練習幾輪後，可以問「我經常在哪一步出錯？」助手會指出數值或概念上的規律（如忘記半年計息、把終值貼現多折一年、樣本方差誤除以 $T$ 等），先請你解釋思路，並跟蹤連續答對次數。進度文件僅保存判分結果和簡短特徵代碼，不保存你輸入的答案或文字解釋。

如果在多台設備上學習，請在下次判分前更新每台設備上的公開教學項目。新版兼容舊記錄，舊版無法讀取新記錄。

## 跨設備保存

1. 在 GitHub [新建個人倉庫](https://github.com/new?name=my-study)，命名為 my-study，選擇 **Private**，默認分支使用 main。若工具支持空倉庫，可跳過 **Add a README**，首次同步會創建 main。
2. 按[環境指南](docs/setup.md)連接本項目和個人倉庫。請智能體先檢查 Python、Git 和 GitHub CLI 登錄狀態。不要在聊天中粘貼密鑰。
3. 在兩個倉庫之外準備本學期獲准使用的公式表。助手會[配對 33 個公式](docs/import.md)，列出名稱、表達式和表上的編號。你只需對照原表逐項核對，無需編程或手動輸入公式。
4. 將下方的 OWNER 換成你的 GitHub 用戶名，然後發送：

> 閱讀公開項目的 AGENTS.md。請檢查我的私人倉庫 OWNER/my-study，安排 14 天全 9 章自適應複習（`--adaptive --chapters all`），每天三輪，每輪 15 分鐘。請私下列出公式名稱、表達式和編號，等我逐項確認後再導入。只同步學習進度，驗證成功後開始第一題。

確認私人倉庫已經同步後再關閉對話。建議每個學習日開啟新對話並說「繼續 GE2260」以節省上下文。如果只保存在本地，切換雲端對話可能丟失進度。

[發佈說明與驗證記錄](docs/release.md)涵蓋 Codex 私人倉庫同步和新對話恢復測試。測試使用模擬公式表，僅第一題由真人作答。Antigravity 手機應用程式預覽和平台實際令牌用量仍未驗證。

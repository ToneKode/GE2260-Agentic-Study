# GE2260 金融学复习助手

[English](README.md) · [繁體中文](README.zh-HK.md) · [环境指南](docs/setup.md)

现已覆盖全部 9 章（32 个考核知识点），支持单一数值计算题（Python 精确核对，TVM、债券与股利贴现模型自动诊断 Plot → Pin → Hop 定位与跳步误差）、选择题（MCQ）及 Section B 三分制是非题（≤ 3 句说明）。每天三轮，每轮约 15 分钟。可用简体中文讲解，保留英文考试术语。

**全部 9 章独立原创复习笔记：**
[第 1 章 金融与货币](notes/01-financial-management.md) · [第 2 章 单笔现金流](notes/02-tvm-lump-sums.md) · [第 3 章 年金与贷款](notes/03-time-value-of-money.md) · [第 4 章 利率与通胀](notes/04-interest-rates-and-loans.md) · [第 5 章 金融市场与保证金](notes/05-financial-markets-and-margin.md) · [第 6 章 债券估值](notes/06-bonds.md) · [第 7 章 股票估值与 EMH](notes/07-stock-valuation-and-emh.md) · [第 8 章 风险与投资组合](notes/08-risk-and-returns.md) · [第 9 章 国际金融与汇率](notes/09-international-finance-and-fx.md)

## 先试全课程本地演示

在支持 Python 的本地智能体中打开本项目，发送：

> 请阅读 AGENTS.md，在 Git 仓库外新建一个全 9 章本地自适应演示计划（`--adaptive --chapters all`）。练习 14 天，每天三轮，每轮 15 分钟。每次只给一道题，等我作答后再用简体中文讲解（保留英文术语），TVM/债券/DDM 错题请用时间轴分析。进度只保存在本地。

也可以只练部分考试范围（例如 `--chapters 2,3,6-7`），或附上考试日期 `--exam-date YYYY-MM-DD`。最后一个学习日及考前两天自动切换为闭卷练习。已有旧计划保持原来的进度与版本不变。

## 回顾错题

练习几轮后，可以问“我经常在哪一步出错？”助手会指出数值或概念上的规律（如忘记半年计息、把终值贴现多折一年、样本方差误除以 $T$ 等），先请你解释思路，并跟踪连续答对次数。进度文件仅保存判分结果和简短特征代码，不保存你输入的答案或文字解释。

如果在多台设备上学习，请在下次判分前更新每台设备上的公开教学项目。新版兼容旧记录，旧版无法读取新记录。

## 跨设备保存

1. 在 GitHub [新建个人仓库](https://github.com/new?name=my-study)，命名为 my-study，选择 **Private**，默认分支使用 main。若工具支持空仓库，可跳过 **Add a README**，首次同步会创建 main。
2. 按[环境指南](docs/setup.md)连接本项目和个人仓库。请智能体先检查 Python、Git 和 GitHub CLI 登录状态。不要在聊天中粘贴密钥。
3. 在两个仓库之外准备本学期获准使用的公式表。助手会[匹配 33 个公式](docs/import.md)，列出名称、表达式和表上的编号。你只需对照原表逐项核对，无需编程或手动输入公式。
4. 将下方的 OWNER 换成你的 GitHub 用户名，然后发送：

> 阅读公开项目的 AGENTS.md。请检查我的私人仓库 OWNER/my-study，安排 14 天全 9 章自适应复习（`--adaptive --chapters all`），每天三轮，每轮 15 分钟。请私下列出公式名称、表达式和编号，等我逐项确认后再导入。只同步学习进度，验证成功后开始第一题。

确认私人仓库已经同步后再关闭对话。建议每个学习日开启新对话并说“继续 GE2260”以节省上下文。如果只保存在本地，切换云端对话可能丢失进度。

[发布说明与验证记录](docs/release.md)涵盖 Codex 私人仓库同步和新对话恢复测试。测试使用模拟公式表，仅第一题由真人作答。Antigravity 手机应用预览和平台实际令牌用量仍未验证。

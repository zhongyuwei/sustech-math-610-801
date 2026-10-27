# 最新交接单 · 考研数学工程

更新时间：2026-10-27（Asia/Shanghai）
状态：正在逐卷核对用户 OCR（B→C→D→F）
当前写入者：20261027-codex-paper-audit
接手客户端 / 模型 / 通道：Codex / GPT-6（精确变体未知）/ 当前 Codex 会话，CPA 未使用
接手时间：2026-10-27T22:48:28+08:00
本轮目标：依次核对高代2023、数分2022、高代2022、数分2020、高代2021、数分2019、高代2020、高代2019；每卷保存；全部完成后重算频率并评估诊断卷02。
预计修改：bank/题库.csv、bank/verify_log.md、bank/核对-*.md、tools/核对*.py、analysis/、考纲频率列、CURRENT.md、gen/诊断卷-02-*（如需）及 ai/ 维护文档。
授权边界：用户要求只读用户OCR、不看PDF、不逐卷询问；可自动继续。无新考生作答，不创建或编造掌握度。用户复核位与使用记录不改；跨模型独立复核未具备时如实保留未完成状态。
最近会话：20261027-harness-ocr-intake
客户端 / 模型 / 通道：DeepSeek Harness / gpt-6-luna / 当前 Harness 会话（CPA 别名未知）
完成内容：10 份用户 OCR 文本按原字节归档至 papers/ocr-user-supplied/，校验清单与十项逐文件索引完成；raw/clean 和业务复核状态未改。验证通过，见本轮工作日志。
Git：提交 ebe0f9d 已推送 origin/main。

## 当前工作与完成情况

用户确认将南科大回忆版原始 PDF 从知识库迁入本工程。10 份原件已归档至 [papers/originals/](<../papers/originals/>)，与已有 raw/clean 文本的对应见[资料索引](<../papers/README.md>)；迁移前后大小及 SHA-256 一致，清单保存在 papers/原件迁移校验-20261027.json。知识库只留导航，无重复原件。

本轮 OCR 归档修改：papers/ocr-user-supplied/、papers/README.md、papers/ocr-user-supplied-校验-20261027.json、README.md、GUIDE.md、CURRENT.md 与 ai/ 维护文档。用户提供文本为独立来源，未覆盖 raw/clean，未改变业务复核状态。上次 PDF 迁移说明仍见该索引与历史日志。

## 业务状态与边界

- CURRENT.md 业务状态保持原记录：诊断与排序阶段，等待诊断卷 01 作答；本轮只新增原件资产条目和归档记录，没有新考生数据。
- 未改 raw/clean/renders、题库、复核记录、分析或生成卷；未重跑 OCR、逐页核验或增量入库。
- 扫描件对应文本可能为空或占位；文件存在不等于有效识别。原始来源与官方性待确认。
- 复核仍须不同模型系列独立求解，不同客户端或通道不能代替独立复核。

## 验证与版本

接手前 main 干净；10 份原件校验通过；知识库导航及工程资料索引共 98 个本地链接有效。Git 远端 isPrivate=true 已确认。本轮按具名文件提交推送；提交号和实际推送结果以本轮最终回复、Git 记录为准，不将待执行动作冒充已完成。

## 下一步

按需读取 PDF 核对公式或补扫描件识别，不重复入库。业务推进仍先核对 CURRENT.md 和用户最新作答情况；不虚构掌握度或新诊断结果。

## 接手必读

AGENTS.md、ai/WORKFLOW.md、ai/DECISIONS.md、最近工作日志、PROMPT.md、完整 GUIDE.md、考纲.md、CURRENT.md。资料归档任务另读 papers/README.md；独立数学复核遵守不提前读取答案的例外流程。

本轮恢复位置：801-2021 已落盘；下一步 先整理已核对文档的人工复核清单，再核对数分2019。统计尚未统一重算。

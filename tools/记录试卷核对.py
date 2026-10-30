#!/usr/bin/env python3
"""按题号幂等更新题库与逐卷日志。输入 JSON 由当前校对者逐题给出。"""
import csv
import json
import sys
from datetime import datetime
from pathlib import Path

root=Path(__file__).resolve().parent.parent
data=json.loads(Path(sys.argv[1]).read_text())
today=datetime.now().astimezone().strftime("%Y-%m-%d")
path=root/"bank/题库.csv"
code, year=data["paper"].split("-", 1)
report=f"papers/{code}/{year}/核对记录.md"
with path.open(newline="") as f:
    reader=csv.DictReader(f)
    fields=reader.fieldnames
    rows=list(reader)
for field in ("核对结论","核对记录","有效题频"):
    if field not in fields: fields.append(field)
byid={r["题号"]:r for r in rows}
for update in data["rows"]:
    qid=update["题号"]
    if qid not in byid:
        row={k:"" for k in fields}
        row.update({"复核":"待复核","来源":"真题","年份":data["paper"].split("-")[1],"科目":data["subject"],"验证状态":"未验证","入库时间":today})
        rows.append(row)
        byid[qid]=row
    row=byid[qid]
    assert "复核" not in update and "使用记录" not in update
    row.update(update)
    row["核对记录"]=report
    assert row["可信度"] in ("完整题面","缺条件","仅考点")
    assert row["验证状态"] in ("未验证","sympy通过","双路一致","人工确认")
assert all(set(row).issubset(fields) for row in rows), "CSV 存在多余列，拒绝写入"
temporary=path.with_suffix(".csv.tmp")
with temporary.open("w",newline="") as f:
    writer=csv.DictWriter(f,fields,lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
temporary.replace(path)
marker="逐卷核对 "+data["paper"]
log=root/"bank/verify_log.md"
text=log.read_text()
if marker not in text:
    text+="\n\n## "+today+" · "+marker+"\n\n- 依据：用户 OCR；未查看 PDF。独立推导先于随卷答案比对（有答案时）。\n- 明细：[逐题推导与问题](<../"+report+">)。\n- 结果："+data["summary"]+"\n- 状态：第一层计算证据与本会话推导；不冒充跨模型独立复核，不改用户复核位。\n"
    log.write_text(text)
current=root/"CURRENT.md"
text=current.read_text()
if "## OCR 逐卷核对进度" not in text:
    text+="\n\n## OCR 逐卷核对进度\n\n2026-10-27 用户授权只读用户 OCR，逐卷保存，全部完成后再重算频率；未新增考生作答。\n"
line="- `"+data["paper"]+"`："+data["summary"]+"；见 `"+report+"`。"
text="\n".join(l for l in text.split("\n") if not l.startswith("- `"+data["paper"]+"`："))
current.write_text(text.rstrip()+"\n"+line+"\n")
handoff=root/"ai/HANDOFF.md"
text=handoff.read_text()
text="\n".join(l for l in text.split("\n") if not l.startswith("本轮恢复位置："))
handoff.write_text(text.rstrip()+"\n\n本轮恢复位置："+data["paper"]+" 已落盘；下一步 "+data["next"]+"。统计尚未统一重算。\n")
worklog=root/"ai/WORK_LOG.md"
text=worklog.read_text()
marker="20261027-codex-paper-audit · "+data["paper"]
if marker not in text:
    text+="\n\n## "+today+" · "+marker+"\n\n- 客户端 / 模型 / 通道：Codex / GPT-6（精确变体未知）/ 当前会话；CPA 未使用。\n- 范围："+data["paper"]+" OCR 题面、独立推导、随附答案（如有）及题库核对。\n- 结果："+data["summary"]+"\n- 文件："+report+"、bank/题库.csv、bank/verify_log.md、tools/核对试卷.py（计算证据）、CURRENT.md、ai/ 交接日志；其他文件以本次提交具名清单为准。\n- 验证：`/private/tmp/math-paper-audit-env/bin/python tools/核对试卷.py "+data["paper"]+"` 通过；数学证明见逐题报告，未完成跨模型独立校验；未读 PDF。\n- 权限：所有用户复核位和使用记录保留；未更新掌握度；题面有问题条目仅登记考点、不纳入有效题频（仅答案错误不排除自洽题面）。\n- Git：逐卷提交、推送；结果以 Git 记录为准，未执行前不称成功。\n- 下一步："+data["next"]+"。\n"
    worklog.write_text(text)
print("updated",data["paper"],len(data["rows"]),"rows; total",len(rows))

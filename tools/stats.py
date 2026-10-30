#!/usr/bin/env python3
"""从题库重算条目频率；不累加旧表，不把重复答案文件计为试卷。"""
import csv
import re
from collections import Counter, defaultdict
from pathlib import Path
from datetime import date
import argparse

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument("--date",type=date.fromisoformat,default=date.today(),help="报告日期，默认本地今日，可用ISO日期固定重现")
args=parser.parse_args()

root=Path(__file__).resolve().parent.parent
outline=root/"考纲.md"
source=outline.read_text()
topics=[]
for line in source.splitlines():
    if re.match(r"^\| (?:MA|LA)-\d{2}-[a-z] \|",line):
        parts=[p.strip() for p in line.split("|")]
        topics.append((parts[1],parts[2],parts[3]))
assert len(topics)==56
ids={t[0] for t in topics}
with (root/"bank/题库.csv").open(newline="") as f:
    rows=[r for r in csv.DictReader(f) if r["来源"]=="真题"]
assert len({r["题号"] for r in rows})==len(rows)
for row in rows:
    assert None not in row
    assert row["有效题频"] in ("是","否"),row["题号"]
    assert set(filter(None,row["考点"].split(";")))<=ids,row["题号"]
    if row["有效题频"]=="是": assert row["可信度"]=="完整题面"

def tags(row): return set(filter(None,row["考点"].split(";")))
def blocks(row): return {tag[:5] for tag in tags(row)}
valid=[r for r in rows if r["有效题频"]=="是"]
excluded=[r for r in rows if r["有效题频"]=="否"]
years={sub:sorted({r["年份"] for r in rows if r["科目"]==sub}) for sub in ("数分","高代")}
lines=["# 考点频率表","",f"更新：{args.date.isoformat()}。唯一数据源：`bank/题库.csv`；重算命令：`python3 tools/stats.py`（可加 `--date YYYY-MM-DD` 固定报告日期）。","",
"## 统计口径","",
"- 统计单位为题库条目：原有同一大题的子问拆分保持不变（如2022数分第2题拆两条）；不是原卷大题数。多标签条目在每个相关子考点计一次，在同一大块只计一次。",
"- 有效题频须同时满足 `有效题频=是`、`可信度=完整题面`。缺题、关键条件不明或题面版本未定者不进入有效题频，但有依据的标签仍单列登记。",
"- 仅参考答案错误不排除自洽题面；例如2023高代第1题仍有效。2021高代第6题按明确的试题OCR矩阵计算，答案版和旧库版另记，人工仍须确认原件。",
"- 标签依据各题任务及核对记录的关键工具；这是关联条目频次。占比以本科有效条目数为分母，一题可属多个大块，合计可超过100%，不等于分值占比或未来考试概率。",
"- 不使用未重新核实的分值作权重。用户复核位与使用记录未改；本会话推导、计算闸通过均不等于用户已复核或跨模型双路一致。",
"- 样本仅数分3年、高代5年，且回忆版有缺漏。零次只是当前样本未观察到，不能排除考点；不作押题判断。","",
"- 二轮审校补记：2020数分第10题的积分体系/局部可积约定待确认，暂仅登记MA-06-b；有效频次为0不表示没有这道回忆题。2022数分第10题未要求展开函数，已撤MA-04-f，保留幂级数概念关联并补标数列极限。","",
"## 样本清单","","| 科目 | 年份 | 登记条目 | 有效条目 | 排除条目 | 核对记录 |","|---|---|---:|---:|---:|---|"]
for sub,code in (("数分","610"),("高代","801")):
    for year in years[sub]:
        rs=[r for r in rows if r["科目"]==sub and r["年份"]==year]
        n=sum(r["有效题频"]=="是" for r in rs)
        lines.append(f"| {sub} | {year} | {len(rs)} | {n} | {len(rs)-n} | [逐题记录](<../papers/{code}/{year}/核对记录.md>) |")
lines+=[f"| 合计 | 8份试卷，2份答案不另计 | {len(rows)} | {len(valid)} | {len(excluded)} | |",""]

block_names={}
for tid,name,_ in topics: block_names[tid[:5]]=name
for sub,prefix in (("数分","MA"),("高代","LA")):
    vs=[r for r in valid if r["科目"]==sub]
    lines += [f"## {sub} · 大块频率","",f"本科有效条目数：{len(vs)}。观察年份：{'、'.join(years[sub])}。","",
    "| ID | 大块 | 有效关联条目 | 占本科有效条目 | 覆盖年份数 | 仅登记的排除条目 |","|---|---|---:|---:|---:|---:|"]
    for block,name in block_names.items():
        if not block.startswith(prefix):continue
        found=[r for r in vs if block in blocks(r)]
        ex=sum(block in blocks(r) for r in excluded)
        lines.append(f"| {block} | {name} | {len(found)} | {len(found)/len(vs):.1%} | {len({r['年份'] for r in found})}/{len(years[sub])} | {ex} |")
    lines += ["", "| 大块 | "+" | ".join(years[sub])+" |", "|---|"+"---:|"*len(years[sub])]
    for block in block_names:
        if block.startswith(prefix):
            values=[sum(block in blocks(r) and r["年份"]==year for r in vs) for year in years[sub]]
            lines.append("| "+block+" | "+" | ".join(map(str,values))+" |")
    lines += [""]

lines += ["## 全部56个子考点","","每个非零频次列出题号证据；题干出处、核对结论与报告路径以题库为准。","",
"| ID | 考纲子条目 | 有效条目数 | 覆盖年份数 | 排除条目中的登记数 | 有效题号 |","|---|---|---:|---:|---:|---|"]
for tid,name,description in topics:
    found=[r for r in valid if tid in tags(r)]
    ex=sum(tid in tags(r) for r in excluded)
    lines.append(f"| {tid} | {description} | {len(found)} | {len({r['年份'] for r in found})} | {ex} | "+"；".join(r["题号"] for r in found)+" |")
lines += ["","## 排除条目及原因","","| 题号 | 原因 | 记录 |","|---|---|---|"]
for r in excluded:
    lines.append(f"| {r['题号']} | {r['核对结论']} | [核对](<../{r['核对记录']}>) |")
lines += ["","## 诊断使用","",
"先用考纲检查诊断覆盖，再用有效频次安排侧重。没有考生作答数据时，不生成个人掌握度或刷题优先级。诊断卷01与02的覆盖、题源和保留空白见 [诊断补充评估](<诊断卷-02-覆盖与验证.md>)。",""]
(root/"analysis/考点频率.md").write_text("\n".join(lines))

# 只更新考纲表的派生频率格，不修改官方子条目或教材章节。
new=[]
for line in source.splitlines():
    if re.match(r"^\| (?:MA|LA)-\d{2}-[a-z] \|",line):
        parts=line.split("|")
        tid=parts[1].strip()
        found=[r for r in valid if tid in tags(r)]
        sub="数分" if tid.startswith("MA") else "高代"
        parts[5]=f" {len(found)}条；{len({r['年份'] for r in found})}/{len(years[sub])}年 "
        line="|".join(parts)
    new.append(line)
outline.write_text("\n".join(new)+"\n")

# 同步 CURRENT 的大块频率；不回填诊断结果、能力值或优先级。
current=root/"CURRENT.md"
text=current.read_text()
for block in block_names:
    count=sum(block in blocks(r) for r in valid)
    text=re.sub(r"(?m)^\| "+block+r" \| \d+ \|",f"| {block} | {count} |",text)
current.write_text(text)
print(f"rows={len(rows)} valid={len(valid)} excluded={len(excluded)} topics={len(topics)}")
print("subjects",Counter(r["科目"] for r in valid))

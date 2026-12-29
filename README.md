# 程序员的健康指南

写给久坐、盯屏、作息容易打乱的软件工程师：由两部分双向配合组成——

1. **交互工作台（在线直达）**：<https://zyaochen.github.io/programmer-health-guide/>
   纯本地浏览器计算、不上传任何数据，涵盖体检单初筛（eGFR / non-HDL-C / FIB-4）、咖啡因半衰期曲线与社会时差、热量预算与 13 类 122 项外食红绿灯实时筛选、工位桌椅尺寸与耳机声压剂量、运动心率区间，以及 HRV 基线与 PHQ-9/GAD-7 本地自筛。每条结果下方都直连对应的公开笔记章节。
2. **公开笔记 / 电子书**：<https://zyaochen.github.io/programmer-health-guide/notes/>（源文件在 [book/README.md](book/README.md)）
   我整理并持续维护的 18 篇循证健康笔记，保留完整医学文献引用、公式推导、多画像示意案例与日常自查项，建议按需检索，不必从头通读。每篇顶部可直接跳回对应的网页计算工具。

## 六大模块一览

| 阶段 | 篇目 | 解决什么问题 |
|---|---|---|
| 代谢与饮食 | HLT-01 ～ HLT-04 | BMR/TDEE 与日常活动杠杆、GI/GL 与蛋白质保肌、13 类外食聚餐点菜、脂肪肝逆转与高尿酸痛风纠偏 |
| 作息与睡眠 | HLT-05 ～ HLT-07 | 双过程节律与晨光调节、咖啡因半衰期与失眠一线 CBT-I、凌晨值班补救与社会时差 |
| 锻炼与体能 | HLT-08 ～ HLT-10 | Zone 2 与 VO2max 心肺长寿、每周 2×35 分钟抗阻方案、定时起身与肩颈腰腕养护 |
| 工作与工学 | HLT-11 ～ HLT-13 | 160–190 cm 身高桌椅与屏幕几何、20-20-20 护眼与耳机声压剂量、工时拐点与 66 天习惯曲线 |
| 心理与体检 | HLT-14 ～ HLT-16 | HPA 轴与个人 HRV 基线、生理叹息、PHQ-9/GAD-7 自筛与就医路径、年度体检解读与分龄加项 |
| 索引与工具 | HLT-17 ～ HLT-18 | 日周季年四级自查总表、13 类 122 项外食红绿灯、12 组生理公式速查与 `tools/arith.py` 命令行计算器 |

## 命令行健康计算器

仓库自带纯 Python 标准库脚本 `tools/arith.py`，不装第三方包即可复算全书 12 组核心生理指标（支持 `--json` 输出）：

```bash
python3 tools/arith.py --help
python3 tools/arith.py bmr --sex male --age 30 --height 175 --weight 78 --body-fat 26 --pal 1.45
python3 tools/arith.py caffeine --dose 09:30:150 --dose 15:00:150 --bedtime 23:00 --half-life 5
python3 tools/arith.py hr --age 30 --hr-rest 62 --weight 75 --target-kcal 300 --table
python3 tools/arith.py ergo --height 175 --neck-angle 30
python3 tools/arith.py noise --segment 88:2
python3 tools/arith.py checkup --sex male --age 35 --scr-umol 88 --tc 5.4 --ldl 3.1 --hdl 1.1 --tg 2.4
```

## 目录结构

| 路径 | 说明 |
|---|---|
| `workbench/` | 根路径 `/` 交互工作台（纯原生 HTML/CSS/JS，`calc.js` 与 `tools/arith.py` 公式一致） |
| `book/README.md` | 公开笔记总览与按问题查阅路径（发布于 `/notes/`） |
| `book/NN-slug.md` | 第 01–18 篇公开笔记正文 |
| `book/assets/NN-slug/fig-KK.svg` | 145 张纯原生 SVG 配图 |
| `figures/NN-slug/KK.json` | 配图 JSON 规格 |
| `tools/arith.py`、`tools/test_arith.py` | 12 组健康公式 CLI 计算器与单测 |
| `tools/build_site.py`、`tools/check_book.py` | 统一站点构建脚本（工作台 + `/notes/` + 旧路径跳转）与书稿校验脚本 |
| `mkdocs.yml`、`docs-site/` | `/notes/` 公开笔记站点配置、构建钩子与样式 |

## 本地预览与校验

```bash
# 运行全部单元测试（门禁 + 计算器 + 站点构建与 JS/Python 公式一致测试 + 钩子）
python3 -m unittest discover -s tools
python3 -m unittest discover -s docs-site

# 运行全书 19 份 Markdown 门禁与外食数据一致性校验
python3 tools/check_book.py --all
python3 tools/build_site.py --check

# 构建统一站点（工作台在 site/，公开笔记在 site/notes/）并本地预览
pip install -r docs-site/requirements.txt
python3 tools/build_site.py
python3 -m http.server -d site 8000
```

## 边界与免责声明

- 本书内容仅作循证健康科普与个人习惯工程参考，**不构成医学诊断、处方或临床治疗建议**；存在基础疾病、孕期/哺乳期、持续躯体异常或心理危机时，请及时前往正规医疗机构就诊（中国大陆统一心理援助热线：**12356**，紧急情况请拨打 **120**）。
- 所有数值模型与个体算例均标注了适用前提与参考指南，个体生理参数存在显著差异，需结合真实体检结果与医嘱微调。
- 手绘配图渲染引擎不包含在本仓库内，全部 145 张成品 SVG 已随正文提交，离线与网页均可直接浏览。

## 许可

[MIT](LICENSE)。正文引用的医学指南、同行评审论文与公开营养数据库，版权归原作者及原出版机构所有。

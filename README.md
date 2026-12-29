# 程序员的健康指南

把身体当作一台需要长期守住 SLO 的 7×24 生产系统来运维。这是一本写给软件工程师的循证、可验算、手绘风健康手册，覆盖饮食代谢、睡眠作息、科学锻炼、工位人体工学、心理压力与年度体检六大模块。

- 全书共 **18 篇**（16 篇核心章节 + 2 篇速查与计算器索引卷），**145 张**纯原生 Excalidraw 手绘涂鸦风 SVG（每章 8 张 + 总览 1 张），**80 个**多画像实战 Case（涵盖大基数护膝、偏瘦健康增重、女性经期与围绝经期、45+ 岁慢病早筛、996/On-Call/出差酒局与高频踩坑反例），**462 条**同行评审论文与权威临床指南引用，**284 条**可勾选 Runbook 检查项。
- 在线阅读：<https://zyaochen.github.io/programmer-health-guide/>
- 正文入口：[`book/README.md`](book/README.md)（HLT-00 全书地图与按痛点速读路径）

## 六大模块一览

| 阶段 | 篇目 | 解决什么问题 |
|---|---|---|
| 代谢与饮食 | HLT-01 ～ HLT-04 | BMR/TDEE 与 NEAT 杠杆、GI/GL 与蛋白质保肌、13 类外食聚餐避坑、脂肪肝逆转与高尿酸痛风循证纠偏 |
| 作息与睡眠 | HLT-05 ～ HLT-07 | 双过程节律与晨光锚点、咖啡因半衰期与 CBT-I 失眠一线协议、凌晨 On-Call 止损与社会时差 |
| 锻炼与体能 | HLT-08 ～ HLT-10 | Zone 2 与 VO2max 心肺长寿、每周 2×35 分钟抗阻最小有效剂量、久坐微中断与肩颈腰椎自救 |
| 工作与工学 | HLT-11 ～ HLT-13 | 160–190 cm 身高桌椅与屏幕几何、20-20-20 护眼与 NIOSH 3 dB 耳机声压剂量、工时拐点与 66 天习惯工程 |
| 心理与体检 | HLT-14 ～ HLT-16 | HPA 轴与个人 HRV 基线、生理叹息、PHQ-9/GAD-7 自筛与专业就医分诊、体检面板解码与分龄加项 |
| 索引与工具 | HLT-17 ～ HLT-18 | 日/周/季/年四级自查总表、13 类 122 项外食红绿灯、12 组生理公式速查与 `tools/arith.py` 命令行计算器 |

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
| `book/README.md` | HLT-00 全书总览与阅读路径 |
| `book/NN-slug.md` | 第 01–18 篇正文 |
| `book/assets/NN-slug/fig-KK.svg` | 145 张已构建的纯原生手绘 SVG 配图（深浅色主题双通） |
| `figures/NN-slug/KK.json` | 配图 JSON spec，版式与抖动由 `sketch-figure` 引擎确定性生成 |
| `tools/arith.py`、`tools/test_arith.py` | 12 组健康公式 CLI 计算器与全书算例零漂移单元测试 |
| `tools/check_book.py`、`tools/build_figures.py` | 书稿门禁校验脚本与手绘 SVG 批量构建脚本 |
| `mkdocs.yml`、`docs-site/` | MkDocs Material 在线阅读站配置、构建钩子与锁定依赖 |

## 本地预览与校验

```bash
# 运行全部单元测试（门禁 + 计算器 + 站点钩子）
python3 -m unittest discover -s tools
python3 -m unittest discover -s docs-site

# 运行全书 19 份 Markdown 门禁校验
python3 tools/check_book.py --all

# 本地预览在线阅读站
pip install -r docs-site/requirements.txt && mkdocs serve
```

## 边界与免责声明

- 本书内容仅作循证健康科普与个人习惯工程参考，**不构成医学诊断、处方或临床治疗建议**；存在基础疾病、孕期/哺乳期、持续躯体异常或心理危机时，请及时前往正规医疗机构就诊（中国大陆统一心理援助热线：**12356**，紧急情况请拨打 **120**）。
- 所有数值模型与个体算例均标注了适用前提与参考指南，个体生理参数存在显著差异，需结合真实体检结果与医嘱微调。
- 手绘配图渲染引擎不包含在本仓库内，全部 145 张成品 SVG 已随正文提交，离线与网页均可直接浏览。

## 许可

[MIT](LICENSE)。正文引用的医学指南、同行评审论文与公开营养数据库，版权归原作者及原出版机构所有。

# HLT-00｜索引｜程序员的健康指南：地图、篇目与阅读路径

> **一句话**：把身体当作一台需要长期保持 SLO 的 7×24 生产系统来维护——用循证医学证据、可复算公式、80 个多画像实战 Case 与 145 张手绘机制图，把饮食、作息、锻炼、工位人体工学、心理韧性与年度体检整合成一套照抄就能用的个人健康手册。
>
> 边界声明：全书内容属循证健康科普与个人生活方式工程参考，所有数值模型与自查清单面向一般健康成年人的预防与自我管理，不替代执业医师、临床营养师、物理治疗师或精神科医生的个体诊断与治疗方案。

![六大健康维度首尾耦合，靠量化监控与低摩擦默认项闭环](assets/00-overview/fig-01.svg)

## 全书规模与硬规格

- **篇目结构**：18 篇（5 个阅读阶段共 16 篇核心章节 + 2 篇速查与工具索引卷），全部遵循「导读结论 → 机制与量化 → 照抄就能用实操库 → 多画像实战 Case → 可执行 Runbook → 核实参考文献」统一体例。
- **手绘配图**：全书共 145 张纯原生 Excalidraw 手绘涂鸦风 SVG（每章 8 张 + 本总览 1 张），深浅色主题双通，零外部脚本与图片依赖。
- **多画像实战与实操深度**：16 篇核心章节每章覆盖 5 个差异化实战 Case（共 80 个，涵盖大基数超重、偏瘦健康增重、女性经期与围绝经期、45+ 岁慢病拐点、996/On-Call/出差酒局与高频踩坑反例），并配套 7 天三档食谱、便利店与深夜夜宵红绿灯、五大动作错姿纠偏与膝腰退阶手册、痛风/落枕闪腰/突聋 48–72 小时急症分诊剧本、三甲精神科首诊流程及 3+ 份完整多异常体检单逐行解码。
- **实证底座**：全书累计 462 条同行评审论文与国际/国内权威临床指南引用（覆盖 WHO、AHA/ACC、ACSM、AASM、USPSTF、ACR、EASL/AASLD、Cochrane、KDIGO、AAO-HNS、ACP 及《中国居民膳食指南（2022）》《中国血脂管理指南（2023）》等），284 条可勾选 Runbook 检查项。
- **可验算工具**：仓库内置纯 Python 标准库命令行计算器 `tools/arith.py`（12 组子命令，配 `tools/test_arith.py` 单元测试），书中每一个算例都可以一条命令重现。

## 按问题选择阅读路径

| 你眼下最紧迫的痛点 | 推荐阅读顺序 | 立即可用的工具 / 速查 |
|---|---|---|
| 体检报脂肪肝、高尿酸、腰围逐年变粗，外卖和聚餐总超标 | `HLT-01` → `HLT-02` → `HLT-03` → `HLT-04` → `HLT-17` | `python3 tools/arith.py bmr` / `budget` / `metabolic` |
| 入睡慢、下午靠咖啡续命、凌晨 On-Call 后连崩两夜 | `HLT-05` → `HLT-06` → `HLT-07` | `python3 tools/arith.py caffeine` / `sleep` |
| 没整块时间去健身房、肩颈腰椎僵硬酸痛 | `HLT-08` → `HLT-09` → `HLT-10` → `HLT-11` | `python3 tools/arith.py hr` / `ergo` |
| 眼干怕光、常戴降噪耳机、加班停不下来、习惯总在第三周断档 | `HLT-11` → `HLT-12` → `HLT-13` | `python3 tools/arith.py noise` |
| 长期紧绷、提不起劲、分不清普通倦怠还是焦虑抑郁 | `HLT-14` → `HLT-15` | `python3 tools/arith.py hrv` / `screen` |
| 刚拿到年度体检报告，面对满屏箭头、结节和转氨酶不知所措 | `HLT-16` → `HLT-04` → `HLT-17` → `HLT-18` | `python3 tools/arith.py checkup` |

## 全书 18 篇目录

### 阶段一 · 代谢与饮食

| 编号 | 篇目 | 核心机制与解决的问题 |
|---|---|---|
| HLT-01 | [代谢底座：BMR、TDEE、能量预算与三大供能通路](./01-metabolism-and-energy-budget.md) | 四分量能耗、NEAT 高弹性杠杆、10 kg 脂肪 84% 经肺呼出、纠偏 20–60 岁代谢下滑与 3 L 水中毒误区 |
| HLT-02 | [宏量营养与控糖：GI/GL、蛋白质底线与碳水真相](./02-macronutrients-and-glycemic-control.md) | GI vs GL 剂量模型、进食顺序降餐后血糖、1.2–1.6 g/kg 蛋白保肌、DIETFITS 纠偏极端断碳水 |
| HLT-03 | [外食、食堂与聚餐实战：烹调增量、饮品陷阱与 13 类场景点菜](./03-dining-out-and-workday-eating.md) | 四级烹调热量倍率、奶茶与酒精隐形热量、周预算均值回归与次日糖原储水拆解、13 类外食避坑逻辑 |
| HLT-04 | [程序员代谢四高自救：脂肪肝逆转、高尿酸痛风与血脂血压干预](./04-metabolic-risks-fatty-liver-and-uric-acid.md) | MASLD 减重 5%–10% 逆转、纠偏植物嘌呤误区并锁定果糖与酒精、DASH 饮食与外卖隐形高钠核算 |

### 阶段二 · 作息与睡眠

| 编号 | 篇目 | 核心机制与解决的问题 |
|---|---|---|
| HLT-05 | [睡眠架构与昼夜节律：双过程模型、深睡恢复与光线锚点](./05-sleep-architecture-and-circadian-rhythm.md) | Borbély 双过程模型、少睡 2 小时损失超半数 REM、Van Dongen 慢性睡眠债盲区、晨光 10,000 lx 锚点 |
| HLT-06 | [咖啡因、酒精与入睡排障：药代动力学曲线与 CBT-I 协议](./06-caffeine-alcohol-and-sleep-hygiene.md) | 咖啡因一级消除衰减曲线、酒精假助眠与 REM 抑制、睡前 5 分钟写明日待办、一线非药物 CBT-I 协议 |
| HLT-07 | [熬夜、On-Call 与跨时区恢复：止损协议、战略小睡与社会时差](./07-oncall-shift-and-circadian-recovery.md) | 单夜剥夺胰岛素抵抗、10–20 min 能量小睡与咖啡小睡、凌晨告警 48h 止损协议、社会时差与跨时区光 PRC |

### 阶段三 · 锻炼与体能

| 编号 | 篇目 | 核心机制与解决的问题 |
|---|---|---|
| HLT-08 | [有氧引擎与心肺长寿：Zone 2 基座、VO2max 与碎片运动](./08-aerobic-fitness-and-zone2-vo2max.md) | VO2max 全因死亡率权重、Tanaka 与 Karvonen 心率区间、80/20 极化配比、300 kcal METs 换算与 VILPA 运动零食 |
| HLT-09 | [抗阻训练与最小有效剂量：防肌少症、复合动作与每周 2×30 分钟方案](./09-strength-training-and-minimal-effective-dose.md) | 30 岁后肌量衰减、每周 2×35 min 五大动作模式双轨方案、RIR/RPE 与双渐进、一水肌酸与分餐蛋白 |
| HLT-10 | [久坐毒性与关节保养：代谢微中断与肩颈腰椎自救协议](./10-sedentary-hazard-and-mobility-maintenance.md) | Ekelund 久坐抵消线、每 30 min 微中断降血糖峰值、颈椎 0°–60° 负荷、McGill Big 3 与腕管红旗分诊 |

### 阶段四 · 工作与工学

| 编号 | 篇目 | 核心机制与解决的问题 |
|---|---|---|
| HLT-11 | [工位人体工学工程：显示器视距、脊柱支撑、坐站交替与键鼠力学](./11-ergonomics-and-workstation-engineering.md) | Wilke 椎间盘实测内压、座椅四步调校、160–190 cm 身高桌椅公式、坐站比节奏与中立腕键鼠工程 |
| HLT-12 | [视觉保护、听力安全与认知精力：干眼、声压剂量与超日节律](./12-vision-hearing-and-cognitive-energy.md) | 盯屏眨眼率与 20-20-20、Cochrane 纠偏防蓝光镜、NIOSH 3 dB 耳机声压剂量、注意力残余与 90 min 深度块 |
| HLT-13 | [可持续研发节奏：工时边际递减、过劳风险与习惯默认项设计](./13-sustainable-pace-and-boundary-engineering.md) | Pencavel 49 h 产出拐点、WHO/ILO ≥55 h 卒中风险 +35%、66 天习惯中位数与 Never Miss Twice、研发异步边界 |

### 阶段五 · 心理与体检

| 编号 | 篇目 | 核心机制与解决的问题 |
|---|---|---|
| HLT-14 | [压力生理与职业倦怠：HPA 轴、HRV 指标与循证减压微协议](./14-stress-physiology-and-burnout-prevention.md) | SAM vs HPA 双轨与异稳态负荷、夜间 HRV 个体基线预警、ICD-11 倦怠三维度、30 秒生理叹息与 20 分钟自然处方 |
| HLT-15 | [心理健康自筛与专业求助：焦虑抑郁边界、PHQ-9/GAD-7 与就医路径](./15-mental-health-screening-and-help-seeking.md) | 情绪低落与临床障碍三标尺、PHQ-9/GAD-7 与第 9 题危机硬红旗、精神科 vs 咨询师分诊、躯体模仿排雷与 12356 热线 |
| HLT-16 | [程序员年度体检解码：生化面板、假警报排雷与分龄加项策略](./16-annual-checkup-decoding-and-biomarkers.md) | 3–5 年纵向趋势、HbA1c/non-HDL-C/Lp(a)/CKD-EPI 2021 eGFR、肺结节与甲状腺 TI-RADS 排雷、25–45+ 分龄加项与检前 72h 协议 |

### 索引与工具卷

| 编号 | 篇目 | 核心内容 |
|---|---|---|
| HLT-17 | [全书自查清单、13 类外食红绿灯总表与体检分诊手册](./17-health-checklists-and-dining-reference.md) | 日/周/季/年四级自查总表、13 类 122 项校核外食红绿灯速查、16 类体检三维分诊表、12 个伪科普纠偏总表 |
| HLT-18 | [健康算术速查与 tools/arith.py 命令行计算器](./18-health-arithmetic-and-calculator.md) | 全书 12 组生理公式卡片、参数边界、`tools/arith.py` 12 个子命令真实运行示例与男女工程师端到端仪表盘 |

## 延伸姊妹书

- [SRE-RunBook](https://zyaochen.github.io/sre-runbook/)：分布式生产系统的值班、容量与稳定性工程手册；本书把其中的 SLO、观测与降载思维迁移到个人生理维护。
- [程序员的数学思维](https://zyaochen.github.io/programmer-math-thinking/)：写给工程师的直觉化、可验算、手绘风数学原理全书。

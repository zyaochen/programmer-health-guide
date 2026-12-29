# HLT-00｜索引｜程序员的健康指南：公开笔记与阅读地图

> **说明**：这是我自己整理并公开维护的循证健康笔记（电子书），用来沉淀饮食代谢、睡眠作息、锻炼、工位人体工学、心理压力与年度体检背后的医学论文、公式推导和日常自查项。
>
> 如果你想先算自己的体检指标、咖啡因残留、热量预算、外食红绿灯或工位尺寸，建议先用前台的**交互工作台**（页顶可直接返回），算完再顺着链接来翻对应篇章，不必从头通读。
>
> 边界声明：全部内容仅作循证健康科普与个人生活方式参考，不替代执业医师、临床营养师、物理治疗师或精神科医生的个体诊疗。

![六大健康维度互相牵动，靠量化指标与日常习惯稳住节奏](assets/00-overview/fig-01.svg)

## 怎么用这份笔记

- **按问题直达**：不需要按顺序从第 1 篇读到第 18 篇。看下表挑自己眼下最想搞清的问题，或者先在交互工作台填完自己的数据，点结果下方的链接跳进对应章节。
- **两套计算入口**：常用公式已做成免安装的网页端交互工作台；习惯终端的话，仓库里的纯标准库脚本 `tools/arith.py`（12 组子命令，支持 `--json`）也能离线复算书中全部算例。
- **关于引用与案例**：各篇末尾保留同行评审论文与临床指南链接，第 5 节的示意案例用于演示不同体型、年龄、性别和加班场景下的具体算例，第 6 节整理成可直接勾选的日常参考项。

## 按问题选择阅读路径

| 你眼下最紧迫的痛点 | 推荐阅读顺序 | 对应计算命令 |
|---|---|---|
| 体检报脂肪肝、高尿酸、腰围变粗，外卖和聚餐总超标 | HLT-01 → HLT-02 → HLT-03 → HLT-04 → HLT-17 | `python3 tools/arith.py bmr` / `budget` / `metabolic` |
| 入睡慢、下午靠咖啡顶着、凌晨值班后连崩两夜 | HLT-05 → HLT-06 → HLT-07 | `python3 tools/arith.py caffeine` / `sleep` |
| 没整块时间去健身房、肩颈腰椎僵硬酸痛 | HLT-08 → HLT-09 → HLT-10 → HLT-11 | `python3 tools/arith.py hr` / `ergo` |
| 眼干怕光、常戴降噪耳机、加班停不下来、习惯总在第三周断档 | HLT-11 → HLT-12 → HLT-13 | `python3 tools/arith.py noise` |
| 长期紧绷、提不起劲、分不清普通倦怠还是焦虑抑郁 | HLT-14 → HLT-15 | `python3 tools/arith.py hrv` / `screen` |
| 拿到年度体检报告，面对满屏箭头、结节和转氨酶不知所措 | HLT-16 → HLT-04 → HLT-17 → HLT-18 | `python3 tools/arith.py checkup` |

## 全书 18 篇目录

### 阶段一 · 代谢与饮食

| 编号 | 篇目 | 核心内容 |
|---|---|---|
| HLT-01 | [能量代谢基础：BMR、TDEE、热量预算与三大供能通路](./01-metabolism-and-energy-budget.md) | 四分量能耗、NEAT 日常活动杠杆、脂肪 84% 经肺呼出、纠偏 20–60 岁代谢下滑与喝水误区 |
| HLT-02 | [宏量营养与控糖：GI/GL、蛋白质底线与碳水真相](./02-macronutrients-and-glycemic-control.md) | GI 与 GL 剂量模型、进食顺序控餐后血糖、1.2–1.6 g/kg 蛋白保肌、纠偏极端断碳水 |
| HLT-03 | [外食、食堂与聚餐实战：烹调热量、饮品陷阱与 13 类场景点菜](./03-dining-out-and-workday-eating.md) | 四级烹调热量倍率、奶茶与酒精隐形热量、周预算回补与糖原储水拆解、13 类外食点菜 |
| HLT-04 | [代谢四高自救：脂肪肝逆转、高尿酸痛风与血脂血压干预](./04-metabolic-risks-fatty-liver-and-uric-acid.md) | 脂肪肝减重 5%–10% 逆转、纠偏植物嘌呤误区并锁定果糖酒精、DASH 饮食与外卖控钠 |

### 阶段二 · 作息与睡眠

| 编号 | 篇目 | 核心内容 |
|---|---|---|
| HLT-05 | [睡眠架构与昼夜节律：双过程模型、深睡恢复与光照调节](./05-sleep-architecture-and-circadian-rhythm.md) | 双过程模型、少睡 2 小时损失超半数 REM、慢性睡眠债盲区、晨光与凉爽卧室调节 |
| HLT-06 | [咖啡因、酒精与入睡困难：药代动力学曲线与 CBT-I](./06-caffeine-alcohol-and-sleep-hygiene.md) | 咖啡因衰减曲线、酒精假助眠与 REM 抑制、睡前 5 分钟写明日待办、一线非药物 CBT-I |
| HLT-07 | [熬夜、On-Call 与跨时区恢复：补救方案、战略小睡与社会时差](./07-oncall-shift-and-circadian-recovery.md) | 单夜剥夺胰岛素抵抗、10–20 分钟短小睡与咖啡小睡、48 小时补救、社会时差与跨时区用光 |

### 阶段三 · 锻炼与体能

| 编号 | 篇目 | 核心内容 |
|---|---|---|
| HLT-08 | [有氧引擎与心肺长寿：Zone 2、VO2max 与碎片运动](./08-aerobic-fitness-and-zone2-vo2max.md) | VO2max 生存权重、Tanaka 与 Karvonen 心率区间、80/20 极化配比、300 kcal 耗时与爬楼零食 |
| HLT-09 | [抗阻训练与最小有效剂量：防肌少症、复合动作与每周 2×35 分钟方案](./09-strength-training-and-minimal-effective-dose.md) | 30 岁后肌量衰减、每周 2×35 分钟五大复合动作、RIR 与双渐进、一水肌酸与分餐蛋白 |
| HLT-10 | [久坐危害与关节保养：定时起身与肩颈腰腕养护](./10-sedentary-hazard-and-mobility-maintenance.md) | 久坐抵消门槛、每 30 分钟轻走降血糖峰、颈椎 0°–60° 负荷、McGill Big 3 与腕管分诊 |

### 阶段四 · 工作与工学

| 编号 | 篇目 | 核心内容 |
|---|---|---|
| HLT-11 | [工位人体工学：显示器视距、脊柱支撑、坐站交替与键鼠力学](./11-ergonomics-and-workstation-engineering.md) | 椎间盘实测内压、座椅四步调节、160–190 cm 身高桌椅公式、坐站交替与中立腕键鼠 |
| HLT-12 | [视觉保护、听力安全与认知精力：干眼、声压剂量与超日节律](./12-vision-hearing-and-cognitive-energy.md) | 盯屏眨眼率与 20-20-20、纠偏防蓝光镜、NIOSH 3 dB 声压剂量、90 分钟深度块与离屏休息 |
| HLT-13 | [可持续研发节奏：工时拐点、过劳风险与习惯设计](./13-sustainable-pace-and-boundary-engineering.md) | 49 小时产出拐点、≥55 小时卒中风险升 35%、66 天习惯曲线与不连漏两天、团队异步边界 |

### 阶段五 · 心理与体检

| 编号 | 篇目 | 核心内容 |
|---|---|---|
| HLT-14 | [压力生理与职业倦怠：HPA 轴、HRV 指标与减压方法](./14-stress-physiology-and-burnout-prevention.md) | SAM 与 HPA 双通路、夜间 HRV 个人基线、ICD-11 职业倦怠、生理叹息与 20 分钟户外散步 |
| HLT-15 | [心理健康自筛与专业求助：焦虑抑郁边界、PHQ-9/GAD-7 与就医路径](./15-mental-health-screening-and-help-seeking.md) | 情绪低落与临床障碍三标尺、PHQ-9/GAD-7 与第 9 题危机规则、躯体排雷与 12356 热线 |
| HLT-16 | [年度体检解读：生化面板、假警报排查与分龄加项](./16-annual-checkup-decoding-and-biomarkers.md) | 3–5 年纵向趋势、HbA1c/non-HDL-C/Lp(a)/eGFR、结节分级、25–45+ 分龄加项与检前 72 小时准备 |

### 索引与工具卷

| 编号 | 篇目 | 核心内容 |
|---|---|---|
| HLT-17 | [全书自查清单、13 类外食红绿灯总表与体检分诊手册](./17-health-checklists-and-dining-reference.md) | 日周季年四级自查总表、13 类 122 项外食红绿灯、16 类体检三维分诊表、12 个伪科普纠偏 |
| HLT-18 | [健康算术速查与 tools/arith.py 命令行计算器](./18-health-arithmetic-and-calculator.md) | 全书 12 组生理公式卡片、`tools/arith.py` 12 个子命令真实示例与男女工程师端到端面板 |

## 延伸姊妹书

- [SRE-RunBook](https://zyaochen.github.io/sre-runbook/)：分布式生产系统的值班、容量与稳定性工程手册。
- [程序员的数学思维](https://zyaochen.github.io/programmer-math-thinking/)：写给工程师的直觉化、可验算、手绘风数学原理全书。

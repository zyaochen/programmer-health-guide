# HLT-18｜索引｜健康算术速查与 tools/arith.py 命令行计算器

> **一句话**：把全书 16 章分散在饮食代谢、昼夜节律、心肺工学、压力自筛与年度体检里的核心生理公式，统一收敛为 12 组参数口径一致的数学速查卡片与纯标准库命令行工具 `tools/arith.py`，让每一项个人健康决策都能用可复现的算术核验。
>
> 🎯 **这篇文档解决什么问题**：(1) 看完饮食与减重章节仍算不清自己每天该吃多少千卡、减重 12 周为何落后于线性预期；(2) 喝完下午茶或调整周末作息后，无法定量评估睡前残余咖啡因与社会时差到底损失了多少睡眠效率；(3) 换了升降桌、买了降噪耳机或跑完体检，不知道身高对应多少厘米桌高、耳机音量超标几倍、以及肌酐和血脂怎么换算与复核；(4) 想把个人健康指标接入本地脚本或周报，缺少零依赖、支持 `--json` 且经过单元测试守护的计算引擎。
>
> 使用方式：第 1–4 章按「能量代谢 → 睡眠药代 → 运动工学 → 心理体检」四域速查 12 组公式的数学表达、临床边界与真实命令输出；第 5 章对照 30 岁男性与 28 岁女性工程师的全量 12 项端到端仪表盘算例；日常周期核算可直接跳至第 6 章 Runbook。文中数据核对于 2026 年 12 月，属循证健康科普与生活方式工程参考，不替代执业医师的个体诊断与治疗方案。

## 导读 · 先给结论

- **单一真相源消除口径漂移**：`tools/arith.py` 仅用 Python 标准库沉淀全书 01–16 章核心公式，由 `tools/test_arith.py` 守护全书算例零漂移；全部 12 个子命令支持 `--json` 输出。
- **能量与代谢四常数**：静息代谢首选 Mifflin-St Jeor[[1]](https://doi.org/10.1093/ajcn/51.2.241)，动态减重遵循 Hall 模型（稳态 23.9 kcal/d/kg、半衰期 1 年）[[4]](https://pmc.ncbi.nlm.nih.gov/articles/PMC3880593/)；血糖控制看血糖负荷 $`\text{GL}=\text{GI}\times\text{可利用碳水}/100`$[[5]](https://pmc.ncbi.nlm.nih.gov/articles/PMC2584181/)；钠换算食盐精确系数 2.542（WHO 上限 2000 mg 钠 / 5 g 盐）[[10]](https://www.who.int/news-room/fact-sheets/detail/sodium-reduction)。
- **节律、心肺与听力皆呈非线性**：咖啡因按一级指数衰减（半衰期均值 5 小时）[[11]](https://www.ncbi.nlm.nih.gov/books/NBK223808/)；NIOSH 听力采用 3 dB 交换率（每 +3 dBA 安全时长减半）[[20]](https://pmc.ncbi.nlm.nih.gov/articles/PMC10562059/)；最大心率用 Tanaka $`208-0.7\times\text{age}`$ 配合 Karvonen 锁定 Zone 2[[16]](https://doi.org/10.1016/s0735-1097%2800%2901054-8)。
- **告警服从个体基线与安全硬覆盖**：HRV（RMSSD）以个人 30 天基线 ±0.5 SD 为 SWC、低于 −1.5 SD 触发红灯，不跨人攀比[[21]](https://pmc.ncbi.nlm.nih.gov/articles/PMC3936188/)[[22]](https://pmc.ncbi.nlm.nih.gov/articles/PMC8659706/)；`screen` 内置 PHQ-9 第 9 题 ≥ 1 的 P0 硬覆盖并直达 12356 热线[[24]](https://pmc.ncbi.nlm.nih.gov/articles/PMC4086215/)[[25]](https://www.gov.cn/zhengce/zhengceku/202412/content_6994470.htm)。
- **体检核算聚焦假警报排雷**：CKD-EPI 2021 联合胱抑素 C（eGFRcr-cys）鉴别肌酐假升高[[27]](https://pmc.ncbi.nlm.nih.gov/articles/PMC8822996/)；non-HDL-C、残粒胆固醇与 FIB-4 补齐血脂与肝纤维化盲区[[26]](https://pmc.ncbi.nlm.nih.gov/articles/PMC10498001/)[[28]](https://pmc.ncbi.nlm.nih.gov/articles/PMC10735173/)。

本篇横跨全书六个核心维度（代谢、节律、心肺、工学、心理、体检），为 [HLT-17](./17-health-checklists-and-dining-reference.md) 的自查清单提供底层数学规格书与命令行引擎。

![十二组健康公式构成六维可复算观测闭环](assets/18-health-arithmetic-and-calculator/fig-01.svg)

| 章节 | 回答的日常问题 | 核心机制 / 模型 | 量化工具 / 阈值 |
|---|---|---|---|
| 第 1 章 | 每天吃多少不掉肌、西瓜能不能吃、聚餐重 2 kg 怎么拆、钠盐与生化单位怎么换算 | MSJ/RS/KM 三式、Hall 动态减重、GL/TEF、糖原钠储水、MASLD 里程碑 | `bmr`、`gl`、`budget`、`metabolic`；WHtR < 0.5、钠 < 2000 mg |
| 第 2 章 | 睡前还剩多少咖啡因、几点喝最后一杯、失眠怎么缩床、周末晚起与跨时区多久恢复 | 一级消除动力学、SE 与 CBT-I 滴定、社会时差 $`\Delta\text{MS}`$、CBTmin 相移 | `sleep`、`caffeine`；SE ≥ 85%、$`\Delta\text{MS}`$ < 1 h、睡前 < 50 mg |
| 第 3 章 | Zone 2 心率是多少、跑 300 kcal 要多久、不同身高桌椅显示器调多高、耳机音量安全吗 | Tanaka/Karvonen、2024 Compendium METs、Hansraj 颈载、NIOSH 3 dB | `hr`、`ergo`、`noise`；俯角 15°–20°、日/周声压剂量 < 100% |
| 第 4 章 | 手表 HRV 掉多少要降载、情绪低落何时挂精神科、体检肌酐/血脂/脂肪肝怎么交叉核验 | 个人 RMSSD 基线 SWC、PHQ-9/GAD-7 与 P0 硬覆盖、CKD-EPI 2021、FIB-4 | `hrv`、`screen`、`checkup`；z < −1.5 红灯、第 9 题 ≥ 1、FIB-4 < 1.3 |
| 第 5 章 | 12 组公式连成全套健康仪表盘怎么落地，大样本队列为何强调多指标联合评估 | 多因子风险叠加、30 岁男性与 28 岁女性工程师 12 项端到端跑通 | `tools/arith.py` 12 命令全量输出 + `--json` 自动化管道 |
| 第 6 章 | 如何按日、周、季、年把算术核验固化为低摩擦运维习惯 | 12 条可执行算术例行检查项与防漂移自测 | `python3 -m unittest discover -s tools` |

## 第 1 章 · 能量、宏量、周预算与代谢四高公式（`bmr` / `gl` / `budget` / `metabolic`）

能量与代谢域覆盖全书前四章（[HLT-01](./01-metabolism-and-energy-budget.md) 至 [HLT-04](./04-metabolic-risks-fatty-liver-and-uric-acid.md)）。工程师在减脂或调理四高时最常见的失误，是把静态常量当动态规律、把升糖速度当升糖总量、把次日水重波动当脂肪反弹，或混用国内 SI 单位与国际文献的传统单位。下面四个子命令把这一域的全部核算显式化。

![能量与代谢四组公式各司其职且边界清晰](assets/18-health-arithmetic-and-calculator/fig-02.svg)

### 1.1 `bmr`：三套静息代谢方程、减脂安全窗口与 Hall 动态模型

静息能量消耗（REE / BMR）是每日能量预算的基座。`tools/arith.py bmr` 同时计算三套权威方程，方便读者对照差异并选择与自身体成分最贴近的基准（单位：体重 $`W`$ 为 kg、身高 $`H`$ 为 cm、年龄 $`A`$ 为岁、去脂体重 $`\text{FFM}=W\cdot(1-\text{BF}\%/100)`$ 为 kg）：

$$
\text{BMR}_{\text{MSJ}} = 10W + 6.25H - 5A + s,\quad s = \begin{cases} +5 & \text{(男)} \\ -161 & \text{(女)} \end{cases}
$$

$$
\text{BMR}_{\text{RS}} = \begin{cases} 88.362 + 13.397W + 4.799H - 5.677A & \text{(男)} \\ 447.593 + 9.247W + 3.098H - 4.330A & \text{(女)} \end{cases}
$$

$$
\text{BMR}_{\text{KM}} = 370 + 21.6 \times \text{FFM}
$$

Mifflin-St Jeor（MSJ）[[1]](https://doi.org/10.1093/ajcn/51.2.241)在现代成年人群中误差最窄，作为 `bmr` 计算 $`\text{TDEE} = \text{BMR}_{\text{MSJ}} \times \text{PAL}`$ 的默认底座；Roza-Shizgal（RS）是对 1919 年 Harris-Benedict 的修正，精度约 ±14%[[2]](https://doi.org/10.1093/ajcn/40.1.168)，对久坐偏高体脂者偏高约 4%–5%；若已有稳定体脂估算，Katch-McArdle / Cunningham 方程基于去脂体重可解释 65%–90% 的静息代谢变异[[3]](https://doi.org/10.1093/ajcn/54.6.963)。

减脂推演切忌用 7700 kcal/kg 做多月线性外推。Hall《Lancet》动态模型表明，体重下降会同步降低代谢与活动耗能，稳态斜率约为每变动 100 kJ/d（约 23.90 kcal/d，$`1\text{ kcal}=4.184\text{ kJ}`$）引起 1 kg 体重变化，半衰期约 1 年（365 天），3 年达 95%[[4]](https://pmc.ncbi.nlm.nih.gov/articles/PMC3880593/)：

$$
\Delta W_{\text{steady}} = \frac{\Delta E}{100 / 4.184},\qquad \Delta W_{\text{Hall}}(d) = \Delta W_{\text{steady}} \cdot \left(1 - 2^{-d/365}\right)
$$

`bmr` 默认以 $`[\max(\text{BMR}_{\text{MSJ}}, \text{TDEE}-500),\; \text{TDEE}-300]`$ 为减脂安全窗；若 PAL 1.2 下 $`\text{TDEE}-300 < \text{BMR}_{\text{MSJ}}`$，则提示先提 PAL 至 1.40–1.45 再制造缺口。同时输出中国 BMI（超重 24.0–27.9、肥胖 ≥ 28.0）、WHO BMI（25.0–29.9 / ≥ 30.0）与腰高比 $`\text{WHtR}=\text{腰围}/\text{身高}`$（< 0.5）。

以下为仓库根目录执行 `bmr` 的真实输出（30 岁久坐男性，175 cm、78 kg、体脂 26%、腰围 91 cm）：

```text
$ python3 tools/arith.py bmr --weight 78 --height 175 --age 30 --sex male --body-fat 26 --waist 91 --pal 1.2 --deficit 400 --weeks 12
[BMR/TDEE] male 30y | 175.0 cm / 78.0 kg | BMI=25.47 (中国:超重 (24.0-27.9) / WHO:超重 (25.0-29.9))
  Mifflin-St Jeor : 1728.75 (~1729 kcal/d)
  Roza-Shizgal    : 1802.84 (~1803 kcal/d)
  Katch-McArdle   : 1616.75 (~1617 kcal/d, FFM=57.72 kg)
  腰高比 WHtR     : 0.520 (偏高 >=0.5)
  TDEE (PAL=1.20) : 2074.5 (~2075 kcal/d) | 参考 PAL=1.45: 2506.7 (~2507 kcal/d)
  减脂安全窗口    : 1729-1775 kcal/d (安全窗口落在 BMR 与 TDEE 之间)
  -400 kcal/d × 12 周: 静态 4.36 kg | Hall 动态 2.47 kg | 1 年 8.37 kg | 稳态 16.74 kg
```

同为 −400 kcal/d 持续 12 周，静态直线给 4.36 kg，Hall 动态仅 2.47 kg（差 1.89 kg）。提前算清曲线可避免把正常衰减误判成平台期。

### 1.2 `gl`：血糖负荷、蛋白质锚定宏量分配与食物热效应 TEF

控制餐后血糖波动看「质量 × 剂量」。升糖指数（GI，葡萄糖 = 100；低 ≤ 55、中 56–69、高 ≥ 70）只反映 50 g 等量碳水的升糖速度；真实餐后负荷看血糖负荷（GL；低 ≤ 10、中 11–19、高 ≥ 20）[[5]](https://pmc.ncbi.nlm.nih.gov/articles/PMC2584181/)：

$$
\text{GL} = \frac{\text{GI} \times \text{单份可利用碳水 (g)}}{100}
$$

例如生西瓜 GI 为 76 ± 4（高 GI），每 150 g 仅含 10.2 g 可利用碳水，$`\text{GL}=7.8`$（低）；吃 1000 g（68 g 碳水）GL 才升至 51.7。

日热量配额确定后，`gl` 按「蛋白（g/kg）锚定 → 脂肪供能比锁定 → 剩余归碳水」分配（蛋白 4、碳水 4、脂肪 9 kcal/g）：

$$
P_{\text{g}} = W \cdot r_P,\quad F_{\text{g}} = \frac{E_{\text{tot}} \cdot f_F}{9},\quad C_{\text{g}} = \frac{E_{\text{tot}} - 4P_{\text{g}} - 9F_{\text{g}}}{4}
$$

工具同时按 Westerterp 食物热效应（TEF）中值（蛋白 25%、碳水 7.5%、脂肪 1.5%）[[6]](https://pmc.ncbi.nlm.nih.gov/articles/PMC524030/)估算进食耗能，并附 WHO 游离糖上限（< 10% / < 5%）：

```text
$ python3 tools/arith.py gl --gi 76 --carb 10.2 --weight 75 --kcal 1800 --protein-gkg 1.4 --fat-pct 28
[GI/GL] GI=76 (高 GI) × 可利用碳水 10.2 g / 100 = GL 7.8 (低 GL)
[宏量分配 & TEF] 目标热量 1800 kcal/d
  蛋白质 : 105.0 g (420 kcal, 23.3%, 三餐均分 35.0 g/餐)
  碳水   : 219.0 g (876 kcal, 48.7%)
  脂肪   : 56.0 g (504 kcal, 28.0%)
  TEF 估 : 中值 178.3 kcal (9.9%), 区间 [127.8, 228.7] kcal
  WHO 游离糖上限: <10% = 45.0 g/d | <5% = 22.5 g/d
```

若要直接对比等热量（1800 kcal/d）下高蛋白结构（25% P / 45% C / 30% F）与高精制碳水外卖结构（12% P / 60% C / 28% F）的 TEF 差距，只需传入 `--protein-pct` 与 `--carb-pct`，二者 TEF 中值分别为 181.4 kcal 与 142.6 kcal，日均相差 +38.8 kcal（与正文第 2 章完全一致）。

### 1.3 `budget`：周热量均值回归与聚餐次日体重拆解

Racette 等人追踪 48 人 602 周显示，周末日均增重 +0.06 ± 0.03 kg 足以抵消工作日控卡[[8]](https://pmc.ncbi.nlm.nih.gov/articles/PMC3740215/)。`budget` 同步完成 7 天周均值回归、次日体重四分量拆解（真实脂肪上限 $`\Delta E/7700`$、糖原与 1:3 结合水 $`4\Delta G/1000`$、高钠细胞外液滞留及胃肠残余）与乙醇热量核算（0.789 g/ml、7 kcal/g[[7]](https://pmc.ncbi.nlm.nih.gov/articles/PMC4338356/)）：

$$
\Delta W_{\text{next\_day}} = \frac{\Delta E_{\text{surplus}}}{7700} + \frac{4\Delta G}{1000} + \left(\frac{\Delta \text{Na}_{\text{mg}}}{22.99 \times 140} \cdot \rho_{\text{ecf}}\right) + W_{\text{GI}}
$$

细胞外液钠取 140 mmol/L、钠摩尔质量 22.99 g/mol、默认急性滞留系数 $`\rho_{\text{ecf}}=0.59`$（+3000 mg 钠理论等渗 0.93 L、隔夜滞留 0.55 kg）。示例（5×1850 + 周六 2800 + 周日 1900 kcal，配 100 ml 52° 白酒）：

```text
$ python3 tools/arith.py budget --target 2000 --days 1850,1850,1850,1850,1850,2800,1900 --surplus-kcal 800 --extra-glycogen-g 250 --extra-sodium-mg 3000 --alcohol-ml 100 --abv 52
[周热量预算] 目标 2000 kcal/d (14000 kcal/周)
  实际周总 : 13950 kcal -> 日均 1992.9 kcal/d (周差 -50 kcal, 年静态等效 -0.34 kg)
[聚餐次日体重拆解] 净盈余 +800 kcal, 糖原 +250 g, 钠 +3000 mg
  最大真实脂肪增量 : +0.104 kg (~104 g)
  糖原+1:3 结合水  : +1.00 kg
  高钠细胞外液滞留 : +0.55 kg (理论等渗 0.93 L, +130.5 mmol Na)
  胃肠残余物       : +0.25 kg
  次日上秤总增幅   : +1.90 kg (其中 94.5% 为非脂肪水分与食糜)
[酒精核算] 100 ml (52.0% ABV) -> 纯乙醇 41.0 g = 287 kcal
```

次日 +1.90 kg 中真实脂肪上限仅 104 g，其余 94.5% 会在 48–72 小时内自然排出；全周经工作日微调归位至 13950 kcal（日均 1992.9 kcal），不必报复绝食。

### 1.4 `metabolic`：脂肪肝里程碑、钠-食盐换算与 SI↔mg/dL 转换

代谢相关脂肪性肝病（MASLD）、高钠高血压与高尿酸是程序员体检的高发集群。EASL-EASD-EASO 2024 临床实践指南明确了脂肪肝的阶梯式减重里程碑：持续减重 ≥ 5% 可显著减少肝脂肪变性，减重 7%–10% 可改善肝内炎症活动（MASH），减重 ≥ 10% 可逆转早期肝纤维化[[9]](https://pmc.ncbi.nlm.nih.gov/articles/PMC11519095/)；对于亚洲瘦型脂肪肝（BMI < 23），`--lean` 参数切换为 3% 与 5% 温和目标。

在限盐评估中，食品营养标签常标注「钠（mg）」，而膳食指南常讲「食盐（g）」。二者按氯化钠与钠的摩尔质量比 $`58.443 / 22.990 \approx 2.5421`$ 精确换算（WHO 实用简化系数取 2.5，即 2000 mg 钠对应 5.0 g 食盐）[[10]](https://www.who.int/news-room/fact-sheets/detail/sodium-reduction)。此外，国内化验单普遍使用国际单位制（SI：`mmol/L`、`μmol/L`），国际指南与英文论文多用传统单位（`mg/dL`），`metabolic` 内置全书统一分子量换算系数：

| 指标 | SI 单位 | 传统单位 | 换算公式 | 关键临床界值对照 |
|---|---|---|---|---|
| 血糖（Glucose） | mmol/L | mg/dL | $`\text{mg/dL} = \text{mmol/L} \times 18.02`$ | 5.6 mmol/L = 100.9 mg/dL；7.0 = 126.1 mg/dL |
| 胆固醇（TC/LDL/HDL） | mmol/L | mg/dL | $`\text{mg/dL} = \text{mmol/L} \times 38.67`$ | 2.6 mmol/L = 100.5 mg/dL；4.1 = 158.5 mg/dL |
| 甘油三酯（TG） | mmol/L | mg/dL | $`\text{mg/dL} = \text{mmol/L} \times 88.57`$ | 1.7 mmol/L = 150.6 mg/dL；2.3 = 203.7 mg/dL |
| 尿酸（Uric Acid） | μmol/L | mg/dL | $`\mu\text{mol/L} = \text{mg/dL} \times 59.48`$ | 360 μmol/L = 6.05 mg/dL；420 = 7.06 mg/dL |

运行示例（80 kg 脂肪肝程序员、典型三餐外卖 4200 mg 钠、尿酸 420 μmol/L 换算）：

```text
$ python3 tools/arith.py metabolic --weight 80 --weekly-loss 0.5 --sodium-mg 4200 --analyte uric_acid --value 420 --unit si
[脂肪肝减重里程碑] 起始 80.0 kg, 速度 0.50 kg/周
  -5%: 减 4.00 kg -> 目标 76.00 kg (8.0 周) | 显著减少肝脂肪变性 (steatosis)
  -7%: 减 5.60 kg -> 目标 74.40 kg (11.2 周) | 改善脂肪性肝炎 (MASH) 炎症活动
  -10%: 减 8.00 kg -> 目标 72.00 kg (16.0 周) | 改善早期肝纤维化 (fibrosis regression)
[钠 -> 食盐] 4200 mg 钠 = 10.68 g 食盐 (精确 2.542x) | WHO 2.5x = 10.50 g | 为 WHO 2000 mg 上限的 2.10x
[单位换算] uric_acid: 420.00 umol/L = 7.06 mg/dL (系数 59.48)
```

## 第 2 章 · 睡眠效率、社会时差、跨时区与咖啡因药代动力学（`sleep` / `caffeine`）

作息与睡眠域覆盖 [HLT-05](./05-sleep-architecture-and-circadian-rhythm.md) 至 [HLT-07](./07-oncall-shift-and-circadian-recovery.md)。失眠和白天犯困往往源于三个可被精确计算的数值漂移：卧床时间远大于实际睡着时间导致的睡眠效率坍塌、工作日与周末中点错位制造的慢性社会时差，以及下午含咖啡因饮品在睡前仍未衰减完的受体占位。

![咖啡因指数衰减与社会时差决定夜间睡眠效率](assets/18-health-arithmetic-and-calculator/fig-03.svg)

### 2.1 `sleep`：睡眠效率、CBT-I 卧床滴定、社会时差与跨时区相移

`tools/arith.py sleep` 集成三组标准算术：

1. **睡眠效率（SE）与 CBT-I 滴定**：AASM 2021 指南强烈推荐多组分 CBT-I 治疗成人慢性失眠[[12]](https://pmc.ncbi.nlm.nih.gov/articles/PMC7853203/)。计算 $`\text{SE} = (\text{TST}/\text{TIB})\times 100\%`$，以近期平均 TST 设初始卧床窗（下限 ≥ 300 min）并固定起床时刻，每周滴定：SE ≥ 85% 放宽 +15 min；80%–85% 维持；< 80% 收缩 −15 min。
2. **社会时差（$`\Delta\text{MS}`$）**：取工作日中点 MSW 与休息日中点 MSF 的 24 小时圆周最短差值及睡眠债校正中点 $`\text{MSF}_{\text{sc}}`$。Roenneberg 65,000+ 人队列证实社会时差每增 1 h，超重/肥胖比值比上升约 33%[[13]](https://doi.org/10.1016/j.cub.2012.03.038)。红线为周末起床偏移 ≤ +1 h、$`\Delta\text{MS} < 1.0\text{ h}`$。
3. **跨时区相移与 CBTmin 光照锚点**：按 Eastman & Burgess 实测，自然光向东提前约 57 min/d、向西推迟约 92 min/d；定时强光分别提速至 1.5 与 2.0 h/d[[14]](https://pmc.ncbi.nlm.nih.gov/articles/PMC2829880/)。CBTmin 约在习惯醒前 2.5 h，东飞 ≥ 8 时区若在首日 CBTmin 前误接强光易触发反向相移，`sleep` 直接给出目的地首日避光/接光指令。

以下为一次综合运行（失眠基线卧床 510 min 仅睡 360 min + 工作日 00:30–07:30 vs 周末 03:00–11:30 + 向东跨 8 时区出差）：

```text
$ python3 tools/arith.py sleep --tst-min 360 --tib-min 510 --wake 07:00 --work-sleep 00:30 --work-wake 07:30 --free-sleep 03:00 --free-wake 11:30 --time-zones 8 --direction east --home-wake 07:00
[睡眠效率 & CBT-I] TST=360 min / TIB=510 min -> SE=70.6%
  CBT-I 初始卧床窗 : 360 min (01:00-07:00)
  周度滴定动作     : -15 min (SE < 80%, 不低于 300 min 安全底线) -> 下一周 TIB=495 min
[社会时差] 工作日 7.00 h (中点 MSW=04:00) vs 休息日 8.50 h (中点 MSF=07:15, MSFsc=06:43)
  Delta_MS = 3.25 h (195 min) | 起床偏移 4.00 h | 高风险 (>=2.0 h，相当于每周跨 2 个以上时区)
[跨时区相移] east (向东相位提前), 跨越 8 时区 | 出发地 CBTmin=04:30 -> 目的地首日 CBTmin=12:30
  适应天数估 : 自然光照 8.4 d | 保守 8.0 d | 定时强光 5.3 d
  光照指令   : 第 1 天避开 12:30 前强光，在 12:30 后接触户外强光
```

注意睡眠效率为 70.6% 时，若要直接启动 CBT-I 睡眠限制协议，应以「初始卧床窗 360 min（01:00–07:00）」压实睡眠压力；而「周度滴定动作」则是针对已在执行协议中的当前 TIB 进行的逐周 ±15 min 调整。

### 2.2 `caffeine`：一级指数消除曲线与睡前截止时间反算

咖啡因通过竞争性拮抗大脑 A1/A2A 腺苷受体屏蔽困意，其在健康成人体内近似遵循一级消除动力学，平均血浆半衰期约 5 小时（受 CYP1A2 基因型、吸烟与避孕药等因素影响，个体范围可宽至 1.5–9.5 小时）[[11]](https://www.ncbi.nlm.nih.gov/books/NBK223808/)。多剂次摄入在睡前 $`t_{\text{bed}}`$ 时的叠加残余量与单剂降至阈值 $`C_{\text{target}}`$（默认 50 mg）所需提前量分别为：

$$
C_{\text{bed}} = \sum_{i} C_{0,i}\cdot 2^{-\Delta t_i / t_{1/2}},\qquad \Delta t_{\text{cutoff}} = t_{1/2}\cdot \log_2\!\left(\frac{C_0}{C_{\text{target}}}\right)
$$

`tools/arith.py caffeine` 允许通过多个 `--dose HH:MM:MG` 叠加全天咖啡、浓茶与隐藏高咖啡因奶茶（如港式奶茶单杯均值约 170 mg），除输出默认半衰期结果外，还自动并列打印快代谢（4 h）、平均（5 h）与慢代谢（7 h）三档睡前残余，并校验是否超出 400 mg/d 成人安全上限：

```text
$ python3 tools/arith.py caffeine --dose 09:30:150 --dose 15:00:150 --bedtime 23:00 --half-life 5.0 --target-mg 50
[咖啡因消除曲线] 入睡 23:00 | 日总摄入 300 mg (低于 400 mg 安全上限) | t1/2=5.0 h
  09:30 (150 mg, 经 13.5 h) -> 睡前残余 23.1 mg
  15:00 (150 mg, 经 8.0 h) -> 睡前残余 49.5 mg
  睡前总残余 : 72.6 mg (三档敏感度: 4h=52.0 mg | 5h=72.6 mg | 7h=107.3 mg)
  截止时间   : 单剂 150 mg 降至 <50 mg 需提前 7.92 h -> 最晚饮用 15:05
```

即使日总摄入 300 mg 远低于 400 mg 安全上限，15:00 的第二杯美式叠加 09:30 的第一杯，仍会在 23:00 留下 72.6 mg 残余（对慢代谢者高达 107.3 mg，等效临睡前喝下三分之二杯咖啡）。把第二杯提前至 13:00 或改喝低因，即可将 23:00 残余压回 50 mg 以内。

## 第 3 章 · 有氧心率、METs、工位人体工学与声压剂量（`hr` / `ergo` / `noise`）

运动与工位域覆盖 [HLT-08](./08-aerobic-fitness-and-zone2-vo2max.md) 至 [HLT-12](./12-vision-hearing-and-cognitive-energy.md)。这一域的共同特征是「体感严重失真」：跑步时常把灰区（Zone 3）当轻松跑、看 14 寸笔记本低头 30° 却察觉不到颈椎已承受 18 kg 载荷、在地铁里开大蓝牙耳机音量以为刚好听清却不知周声压剂量已超标两倍。三个子命令把这些隐性载荷全部数字化。

![运动心率、工位尺寸与声压剂量皆须量化控量](assets/18-health-arithmetic-and-calculator/fig-04.svg)

### 3.1 `hr`：Tanaka 最大心率、Karvonen 储备心率与 2024 Compendium METs

Tanaka 等人汇总 351 项研究（18,712 名受试者）与 514 人实验室交叉验证后证实，传统公式 $`220-\text{age}`$ 会在中年以后低估最大心率，更准确的与性别及运动史无关的线性回归为[[16]](https://doi.org/10.1016/s0735-1097%2800%2901054-8)：

$$
\text{HR}_{\max} = 208 - 0.7 \times \text{age}
$$

引入静息心率 $`\text{HR}_{\text{rest}}`$ 后，储备心率 $`\text{HRR} = \text{HR}_{\max} - \text{HR}_{\text{rest}}`$，Karvonen 目标心率方程为 $`\text{HR}_{\text{target}}(p) = \text{HR}_{\text{rest}} + p\cdot \text{HRR}`$。相比纯 $`\%\text{HR}_{\max}`$，Karvonen 区间能反映心肺底子差异（同样 30 岁，静息心率 52 bpm 与 76 bpm 的 Zone 2 下限相差近 10 bpm）。

在运动能耗核算上，2024 年版《成人身体活动纲要》（1,114 项活动，1 MET ≈ 3.5 mL/kg/min ≈ 1.0 kcal/kg/h）区分中等强度（3.0–5.9 METs）与剧烈强度（≥ 6.0 METs）[[17]](https://pmc.ncbi.nlm.nih.gov/articles/PMC10818145/)。`tools/arith.py hr` 同时报告「总消耗（gross）」与「扣除静坐 1.0 MET 后的净增量（net）」，并附带扣减约 28% 基础代谢代偿后的净日总消耗增益（对应 [HLT-08](./08-aerobic-fitness-and-zone2-vo2max.md) 的约束能量模型）：

$$
E_{\text{gross}} = \text{MET} \cdot W \cdot \frac{t_{\min}}{60},\qquad E_{\text{net}} = (\text{MET} - 1.0)\cdot W \cdot \frac{t_{\min}}{60}
$$

真实运行示例（30 岁、静息心率 62 bpm、75 kg、慢跑 7.5 METs 消耗 300 kcal）：

```text
$ python3 tools/arith.py hr --age 30 --hr-rest 62 --weight 75 --met 7.5 --target-kcal 300 --duration-min 32
[心率区间] 年龄 30 岁 | 静息心率 62 bpm | Tanaka HRmax=187.0 bpm (Fox 190.0) | HRR=125.0 bpm
  Zone 1 (恢复/轻度)     (50-60% ): Karvonen 124.5-137.0 bpm | %HRmax  93.5-112.2 bpm
  Zone 2 (有氧基座)      (60-70% ): Karvonen 137.0-149.5 bpm | %HRmax 112.2-130.9 bpm
  Zone 3 (节奏/灰色区)    (70-80% ): Karvonen 149.5-162.0 bpm | %HRmax 130.9-149.6 bpm
  Zone 4 (乳酸阈)       (80-90% ): Karvonen 162.0-174.5 bpm | %HRmax 149.6-168.3 bpm
  Zone 5 (VO2max 峰值) (90-100%): Karvonen 174.5-187.0 bpm | %HRmax 168.3-187.0 bpm
[METs 能耗] 75.0 kg @ 7.5 METs -> 消耗 300 kcal: 总耗时 32.0 min | 净增量耗时 36.9 min (扣 28% 代偿后净 TEE 增益 216.0 kcal)
  指定时长 32.0 min -> 总消耗 300.0 kcal | 净增量 260.0 kcal
```

加上 `--table` 参数还可一次打印 8 种常见程序员活动（休闲共享单车 4.0 METs、快走 4.8 METs、体感拳击 5.0 METs、羽毛球 5.5 METs、自由泳 5.8 METs、公路车 6.8 METs、慢跑 7.5 METs、慢速跳绳 8.3 METs）消耗 300 kcal 的精确总/净时长。

### 3.2 `ergo`：Hansraj 颈椎前倾负荷与按身高推算工位尺寸

15 项研究的荟萃分析表明，成年颈痛患者头前伸角度显著大于无症状人群，且前伸程度与疼痛强度（$`r=-0.55`$）及功能障碍（$`r=-0.42`$）直接相关[[29]](https://pmc.ncbi.nlm.nih.gov/articles/PMC6942109/)。Hansraj 有限元模型量化了前倾角从 0° 增至 60° 时颈椎承受的等效负荷：0° 约 11 lb（4.99 kg）、15° 约 27 lb（12.25 kg，2.45 倍）、30° 约 40 lb（18.14 kg，3.64 倍）、45° 约 49 lb（22.23 kg，4.45 倍）、60° 约 60 lb（27.22 kg，5.45 倍）。`tools/arith.py ergo` 支持 0°–60° 任意角度的分段线性插值与 8 小时累积载荷冲量（$`\text{kg}\cdot\text{h}`$）估算。

在工位几何端，`ergo` 采用与 ANSI/HFES 100 及 CCOHS 显示器定位指引（视距约一臂长、视中心低于水平线约 15°）[[18]](https://www.ccohs.ca/oshanswers/ergonomics/office/monitor_positioning.html) 对齐的比例人体测量公式（默认室内平底鞋厚 2.5 cm、机械键盘厚 2.5 cm、27 寸 16:9 显示器顶边低于眼高 2.0 cm）：

$$
H_{\text{seat}} = 0.250 H + h_{\text{shoe}},\qquad H_{\text{desk,sit}} = H_{\text{seat}} + 0.145 H - h_{\text{kb}}
$$

$$
H_{\text{desk,stand}} = 0.625 H + h_{\text{shoe}} - h_{\text{kb}},\qquad H_{\text{mon,top}} = (H_{\text{seat}} + 0.445 H) - 2.0
$$

$$
d_{\text{arm}} = 0.380 H,\qquad \theta_{\text{gaze}} = \arctan\!\left(\frac{2.0 + h_{\text{panel}}/2}{d_{\text{arm}}}\right)
$$

下表展示 `ergo` 对 160–190 cm 典型程序员身高输出的工位基准参数（均扣除 2.5 cm 键盘厚，方便直接对着卷尺与电动升降桌面板读数设置）：

| 身高 (cm) | 建议座高 (cm) | 坐姿桌高 (cm) | 对比 75 cm 固定桌 | 站姿桌高 (cm) | 坐姿屏顶边 (cm) | 建议视距 (cm) | 27 寸屏视俯角 |
|---|---|---|---|---|---|---|---|
| 160 | 42.5 | 63.2 | 高出 +11.8 cm | 100.0 | 111.7 | 54–68 | 17.2° |
| 163 | 43.2 | 64.4 | 高出 +10.6 cm | 101.9 | 113.8 | 55–69 | 16.9° |
| 170 | 45.0 | 67.2 | 高出 +7.8 cm | 106.2 | 118.7 | 58–72 | 16.2° |
| 175 | 46.2 | 69.1 | 高出 +5.9 cm | 109.4 | 122.1 | 60–74 | 15.8° |
| 180 | 47.5 | 71.1 | 高出 +3.9 cm | 112.5 | 125.6 | 61–75 | 15.4° |
| 185 | 48.8 | 73.1 | 高出 +1.9 cm | 115.6 | 129.1 | 63–75 | 15.0° |
| 190 | 50.0 | 75.0 | 恰好持平 0.0 cm | 118.8 | 132.6 | 65–75 | 14.6° |

不难发现，办公室常见的 75 cm 固定桌其实只刚好适配 190 cm 身高；163 cm 与 175 cm 工程师在固定桌上分别被迫多耸肩 10.6 cm 与 5.9 cm（对应 [HLT-11](./11-ergonomics-and-workstation-engineering.md) 里加脚踏、调高座椅或换升降桌的物理依据）。实测命令输出如下：

```text
$ python3 tools/arith.py ergo --height 175 --neck-angle 30 --work-hours 8
[颈椎前倾负荷] 30° -> 40.0 lb = 18.14 kg (3.64x 中立位) | 8.0 h 累积冲量 145.1 kg·h
[工位几何尺寸] 身高 175.0 cm (鞋底 2.5 cm, 键盘厚 2.5 cm)
  座高            : 46.2 cm | 坐姿肘高 71.6 cm
  坐姿桌高        : 69.1 cm (比 75 cm 固定桌低 +5.9 cm)
  站姿桌高        : 109.4 cm (站姿肘高 111.9 cm)
  显示器顶边(坐/站): 122.1 cm / 164.1 cm (高出坐姿桌面 53.0 cm)
  建议视距与俯角  : 60-74 cm (中值 66 cm) | 视中心俯角 15.8°
```

### 3.3 `noise`：NIOSH 3 dB 交换率与 WHO-ITU H.870 周声压剂量

声压级（dBA）是对数尺度，声能每翻倍对应 +3 dB。NIOSH 1998 职业噪声标准以 85 dBA 8 小时/日为基准并采纳 3 dB 交换率[[20]](https://pmc.ncbi.nlm.nih.gov/articles/PMC10562059/)；WHO 与国际电信联盟（ITU-T H.870，2019）面向个人音频设备设定了更严格的成人周允许声压额度：80 dBA 每周 40 小时，同样遵循 3 dB 交换率[[19]](https://www.who.int/publications/i/item/9789241515276)：

$$
T_{\text{NIOSH}}(L) = 8 \times 2^{(85 - L)/3},\qquad T_{\text{WHO}}(L) = 40 \times 2^{(80 - L)/3},\qquad D = 100\% \times \sum_{i}\frac{C_i}{T(L_i)}
$$

只要累积声压剂量 $`D \ge 100\%`$ 即构成听毛细胞不可逆损伤的超限暴露。以下命令模拟无主动降噪（ANC）通勤工程师的典型一天（地铁 1 h @ 88 dBA + 开放办公区 3 h @ 85 dBA + 晚间 1 h @ 82 dBA），并查询 94 dBA 单值安全上限：

```text
$ python3 tools/arith.py noise --level 94 --segment 88:1 --segment 85:3 --segment 82:1
[声压安全时长] 94.0 dBA -> NIOSH 日限 1 h (1.00 h) | WHO-ITU 周限 1 h 34 min (1.57 h/wk)
[累积声压剂量]
   88.0 dBA ×  1.0 h -> NIOSH 日剂量   25.0% | WHO 周剂量   15.9%
   85.0 dBA ×  3.0 h -> NIOSH 日剂量   37.5% | WHO 周剂量   23.8%
   82.0 dBA ×  1.0 h -> NIOSH 日剂量    6.2% | WHO 周剂量    4.0%
  合计: NIOSH 日剂量 68.8% (安全 (<100%)) | WHO 周剂量 43.7% (安全 (<100%))
```

请留意上面单日 WHO 周剂量就已吃掉 43.7%：按 5 个工作日外加周末两天各 2 小时 82 dBA 累加（`--segment 88:5 --segment 85:15 --segment 82:9`），WHO 周声压剂量高达 234.1%（超限 2.34 倍）。换成开启 ANC 主动降噪并执行 60/60 原则（地铁 74 dBA、办公 70 dBA）后，单日 NIOSH 剂量直降至 2.5%、全周 WHO 剂量仅 9.1%，声能负荷下降逾 25 倍。

## 第 4 章 · 压力 HRV、心理自筛与年度体检解码公式（`hrv` / `screen` / `checkup`）

心理与体检域覆盖 [HLT-14](./14-stress-physiology-and-burnout-prevention.md) 至 [HLT-16](./16-annual-checkup-decoding-and-biomarkers.md)。这一域的算术不仅服务于日常自我观测，更直接关系到「何时降载」「何时求助」与「何时复查专科」的高风险分诊边界。

![HRV 与心理自筛状态机以第九题红旗为硬覆盖](assets/18-health-arithmetic-and-calculator/fig-05.svg)

### 4.1 `hrv`：个人 30 天 RMSSD 滚动基线、SWC 与红灯 z-score 分诊

心率变异性（HRV）中夜间或晨起静息 RMSSD（相邻正常 RR 间期差值的均方根，单位 ms）是衡量副交感迷走张力的首选时域指标。Altini & Plews 对 28,175 名个体、900 万条连续读数的 5 年队列分析显示，HRV 随年龄下降（$`r=-0.35`$）且个体间基线跨度极大，饮酒平均拉低 HRV 12%（心率 +6%）、急性生病拉低 10%（心率 +6%）[[22]](https://pmc.ncbi.nlm.nih.gov/articles/PMC8659706/)。因此，Buchheit 提出以个人纵向变异系数定义最小有意义变化（$`\text{SWC} = \pm 0.5\times \text{SD}`$）[[21]](https://pmc.ncbi.nlm.nih.gov/articles/PMC3936188/)：

$$
z = \frac{\text{RMSSD}_{\text{today}} - \mu_{30}}{\sigma_{30}},\qquad \text{SWC} = [\mu_{30} - 0.5\sigma_{30},\; \mu_{30} + 0.5\sigma_{30}]
$$

`tools/arith.py hrv` 支持通过 `--baseline` 直接传入逗号分隔的原始历史序列，或用 `--mean` 与 `--sd` 传入已知滚动统计量，并按三色规则分诊：
- **GREEN（正常带）**：$`z \ge -0.5`$ 且静息心率漂移 < +3 bpm；
- **YELLOW（警戒）**：$`-1.5 \le z < -0.5`$ 或静息心率升高 ≥ +3 bpm，建议当晚取消高强度训练、优先保睡眠；
- **RED（过载红灯）**：$`z < -1.5`$，或「近 7 天均值跌破 SWC 下界且静息心率升高 ≥ +4 bpm」，触发主动降载并排查感染前驱或持续睡眠债。

真实运行示例（工程师 A 个人基线 50.00 ± 5.42 ms，连续救火后跌至 39.0 ms 且静息心率 +6 bpm）：

```text
$ python3 tools/arith.py hrv --mean 50.0 --sd 5.42 --today 39.0 --rhr 64 --rhr-mean 58 --rolling-7d 42.5
[HRV 个人基线] RMSSD 均值=50.00 ms, SD=5.42 ms (CV=10.8%)
  SWC 正常带 (+/-0.5 SD): 47.3-52.7 ms | 黄灯 (-1.0 SD): <44.6 ms | 红灯 (-1.5 SD): <41.9 ms
  当日读数 39.0 ms (-22.0%, z=-2.03) | RHR 偏移 +6.0 bpm -> RED (过载/降载红灯)
```

同一读数 39.0 ms，如果放在个人基线为 36.0 ± 4.0 ms 的工程师 B 身上，则 $`z=+0.75`$ 属于状态良好的 GREEN。跨人攀比手表 HRV 绝对值既无生理意义，又会制造无谓焦虑。

### 4.2 `screen`：PHQ-9 / GAD-7 自动分档与第 9 题 P0 危机硬覆盖

PHQ-9（0–27 分）由 Kroenke 在 6,000 例患者中验证：0–4 正常、5–9 轻度、10–14 中度、15–19 中重度、20–27 重度，≥ 10 分敏感度与特异度均为 88%[[23]](https://pmc.ncbi.nlm.nih.gov/articles/PMC1495268/)。GAD-7（0–21 分）分档 0–4 / 5–9 / 10–14 / 15–21，USPSTF 2023 报告切点 ≥ 10 的合并敏感度 0.79、特异度 0.89[[30]](https://pmc.ncbi.nlm.nih.gov/articles/PMC13502369/)。按 5.2% 社区患病率结合后续个体数据荟萃（敏感度 0.88、特异度 0.85，见 [HLT-15](./15-mental-health-screening-and-help-seeking.md)），PHQ-9 ≥ 10 的 PPV 仅约 24.3%（若按原研究 88%/88% 亦仅 28.7%）、NPV 达 99.2%，属高召回初筛雷达，阳性应预约三甲精神科/临床心理科面诊并排查甲减、贫血、维 D 缺乏与睡眠呼吸暂停，不构成诊断。

`calc_mental_screen()` 的首要安全不变量来自 Simon 对 84,418 名门诊患者（207,265 份问卷）的追踪：第 9 题从 0 升至 3 分，1 年自杀未遂风险从 0.4% 升至 4%、死亡风险从 0.03% 升至 0.3%，独立于总分严重度[[24]](https://pmc.ncbi.nlm.nih.gov/articles/PMC4086215/)。因此第 9 题 ≥ 1 时无论总分多低均触发 P0 硬覆盖，直接指引全国统一心理援助热线 12356[[25]](https://www.gov.cn/zhengce/zhengceku/202412/content_6994470.htm) 与 120 急诊：

```text
$ python3 tools/arith.py screen --phq9 2,2,2,2,1,2,2,0,0 --gad7 1,1,1,2,1,1,0 --duration-weeks 3.5 --anhedonia --impairment
[心理自筛与分诊]
  PHQ-9 : 13/27 (中度抑郁症状, 阳性=True, 第9题=0, 危机红旗=False)
  GAD-7 : 7/21 (轻度焦虑症状, 阳性=False)
  分诊级别 : P2 规范专科评估（中度阳性或三标尺越线）
  建议路径 : 预约公立三甲医院精神科/临床心理科面诊（同步查 TSH/血常规/铁蛋白/B12/维D），可配 CBT/ACT
  危机热线 : 12356 (全国统一心理援助热线) | 说明: 标准化量表为高召回初筛工具，不构成独立临床诊断

$ python3 tools/arith.py screen --phq9 1,1,1,1,0,1,1,0,1 --gad7 1,1,1,1,0,0,0
[心理自筛与分诊]
  PHQ-9 : 7/27 (轻度抑郁症状, 阳性=False, 第9题=1, 危机红旗=True)
  GAD-7 : 4/21 (正常/无显著焦虑症状, 阳性=False)
  分诊级别 : P0 危机红旗（硬覆盖）
  建议路径 : 立即拨打全国统一心理援助热线 12356 / 急救 120 或前往医院急诊精神科，切勿独处
  危机热线 : 12356 (全国统一心理援助热线) | 说明: 标准化量表为高召回初筛工具，不构成独立临床诊断
```

### 4.3 `checkup`：CKD-EPI 2021 无种族 eGFR、进阶血脂与 FIB-4 肝纤维化初筛

![体检异常与健康计算器的四步工程分诊路由](assets/18-health-arithmetic-and-calculator/fig-06.svg)

常规体检化验单常隐藏两类解读偏差：一类是假警报（力量训练或补充一水肌酸引起血清肌酐轻度升高，误导单肌酐 eGFR 偏低），另一类是漏报（LDL-C 未见红箭头，但甘油三酯偏高且 HDL-C 偏低，导致全部致动脉硬化脂蛋白总量已越线）。`tools/arith.py checkup` 一次实现三组临床一线公式：

1. **CKD-EPI 2021 无种族 eGFR 方程**（Inker et al., NEJM 2021；其中 $`S_{\text{cr}} = \text{Scr}_{\mu\text{mol/L}} / 88.4`$，女性 $`\kappa=0.7,\alpha_{\text{cr}}=-0.241,\alpha_{\text{cc}}=-0.219`$，男性 $`\kappa=0.9,\alpha_{\text{cr}}=-0.302,\alpha_{\text{cc}}=-0.144`$）[[27]](https://pmc.ncbi.nlm.nih.gov/articles/PMC8822996/)：

$$
\text{eGFR}_{\text{cr}} = 142 \cdot \min\!\left(\frac{S_{\text{cr}}}{\kappa},1\right)^{\alpha_{\text{cr}}} \cdot \max\!\left(\frac{S_{\text{cr}}}{\kappa},1\right)^{-1.200} \cdot 0.9938^{\text{Age}} \cdot \begin{cases} 1.012 & \text{(女)} \\ 1.000 & \text{(男)} \end{cases}
$$

$$
\text{eGFR}_{\text{cr-cys}} = 135 \cdot \min\!\left(\frac{S_{\text{cr}}}{\kappa},1\right)^{\alpha_{\text{cc}}} \cdot \max\!\left(\frac{S_{\text{cr}}}{\kappa},1\right)^{-0.544} \cdot \min\!\left(\frac{S_{\text{cys}}}{0.8},1\right)^{-0.323} \cdot \max\!\left(\frac{S_{\text{cys}}}{0.8},1\right)^{-0.778} \cdot 0.9961^{\text{Age}} \cdot \begin{cases} 0.963 & \text{(女)} \\ 1.000 & \text{(男)} \end{cases}
$$

2. **进阶血脂三算式**（《中国血脂管理指南（2023）》将 non-HDL-C < 4.1 mmol/L 设为合适上限、理想 < 3.4 mmol/L，并列为 LDL-C 之后的次要干预靶点）[[26]](https://pmc.ncbi.nlm.nih.gov/articles/PMC10498001/)：

$$
\text{non-HDL-C} = \text{TC} - \text{HDL-C},\qquad \text{Remnant-C} = \text{TC} - \text{LDL-C} - \text{HDL-C},\qquad R_{\text{TG/HDL}} = \frac{\text{TG}}{\text{HDL-C}}
$$

3. **FIB-4 无创肝纤维化初筛评分**（AASLD 2023 指南推荐 FIB-4 < 1.3 可对 65 岁以下脂肪肝成人高阴性预测值排除进展期纤维化，1.3–2.67 属不确定区需进一步做肝弹性成像 FibroScan VCTE）[[28]](https://pmc.ncbi.nlm.nih.gov/articles/PMC10735173/)：

$$
\text{FIB-4} = \frac{\text{Age} \times \text{AST}}{\text{PLT}\,[10^9/\text{L}] \times \sqrt{\text{ALT}}}
$$

以下为真实运行输出（35 岁常做力量训练的男性工程师，肌酐 115 μmol/L 伴正常胱抑素 C 0.78 mg/L，同时血脂 LDL-C 3.1 正常但 TG 2.4、HDL 1.1）：

```text
$ python3 tools/arith.py checkup --age 35 --sex male --scr-umol 115 --scys 0.78 --tc 5.4 --ldl 3.1 --hdl 1.1 --tg 2.4 --ast 28 --alt 48 --plt 230
[CKD-EPI 2021 eGFR] Scr=115.0 umol/L (1.30 mg/dL) -> eGFRcr = 73.4 mL/min/1.73m^2
  联合胱抑素 C (0.78 mg/L) -> eGFRcr-cys = 97.2 mL/min/1.73m^2
[进阶血脂] non-HDL-C = 4.30 mmol/L (166.3 mg/dL) | Remnant-C = 1.20 mmol/L (46.4 mg/dL) | TG/HDL-C = 2.18
[FIB-4 肝纤维化初筛] Age 35, AST 28, ALT 48, PLT 230 -> FIB-4 = 0.62 (低风险 (<1.3，65 岁以下可排除进展期纤维化))
```

三条算术并看可迅速排雷：单看肌酐 115 μmol/L 的 eGFRcr 为 73.4，引入不受肌量影响的胱抑素 C 后 eGFRcr-cys 回到 97.2（排除假升高；若胱抑素 C 达 1.35 mg/L 则降至 64.1 提示真肾损）；相反，LDL-C 3.1 未见箭头但 non-HDL-C 达 4.30（超 4.1）、残粒胆固醇达 1.20，提示优先控甘油三酯与腰围；FIB-4 为 0.62（< 1.3）则排除进展期肝纤维化。

## 第 5 章 · 典型场景与临床/流行病学证据：两套工程师全量 12 项健康仪表盘端到端算例

把 12 组公式拆开单看只是孤立数字，真正能改变长期健康轨迹的做法，是像维护生产集群监控面板一样，把饮食、节律、心肺、工学、应激与生化放进同一张仪表盘里找首要瓶颈。

### 5.1 【临床/队列证据】多维度风险因子叠加与大样本生物标志物预测价值

多维度指标的联合预测力已在超大规模前瞻队列中得到验证：

- **心肺适能（CRF）**：Mandsager 追踪 122,007 名成人（中位随访 8.4 年、13,637 例死亡），低 vs 顶尖分位校正全因死亡 HR 高达 5.04（顶尖 vs 低 HR 0.20）；低于 vs 高于平均 HR 1.41，与吸烟（1.41）、糖尿病（1.40）及冠心病（1.29）同级，且无上限有害拐点[[15]](https://pmc.ncbi.nlm.nih.gov/articles/PMC6324439/)。
- **昼夜节律错位**：Roenneberg 65,000+ 人队列证实，控制睡长后社会时差每增 1 h，超重/肥胖风险上升约 33%[[13]](https://doi.org/10.1016/j.cub.2012.03.038)；只管热量却放任 $`\Delta\text{MS} \ge 2\text{ h}`$ 会让减脂事倍功半。
- **个人基线优于人口均值**：Altini & Plews 28,175 人 / 900 万条 5 年读数表明，相对个人基线的 HRV 与心率漂移才能灵敏捕获饮酒、生病与过载[[22]](https://pmc.ncbi.nlm.nih.gov/articles/PMC8659706/)；CKD-EPI 2021 eGFRcr-cys 显著缩小肌量误差[[27]](https://pmc.ncbi.nlm.nih.gov/articles/PMC8822996/)；Simon 84,418 例研究证实 PHQ-9 第 9 题是独立安全红旗[[24]](https://pmc.ncbi.nlm.nih.gov/articles/PMC4086215/)。

### 5.2 【示意】30 岁男性后端工程师全套 12 项健康仪表盘端到端跑通

以下为按机制构造的示意场景，数字为算例。画像参数：30 岁男性后端工程师，身高 175 cm、体重 78 kg、体脂 26%、腰围 91 cm、静息心率 62 bpm、工作日久坐（PAL 1.2），午间常吃白米饭外卖与两杯美式，周末报复性熬夜补觉，通勤无降噪耳机，近期连续发布后 HRV 下滑，年度体检见轻度脂肪肝与高甘油三酯。

逐项运行 `tools/arith.py` 12 个子命令后，得到如下端到端全量仪表盘（每个数字均与真实命令行输出逐位对齐）：

| 编号 | 子命令 | 输入参数 | 真实 CLI 输出 | 状态与动作 |
|---|---|---|---|---|
| 1 | `bmr` | 78 kg/175 cm/30y M/BF 26%/腰 91/PAL 1.2 | MSJ 1729、RS 1803、KM 1617；TDEE 2075（PAL 1.45 为 2507）；WHtR 0.520；12 周 Hall −2.47 kg | 红灯：先提 PAL 至 1.45，摄入 1750–2100 kcal |
| 2 | `gl` | 白米饭 150 g (GI 73, 碳 39 g)；2100 kcal / 1.4 g/kg | GL 28.5（高）；蛋白 109.2 g（36.4/餐）、碳 268.8 g、脂 65.3 g；TEF 198.7 kcal；糖 <10% 为 52.5 g | 黄灯：主食减半换杂粮，每餐 ≥ 35 g 蛋白 |
| 3 | `budget` | 目标 2000；5×1850+2800+1900；聚餐 +800 kcal/+250 g 糖原/+3000 mg 钠 | 周总 13950（日均 1992.9）；次日 +1.90 kg 中脂肪上限 104 g（94.5% 非脂肪） | 绿灯：周均值回归消化聚餐，不报复绝食 |
| 4 | `metabolic` | 78 kg/0.5 kg/wk；4200 mg 钠；尿酸 445 μmol/L | MASLD −5% (3.90 kg/7.8 wk)、−7% (5.46 kg/10.9 wk)、−10% (7.80 kg/15.6 wk)；钠 = 10.68 g 盐 (2.10x WHO)；尿酸 7.48 mg/dL | 红灯：砍汤汁降钠至 <2000 mg，16 周冲 −10% |
| 5 | `sleep` | TST 360/TIB 510；工作 00:30–07:30 vs 周末 03:00–11:30 | SE 70.6%、CBT-I 初始窗 01:00–07:00；MSW 04:00、MSF 07:15、$`\Delta\text{MS}`$ 3.25 h | 红灯：周末起床锁 08:30 前，压回 ≤ 1 h |
| 6 | `caffeine` | 09:30 150 mg + 15:00 150 mg；23:00 睡 / t1/2 5 h | 23:00 残余 72.6 mg（4h=52.0 / 7h=107.3）；150 mg 降至 <50 mg 需 7.92 h（15:05 截止） | 黄灯：第二杯提前至 13:00 或改低因 |
| 7 | `hr` | 30y/HRrest 62/78 kg/慢跑 7.5 METs/300 kcal | Tanaka HRmax 187.0、HRR 125.0；Zone 2 137.0–149.5 bpm；300 kcal 需总 30.8 / 净 35.5 min | 绿灯：每周 3×45 min Zone 2 打基座 |
| 8 | `ergo` | 175 cm / 颈前倾 30° / 8 h | 颈载 18.14 kg (3.64x, 145.1 kg·h)；座 46.2、坐桌 69.1（比 75 cm 桌低 5.9 cm）、站桌 109.4、屏顶 122.1 cm、俯角 15.8° | 红灯：外接显示器 + 调低坐桌 5.9 cm |
| 9 | `noise` | 1 h@88 + 3 h@85 + 1 h@82 dBA（含周末） | NIOSH 日剂量 68.8%；WHO 周剂量 234.1%（超限 2.34 倍） | 红灯：启用 ANC 降音量至 ≤ 74 dBA（周 9.1%） |
| 10 | `hrv` | 基线 50.00 ± 5.42 ms / RHR 58；当日 43.0 / RHR 62 | SWC 47.3–52.7、红灯 <41.9 ms；z = −1.29、RHR +4.0 -> YELLOW | 黄灯：暂停 HIIT，先补足 7.5 h 睡眠 |
| 11 | `screen` | PHQ-9=4 `[1,1,1,1,0,0,0,0,0]`；GAD-7=5；1.4 周 | PHQ-9 正常、GAD-7 轻度、第 9 题 = 0 -> P3 观察 | 浅黄：发版后落实睡眠/光照/运动，2 周复测 |
| 12 | `checkup` | 30y M / Scr 88 / TC 5.4, LDL 3.1, HDL 1.1, TG 2.4 / AST 28, ALT 48, PLT 230 | eGFRcr 104.4；non-HDL 4.30、Remnant 1.20、TG/HDL 2.18；FIB-4 0.53 | 黄转红：锁定高 TG / 残粒胆固醇与腰围 |

综合排序显示，无需同时改 12 件事，先抓 4 个瓶颈——降钠控精制主食并提 PAL 至 1.45、周末起床锚定 +1 h 内并前移次杯咖啡、外接屏调低桌高 5.9 cm、通勤启用 ANC——即可清零全表红灯。

### 5.3 【示意】28 岁女性前端工程师全套 12 项健康仪表盘端到端跑通

以下为按机制构造的示意场景，数字为算例。画像：28 岁女性前端工程师，163 cm、58 kg、体脂 28%、腰围 74 cm、静息心率 66 bpm，通勤快走加每周 2 次居家训练（PAL 1.45），17:00 习惯喝港式奶茶，在 75 cm 固定桌用 14 寸笔记本，已配 ANC 耳机，近期冲刺期轻度焦虑。

| 编号 | 子命令 | 输入参数 | 真实 CLI 输出 | 状态与动作 |
|---|---|---|---|---|
| 1 | `bmr` | 58 kg/163 cm/28y F/BF 28%/腰 74/PAL 1.45/缺口 350 | BMI 21.83、WHtR 0.454；MSJ 1298、RS 1368、KM 1272；TDEE 1882（窗 1382–1582）；12 周 Hall −2.16 kg | 绿灯：体重正常，塑形期不跌破 BMR |
| 2 | `gl` | 白米饭 150 g (GI 73, 碳 39 g)；1530 kcal / 1.5 g/kg | GL 28.5；蛋白 87.0 g（29.0/餐）、碳 188.4 g、脂 47.6 g；TEF 149.9 kcal；糖 <10% 为 38.2 g | 绿转黄：1 杯全糖奶茶即超糖限，补足早晚蛋白 |
| 3 | `budget` | 目标 1550；5×1450+2150+1500；聚餐 +600 kcal/+180 g 糖原/+2400 mg 钠 | 周总 10900（日均 1557.1）；次日 +1.49 kg 中脂肪上限 78 g（94.8% 非脂肪） | 绿灯：周预算稳健，不因水重焦虑 |
| 4 | `metabolic` | 58 kg/`--lean` 0.35 kg/wk；3200 mg 钠；血糖 5.1 mmol/L | 瘦型 −3% (1.74 kg/5.0 wk)、−5% (2.90 kg/8.3 wk)；钠 = 8.13 g 盐 (1.60x WHO)；血糖 91.90 mg/dL | 浅黄：少喝外卖汤底把钠压至 <2000 mg |
| 5 | `sleep` | TST 410/TIB 470；工作 00:00–07:30 vs 周末 01:30–09:30 | SE 87.2%（+15 min 放宽区）；MSW 03:45、MSF 05:30、$`\Delta\text{MS}`$ 1.75 h | 黄灯：周末起床从 09:30 收紧至 08:30 |
| 6 | `caffeine` | 10:00 120 mg + 17:00 港式奶茶 170 mg；23:30 睡 / t1/2 5 h | 23:30 残余 87.5 mg（4h=66.7 / 7h=120.8）；170 mg 降至 <50 mg 需 8.83 h（14:40 截止） | 红灯：停掉 17:00 奶茶，改 14:30 前无糖茶 |
| 7 | `hr` | 28y/HRrest 66/58 kg/快走 4.8 METs/40 min | Tanaka HRmax 188.4、HRR 122.4；Zone 2 139.4–151.7 bpm；40 min 总耗 185.6 / 净 146.9 kcal | 绿灯：叠加每周 2×35 min 抗阻（见 [HLT-09](./09-strength-training-and-minimal-effective-dose.md)） |
| 8 | `ergo` | 163 cm / 颈前倾 30° / 8 h | 颈载 18.14 kg (3.64x)；座 43.2、坐桌 64.4（比 75 cm 桌低 10.6 cm）、站桌 101.9、屏顶 113.8 cm、俯角 16.9° | 红灯：75 cm 桌偏高 10.6 cm，配外接屏 + 脚踏 + 外接键鼠 |
| 9 | `noise` | ANC 1 h@74 + 4 h@70 dBA | NIOSH 日剂量 2.5%、WHO 日贡献 1.6%（全周 9.1%） | 绿灯：ANC + 60/60 典范，继续保持 |
| 10 | `hrv` | 基线 56.0 ± 6.0 ms / RHR 66；当日 53.5 / RHR 67 | SWC 53.0–59.0、红灯 <47.0 ms；z = −0.42、RHR +1.0 -> GREEN | 绿灯：自主神经恢复余额充足 |
| 11 | `screen` | PHQ-9=7 `[1,1,1,1,1,1,1,0,0]`；GAD-7=8；2.0 周 | 轻度抑郁/焦虑、第 9 题 = 0 -> P3 观察与结构化支持 | 黄灯：每日 5 min 生理叹息 + 20 min 户外走，2 周复测 |
| 12 | `checkup` | 28y F / Scr 60 / TC 4.5, LDL 2.4, HDL 1.5, TG 1.1 / AST 20, ALT 18, PLT 245 | eGFRcr 121.6；non-HDL 3.00、Remnant 0.60、TG/HDL 0.73；FIB-4 0.54 | 绿灯：肝肾血脂优良，留存作纵向基线 |

两位工程师的首要瓶颈完全不同：前者在代谢四高、社会时差与听力负荷；后者生化指标优良，真正高杠杆动作是解决 163 cm 身高面对 75 cm 固定桌的 +10.6 cm 耸肩落差、停掉 17:00 高咖啡因奶茶，并跟进冲刺期轻度焦虑复测。

### 5.4 三类扩展差异化画像端到端面板与 JSON 季度监控管道

为了覆盖更广泛的体型与年龄边界，再补充三套直接经 `tools/arith.py` 实测复算的扩展画像仪表盘（25 岁 54 kg 偏瘦健康增重男、36 岁 92 kg 四高大基数男、45 岁 60 kg 围绝经期女高管），并与 JSON 自动化季度档案流程串联成闭环：

- **画像 C（25 岁偏瘦健康增重男，176 cm / 54 kg，BMI 17.43，PAL 1.45）**：CLI 实测 Mifflin-St Jeor BMR 1520 kcal/d、TDEE 2204 kcal/d；增重目标设定温和盈余 +320 kcal/d（约 2520 kcal/d）、蛋白质锚定 86–95 g/d，靠液态高密度加餐 + 每周 3 次抗阻把盈余导向肌肉而非内脏脂肪（联动 [HLT-01](./01-metabolism-and-energy-budget.md) 5.3 节与 [HLT-09](./09-strength-training-and-minimal-effective-dose.md)）。
- **画像 D（36 岁四高大基数架构师，176 cm / 92 kg，腰围 99 cm，BMI 29.70，PAL 1.2）**：CLI 实测 MSJ BMR 1845 kcal/d、WHtR 0.562；`checkup` 输出 `eGFRcr = 104.9`、non-HDL-C 4.70 mmol/L、Remnant-C 1.30 mmol/L、TG/HDL 3.10、FIB-4 0.83（低危）；首要路径是心内/风湿并行控压降酸 + 8 周护膝坡度快走/功率车起步（联动 [HLT-04](./04-metabolic-risks-fatty-liver-and-uric-acid.md) 与 [HLT-08](./08-aerobic-fitness-and-zone2-vo2max.md)）。
- **画像 E（45 岁围绝经期女性高管，163 cm / 60 kg，BMI 22.58，RHR 64 bpm）**：CLI 实测 MSJ BMR 1233 kcal/d、TDEE 1788 kcal/d、Tanaka HRmax 176.5 bpm（Zone 2 131.5–142.8 bpm）、`eGFRcr = 97.0`、non-HDL-C 4.40 mmol/L、FIB-4 0.94；75 cm 固定桌高出其理想坐姿桌高 10.6 cm；核心路径是排查铁蛋白/TSH/血脂与 45 岁基线胃肠镜，靠抗阻保肌保骨拒绝极端节食。

![三类扩展画像仪表盘对照：25 岁增重、36 岁四高与 45 岁女高管](assets/18-health-arithmetic-and-calculator/fig-07.svg)

所有 12 个子命令均支持 `--json`，输出不含多余装饰字符的标准 UTF-8 JSON，可直接与 `jq` 或本地记录脚本串联，例如每月体检或换季复盘时留存一份个人基线快照：

```bash
# 生成 JSON 快照并提取关键字段（不写死绝对路径，便于跨机器复用）
python3 tools/arith.py bmr --weight 78 --height 175 --age 30 --sex male --body-fat 26 --waist 91 --pal 1.45 --json
python3 tools/arith.py checkup --age 30 --sex male --scr-umol 88 --tc 5.4 --ldl 3.1 --hdl 1.1 --tg 2.4 --ast 28 --alt 48 --plt 230 --json
```

![用 tools/arith.py JSON 管道搭建季度健康监控与趋势复盘](assets/18-health-arithmetic-and-calculator/fig-08.svg)

## 第 6 章 · Runbook：用 `tools/arith.py` 搭建个人健康算术运维例行检查

- [ ] **验证本地工具与单测零漂移**：在仓库根目录运行 `python3 -m unittest discover -s tools`，确认 `test_arith.py` 与 `test_check_book.py` 全部通过（0 FAIL），保证计算器与全书 01–16 章口径逐位一致。
- [ ] **建立季度 BMR 与腰高比基线**：每季度初测空腹体重与脐平腰围，运行 `python3 tools/arith.py bmr --weight <W> --height <H> --age <A> --sex <male|female> --waist <C> --pal <PAL>`，核对 WHtR < 0.5 且减脂摄入不低于 BMR。
- [ ] **校准高频主食与饮品的 GL 与游离糖配额**：对常点外食运行 `python3 tools/arith.py gl --gi <GI> --carb <G> --weight <W> --kcal <E>`，避开单餐 GL > 20，保证蛋白 1.2–1.6 g/kg、游离糖 < 10%。
- [ ] **用周预算均值回归消化社交聚餐**：每周日运行 `python3 tools/arith.py budget --target <T> --days d1..d7`；聚餐次日增重 1–2 kg 时拆解糖原与高钠水重，不报复绝食。
- [ ] **核查外卖隐形钠与脂肪肝里程碑**：抽查工作日三餐钠含量并运行 `python3 tools/arith.py metabolic --sodium-mg <NA>`，把折算食盐压向 WHO < 5 g/d；伴脂肪肝者设定 −5%/−7%/−10% 周计划。
- [ ] **锁定个人咖啡因截止时钟**：运行 `python3 tools/arith.py caffeine --dose HH:MM:MG ... --bedtime <HH:MM>`，把睡前残余压至 < 50 mg（入睡慢者改 `--half-life 7.0` 复测）。
- [ ] **每月复核社会时差与睡眠效率**：汇总两周睡眠日志运行 `python3 tools/arith.py sleep`，把 SE 维持在 ≥ 85%、社会时差 $`\Delta\text{MS}`$ 压在 < 1.0 h。
- [ ] **按年龄校准有氧 Zone 2 心率区**：每年生日或静息心率变化 ≥ 5 bpm 时运行 `python3 tools/arith.py hr --age <A> --hr-rest <R> --weight <W> --table`，更新穿戴设备区间。
- [ ] **换工位前先算人体工学尺寸**：运行 `python3 tools/arith.py ergo --height <H> --neck-angle <DEG>`，据此设定升降桌坐/站记忆高度与显示器顶边高度。
- [ ] **核算通勤与办公耳机周声压剂量**：按手机音量周统计运行 `python3 tools/arith.py noise --segment <DBA:H> ...`，确保 NIOSH 日剂量与 WHO 周剂量均 < 100%。
- [ ] **追踪 30 天 HRV 滚动基线并按色降载**：每月运行 `python3 tools/arith.py hrv --baseline ... --today <MS> --rhr <BPM> --rhr-mean <BASE>`，YELLOW 缩减晚间负荷，RED 立即降载保睡。
- [ ] **季度心理自筛与年度体检交叉核验**：高压收尾运行 `python3 tools/arith.py screen`（≥ 10 分预约精神科，第 9 题 ≥ 1 立即拨打 12356 / 120）；体检出报告后运行 `python3 tools/arith.py checkup --json` 留存纵向基线。

## 延伸阅读

- **全书第一篇索引卷**：[HLT-17｜索引｜全书自查清单、13 类外食红绿灯总表与体检分诊手册](./17-health-checklists-and-dining-reference.md)——把本篇算出的热量、钠盐、咖啡因与体检阈值落到具体餐桌点菜与分级就医行动清单。
- **各域底层生理机制溯源**：能量代谢见 [HLT-01](./01-metabolism-and-energy-budget.md) 与 [HLT-02](./02-macronutrients-and-glycemic-control.md)；作息药代见 [HLT-06](./06-caffeine-alcohol-and-sleep-hygiene.md) 与 [HLT-07](./07-oncall-shift-and-circadian-recovery.md)；心肺与工学见 [HLT-08](./08-aerobic-fitness-and-zone2-vo2max.md)、[HLT-11](./11-ergonomics-and-workstation-engineering.md) 与 [HLT-12](./12-vision-hearing-and-cognitive-energy.md)；心理与体检见 [HLT-14](./14-stress-physiology-and-burnout-prevention.md)、[HLT-15](./15-mental-health-screening-and-help-seeking.md) 与 [HLT-16](./16-annual-checkup-decoding-and-biomarkers.md)。
- **兄弟书稿对照**：想进一步理解指数衰减、贝叶斯阳性预测值（PPV/NPV）与非线性动态方程的数学底座，可参阅 [程序员的数学思维](https://zyaochen.github.io/programmer-math-thinking/)；涉及团队级 On-Call 轮值容量、告警信噪比与 SLO 预算治理，可参阅 [SRE-RunBook](https://zyaochen.github.io/sre-runbook/)。

## 参考文献

[1] Mifflin MD, St Jeor ST, Hill LA, et al. A new predictive equation for resting energy expenditure in healthy individuals (1990) [https://doi.org/10.1093/ajcn/51.2.241](https://doi.org/10.1093/ajcn/51.2.241)

[2] Roza AM, Shizgal HM. The Harris Benedict equation reevaluated: resting energy requirements and the body cell mass (1984) [https://doi.org/10.1093/ajcn/40.1.168](https://doi.org/10.1093/ajcn/40.1.168)

[3] Cunningham JJ. Body composition as a determinant of energy expenditure: a synthetic review and a proposed general prediction equation (1991) [https://doi.org/10.1093/ajcn/54.6.963](https://doi.org/10.1093/ajcn/54.6.963)

[4] Hall KD, Sacks G, Chandramohan D, et al. Quantification of the effect of energy imbalance on bodyweight (2011) [https://pmc.ncbi.nlm.nih.gov/articles/PMC3880593/](https://pmc.ncbi.nlm.nih.gov/articles/PMC3880593/)

[5] Atkinson FS, Foster-Powell K, Brand-Miller JC. International tables of glycemic index and glycemic load values: 2008 (2008) [https://pmc.ncbi.nlm.nih.gov/articles/PMC2584181/](https://pmc.ncbi.nlm.nih.gov/articles/PMC2584181/)

[6] Westerterp KR. Diet induced thermogenesis (2004) [https://pmc.ncbi.nlm.nih.gov/articles/PMC524030/](https://pmc.ncbi.nlm.nih.gov/articles/PMC524030/)

[7] Traversy G, Chaput JP. Alcohol consumption and obesity: an update (2015) [https://pmc.ncbi.nlm.nih.gov/articles/PMC4338356/](https://pmc.ncbi.nlm.nih.gov/articles/PMC4338356/)

[8] Racette SB, Weiss EP, Schechtman KB, et al. Influence of weekend lifestyle patterns on body weight (2008) [https://pmc.ncbi.nlm.nih.gov/articles/PMC3740215/](https://pmc.ncbi.nlm.nih.gov/articles/PMC3740215/)

[9] EASL-EASD-EASO. Clinical Practice Guidelines on the management of metabolic dysfunction-associated steatotic liver disease (MASLD) (2024) [https://pmc.ncbi.nlm.nih.gov/articles/PMC11519095/](https://pmc.ncbi.nlm.nih.gov/articles/PMC11519095/)

[10] World Health Organization. Sodium reduction fact sheet (2026) [https://www.who.int/news-room/fact-sheets/detail/sodium-reduction](https://www.who.int/news-room/fact-sheets/detail/sodium-reduction)

[11] Institute of Medicine (US) Committee on Military Nutrition Research. Pharmacology of Caffeine — Caffeine for the Sustainment of Mental Task Performance (2001) [https://www.ncbi.nlm.nih.gov/books/NBK223808/](https://www.ncbi.nlm.nih.gov/books/NBK223808/)

[12] Edinger JD, Arnedt JT, Bertisch SM, et al. Behavioral and psychological treatments for chronic insomnia disorder in adults: an AASM clinical practice guideline (2021) [https://pmc.ncbi.nlm.nih.gov/articles/PMC7853203/](https://pmc.ncbi.nlm.nih.gov/articles/PMC7853203/)

[13] Roenneberg T, Allebrandt KV, Merrow M, Vetter C. Social jetlag and obesity (2012) [https://doi.org/10.1016/j.cub.2012.03.038](https://doi.org/10.1016/j.cub.2012.03.038)

[14] Eastman CI, Burgess HJ. How to travel the world without jet lag (2009) [https://pmc.ncbi.nlm.nih.gov/articles/PMC2829880/](https://pmc.ncbi.nlm.nih.gov/articles/PMC2829880/)

[15] Mandsager K, Harb S, Cremer P, et al. Association of cardiorespiratory fitness with long-term mortality among adults undergoing exercise treadmill testing (2018) [https://pmc.ncbi.nlm.nih.gov/articles/PMC6324439/](https://pmc.ncbi.nlm.nih.gov/articles/PMC6324439/)

[16] Tanaka H, Monahan KD, Seals DR. Age-predicted maximal heart rate revisited (2001) [https://doi.org/10.1016/s0735-1097%2800%2901054-8](https://doi.org/10.1016/s0735-1097%2800%2901054-8)

[17] Herrmann SD, Willis EA, Ainsworth BE, et al. 2024 Adult Compendium of Physical Activities: a third update of the energy costs of human activities (2024) [https://pmc.ncbi.nlm.nih.gov/articles/PMC10818145/](https://pmc.ncbi.nlm.nih.gov/articles/PMC10818145/)

[18] Canadian Centre for Occupational Health and Safety (CCOHS). Office Ergonomics — Positioning the Monitor (2024) [https://www.ccohs.ca/oshanswers/ergonomics/office/monitor_positioning.html](https://www.ccohs.ca/oshanswers/ergonomics/office/monitor_positioning.html)

[19] World Health Organization & International Telecommunication Union. Safe listening devices and systems: a WHO-ITU standard (ITU-T H.870) (2019) [https://www.who.int/publications/i/item/9789241515276](https://www.who.int/publications/i/item/9789241515276)

[20] Themann CL, Masterson EA, Peterson JS, Murphy WJ. Preventing Occupational Hearing Loss: 50 Years of Research and Recommendations from the National Institute for Occupational Safety and Health (2023) [https://pmc.ncbi.nlm.nih.gov/articles/PMC10562059/](https://pmc.ncbi.nlm.nih.gov/articles/PMC10562059/)

[21] Buchheit M. Monitoring training status with HR measures: do all roads lead to Rome? (2014) [https://pmc.ncbi.nlm.nih.gov/articles/PMC3936188/](https://pmc.ncbi.nlm.nih.gov/articles/PMC3936188/)

[22] Altini M, Plews D. What is behind changes in resting heart rate and heart rate variability? A large-scale analysis of longitudinal measurements acquired in free-living (2021) [https://pmc.ncbi.nlm.nih.gov/articles/PMC8659706/](https://pmc.ncbi.nlm.nih.gov/articles/PMC8659706/)

[23] Kroenke K, Spitzer RL, Williams JBW. The PHQ-9: validity of a brief depression severity measure (2001) [https://pmc.ncbi.nlm.nih.gov/articles/PMC1495268/](https://pmc.ncbi.nlm.nih.gov/articles/PMC1495268/)

[24] Simon GE, Rutter CM, Peterson D, et al. Does response on the PHQ-9 Depression Questionnaire predict subsequent suicide attempt or suicide death? (2013) [https://pmc.ncbi.nlm.nih.gov/articles/PMC4086215/](https://pmc.ncbi.nlm.nih.gov/articles/PMC4086215/)

[25] 国家卫生健康委. 关于应用“12356”全国统一心理援助热线电话号码的通知（国卫医政函〔2024〕259号） (2024) [https://www.gov.cn/zhengce/zhengceku/202412/content_6994470.htm](https://www.gov.cn/zhengce/zhengceku/202412/content_6994470.htm)

[26] Li JJ, Zhao SP, Zhao D, et al. 2023 Chinese guideline for lipid management. Front Pharmacol (2023) [https://pmc.ncbi.nlm.nih.gov/articles/PMC10498001/](https://pmc.ncbi.nlm.nih.gov/articles/PMC10498001/)

[27] Inker LA, Eneanya ND, Coresh J, et al. New creatinine- and cystatin C-based equations to estimate GFR without race (2021) [https://pmc.ncbi.nlm.nih.gov/articles/PMC8822996/](https://pmc.ncbi.nlm.nih.gov/articles/PMC8822996/)

[28] Rinella ME, Neuschwander-Tetri BA, Siddiqui MS, et al. AASLD Practice Guidance on the clinical assessment and management of nonalcoholic fatty liver disease (2023) [https://pmc.ncbi.nlm.nih.gov/articles/PMC10735173/](https://pmc.ncbi.nlm.nih.gov/articles/PMC10735173/)

[29] Mahmoud NF, Hassan KA, Abdelmajeed SF, et al. The relationship between forward head posture and neck pain: a systematic review and meta-analysis (2019) [https://pmc.ncbi.nlm.nih.gov/articles/PMC6942109/](https://pmc.ncbi.nlm.nih.gov/articles/PMC6942109/)

[30] O'Connor EA, Henninger ML, Perdue LA, et al. Anxiety Screening: Evidence Report and Systematic Review for the US Preventive Services Task Force (2023) [https://pmc.ncbi.nlm.nih.gov/articles/PMC13502369/](https://pmc.ncbi.nlm.nih.gov/articles/PMC13502369/)

---

上一篇：[HLT-17｜索引｜全书自查清单、13 类外食红绿灯总表与体检分诊手册](./17-health-checklists-and-dining-reference.md) · [目录](./README.md)

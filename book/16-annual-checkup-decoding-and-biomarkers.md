# HLT-16｜心理与体检｜年度体检解读：生化面板、假警报排查与分龄加项

> **一句话**：年度体检不是一年看一次、没箭头就塞进抽屉的及格条，而是连续 3–5 年的趋势观测；把纵向斜率、血脂与肾功派生项、结节分级标准、分龄高性价比加项以及检前 72 小时防干扰串起来，才能尽早揪出真风险，又不被假警报吓到。
>
> 数据核对于 2026 年 12 月，属循证健康科普与个人健康参考，不替代执业医师的个体诊疗。

## 导读

- **看 3–5 年纵向斜率，别只盯单次有没有红箭头**：空腹血糖还在正常高值内逐年爬坡时，糖尿病风险其实已开始抬升。
- **生化面板要加看 HbA1c、non-HDL-C、残粒胆固醇与 Lp(a)**：常规血脂 LDL 正常时，用免费减法算出的 non-HDL-C 或残粒胆固醇仍可能已越界；成年人一生建议测一次 Lp(a)。
- **健身人群的肝酶和肌酐升高先排干扰**：大重量举重可让转氨酶连升 7 天；肌酸或高肌量致肌酐略高时，加测胱抑素 C 与尿微量白蛋白比值即可分清真假肾损。
- **预算花在分龄硬核早筛，避开无指征肿瘤标志物大礼包**：无症状 CA 19-9 普筛阳性预测值仅 0.9%；把钱投给幽门螺杆菌、乙肝三项、高度近视眼底 OCT、女性宫颈筛查及 40–45 岁后无痛胃肠镜更划算。

![三年纵向曲线比单次未见箭头更早暴露代谢漂移](assets/16-annual-checkup-decoding-and-biomarkers/fig-01.svg)

## 第 1 章 · 把年度体检做成时序监控，并解码血糖与血脂进阶面板

运维线上服务时，工程师从不会只看某台机器此刻的磁盘占用是否低于 90% 就宣告安全——一台磁盘占用三年间从 45% → 62% → 79% 线性攀升的节点，尽管从未触发过 90% 的告警红线，却已清晰预示着数月后的容量耗尽。

年度体检面临完全相同的可观测性困境：体检机构的检验单只用静态参考上限（上下箭头）做单点阈值告警，绝大多数代谢退化在跨过诊断红线前，早已在「正常区间内部」连续漂移了三到五年。

### 1.1 为什么 3–5 年纵向斜率比单次「未见箭头」更有预警价值

检验医学中的「参考区间（Reference Interval）」通常由一群表观健康人群检测值的第 2.5 百分位至第 97.5 百分位统计得出。它回答的是「你在当前人群分布里算不算离群值」，却无法回答「你的个体稳态是不是正在变差」。

两个结构性原因让单次快照对程序员尤其容易失灵：

1. **个体基线窗口远窄于人群参考区间**：以空腹血糖、甘油三酯或尿酸为例，每个人年轻健康时的个人稳态波动带很窄。
   - 一个 28 岁时空腹血糖常年稳在 4.6–4.8 mmol/L 的工程师，如果到 32 岁升至 5.8 mmol/L，虽然在采用 6.1 mmol/L 上限的国内化验单上依然干干净净没有箭头，个人升幅却已超过 20%，背后往往同步伴随着内脏脂肪堆积、腰高比（WHtR）越过 0.50 与骨骼肌胰岛素敏感性下降（机制详见 [HLT-01](./01-metabolism-and-energy-budget.md) 与 [HLT-04](./04-metabolic-risks-fatty-liver-and-uric-acid.md)）。
2. **代谢指标在正常区间内的风险是连续曲线而非阶跃函数**：Tirosh 等人在《The New England Journal of Medicine》（2005）发表的大型队列追踪了 13,163 名 26–45 岁、基线空腹血糖全部小于 5.55 mmol/L（100 mg/dL）的年轻健康男性，在 74,309 人年随访中记录了 208 例新发 2 型糖尿病 [[3]](https://pubmed.ncbi.nlm.nih.gov/16207847/)。
   - 多因素校正年龄、家族史、BMI、运动、吸烟与甘油三酯后，空腹血糖一跨过 4.83 mmol/L（87 mg/dL），糖尿病发病风险便相对最低五分位（< 4.50 mmol/L）呈显著递进趋势（P < 0.001）；而当「看似正常」的空腹血糖 5.05–5.50 mmol/L（91–99 mg/dL）叠加上甘油三酯 ≥ 1.69 mmol/L（150 mg/dL）时，糖尿病风险比陡增至 8.23（95% CI 3.6–19.0），叠加 BMI ≥ 30 时风险比达 8.29（95% CI 3.8–17.8）[[3]](https://pubmed.ncbi.nlm.nih.gov/16207847/)。

因此，读懂体检报告的第一步动作，就是把过去 3–5 年的 PDF 报告抽出核心字段（体重、腰围、血压、空腹血糖、HbA1c、TC、LDL-C、HDL-C、TG、non-HDL-C、ALT、GGT、肌酐、eGFR、尿酸、血红蛋白与甲状腺/腹部超声结论）录入同一张电子表格。

尽量保持在同一季节、相近检验机构和一致的空腹状态下采样，只要发现同一指标连续 3 年同向单调爬坡，哪怕尚未标红，也已足够触发饮食、步数与抗阻训练调参。

### 1.2 血糖面板解码：空腹血糖双口径与不可漏查的 HbA1c

常规企事业单位基础体检套餐里，血糖模块往往只有孤零零的一行「空腹静脉血浆葡萄糖（FPG）」。要避免漏检早期胰岛素抵抗，需要同时理清两套国际切点口径和糖化血红蛋白（HbA1c）的互补作用。按本书统一单位换算，血糖 $`1\ \text{mmol/L} = 18.02\ \text{mg/dL}`$。

- **空腹血糖（FPG）的两套切点为何不同**：世界卫生组织（WHO）与中国现行临床指南将空腹血糖受损（IFG）划定在 6.1–6.9 mmol/L（110–125 mg/dL），糖尿病诊断切点为 ≥ 7.0 mmol/L（≥ 126 mg/dL）[[2]](https://pmc.ncbi.nlm.nih.gov/articles/PMC4360422/)；而美国糖尿病协会（ADA 2025 诊疗标准）早在 2003 年起便将 IFG 下限收严至 5.6–6.9 mmol/L（100–125 mg/dL），糖尿病切点同样为 ≥ 7.0 mmol/L [[1]](https://pmc.ncbi.nlm.nih.gov/articles/PMC11635041/)。
  - 国内体检单大多沿用 6.1 mmol/L 作为标红上限，这就制造出一个 5.6–6.0 mmol/L 的「静默灰色带」：报告上没有任何异常提示，但按照 ADA 标准与前文 Tirosh 队列，该区间人群的代谢预警灯其实已经亮起。
- **为什么常规体检容易漏掉早期高血糖：餐后峰值先于空腹抬升**：在 2 型糖尿病演进的早期阶段，许多长期吃精白米面外卖、含糖奶茶又久坐的程序员，夜间肝脏基础糖输出尚能被代偿性高胰岛素压住，所以次日清晨空腹血糖还能维持在 5.2–5.8 mmol/L；可一旦吃下高血糖负荷（GL）午餐，餐后 1–2 小时血糖就会冲上 8.5–10.5 mmol/L（糖耐量受损 IGT 界值为 75 g OGTT 2 小时血糖 7.8–11.0 mmol/L）[[1]](https://pmc.ncbi.nlm.nih.gov/articles/PMC11635041/) [[2]](https://pmc.ncbi.nlm.nih.gov/articles/PMC4360422/)。
- **糖化血红蛋白（HbA1c）补齐时间积分盲区**：血液中的葡萄糖会以非酶促方式缓慢结合到红细胞血红蛋白上，由于红细胞寿命约 120 天，HbA1c 相当于过去 2–3 个月全天血糖（含空腹与餐后波动）的「平滑积分均值」，且抽血前不需要严格空腹，不易被前一天偶然吃得清淡所「作弊」掩盖。
  - 依据 ADA 2025 标准（采用 NGSP 认证/DCCT 标准化方法）：HbA1c < 5.7% 为正常，5.7%–6.4%（39–47 mmol/mol）界定为糖尿病前期，≥ 6.5%（≥ 48 mmol/mol）达到糖尿病诊断切点（无明显高血糖症状时需另日复测或另一项检测确认）[[1]](https://pmc.ncbi.nlm.nih.gov/articles/PMC11635041/)。
  - 需留意一种罕见干扰：若存在明显贫血、近期失血、血红蛋白病或红细胞寿命改变，HbA1c 读数可能失真，此时需结合 FPG 与 75 g 口服糖耐量试验（OGTT）由内分泌科判读 [[1]](https://pmc.ncbi.nlm.nih.gov/articles/PMC11635041/)。

| 血糖观测项 | 正常参考 | 糖尿病前期 / 中间高血糖 | 糖尿病诊断切点 | 程序员自查核心提示 |
|---|---|---|---|---|
| 空腹血糖 FPG（WHO / 中国口径）[[2]](https://pmc.ncbi.nlm.nih.gov/articles/PMC4360422/) | < 6.1 mmol/L（< 110 mg/dL） | 6.1–6.9 mmol/L（IFG） | ≥ 7.0 mmol/L（≥ 126 mg/dL） | 国内化验单常见标红上限，但 5.6–6.0 已宜警惕 |
| 空腹血糖 FPG（ADA 2025 口径）[[1]](https://pmc.ncbi.nlm.nih.gov/articles/PMC11635041/) | < 5.6 mmol/L（< 100 mg/dL） | 5.6–6.9 mmol/L（IFG） | ≥ 7.0 mmol/L（≥ 126 mg/dL） | 更早捕捉胰岛素抵抗爬坡，适合做个人警戒线 |
| 糖化血红蛋白 HbA1c [[1]](https://pmc.ncbi.nlm.nih.gov/articles/PMC11635041/) | < 5.7% | 5.7%–6.4%（39–47 mmol/mol） | ≥ 6.5%（≥ 48 mmol/mol） | 反映 2–3 个月均值，30 岁起或超重/有家族史建议必加 |
| 75 g OGTT 餐后 2 小时血糖 [[1]](https://pmc.ncbi.nlm.nih.gov/articles/PMC11635041/) | < 7.8 mmol/L（< 140 mg/dL） | 7.8–11.0 mmol/L（IGT） | ≥ 11.1 mmol/L（≥ 200 mg/dL） | 非体检常规项，用于 FPG/HbA1c 临界异常时的医院确诊 |

### 1.3 血脂进阶面板：穿透 LDL-C，看懂 non-HDL-C、残粒胆固醇、ApoB 与 Lp(a)

打开常规血脂四项（总胆固醇 TC、低密度脂蛋白胆固醇 LDL-C、高密度脂蛋白胆固醇 HDL-C、甘油三酯 TG），大多数人只扫一眼 LDL-C 有没有超标。

但在肥胖、腹型脂肪堆积、高甘油三酯与早期胰岛素抵抗普遍存在的程序员群体里，单盯 LDL-C 会漏掉很大一部分正在往动脉内膜里钻的致病脂蛋白颗粒。按统一单位换算，胆固醇 $`1\ \text{mmol/L} = 38.67\ \text{mg/dL}`$，甘油三酯 $`1\ \text{mmol/L} = 88.57\ \text{mg/dL}`$。

首先锚定《中国血脂管理指南（2023）》给出的一般低危成人血脂参考分层（请注意：一旦存在高血压、糖尿病、吸烟、慢性肾病或已有动脉粥样硬化性心血管病 ASCVD，目标值会按风险分层显著收紧，不能直接套用化验单上的普通人参考上限）[[4]](https://pmc.ncbi.nlm.nih.gov/articles/PMC10498001/)：

- **常规合适水平**：TC < 5.2 mmol/L、LDL-C < 3.4 mmol/L（理想水平 < 2.6 mmol/L）、TG < 1.7 mmol/L、HDL-C ≥ 1.0 mmol/L（< 1.0 mmol/L 判为降低）[[4]](https://pmc.ncbi.nlm.nih.gov/articles/PMC10498001/)。
- **免费可算的第一进阶项——非高密度脂蛋白胆固醇（non-HDL-C）**：计算只需一步减法：

$$
\text{non-HDL-C} = \text{TC} - \text{HDL-C}
$$

总胆固醇减去具有逆向转运保护作用的 HDL-C，剩下的正是血液中全部含载脂蛋白 B（ApoB）的致动脉粥样硬化脂蛋白（包括 LDL、极低密度脂蛋白 VLDL、中密度脂蛋白 IDL、残粒与 Lp(a)）所携带的胆固醇总和。

《中国血脂管理指南（2023）》将 LDL-C 定为首要干预靶点，同时明确将 non-HDL-C 定为次要靶点，给出一般合适界值 < 4.1 mmol/L（理想 < 3.4 mmol/L，边缘升高 4.1–4.9，升高 ≥ 4.9 mmol/L）[[4]](https://pmc.ncbi.nlm.nih.gov/articles/PMC10498001/)。

- **免费可算的第二进阶项——残粒胆固醇（Remnant Cholesterol）**：在拿到标准四项后，再做一次减法就能提取出富含甘油三酯脂蛋白的残粒胆固醇负荷：

$$
\text{Remnant-C} = \text{TC} - \text{LDL-C} - \text{HDL-C}
$$

Castañer 等人在《Journal of the American College of Cardiology》（2020）分析了高危一级预防队列 PREDIMED（6,901 名受试者，中位随访 4.8 年，263 例主要不良心血管事件 MACE），发现多因素校正后，甘油三酯（每增 0.11 mmol/L HR = 1.04，P < 0.001）、non-HDL-C（每增 0.26 mmol/L HR = 1.05，P = 0.026）与残粒胆固醇（每增 0.26 mmol/L HR = 1.21，95% CI 1.10–1.33，P < 0.001）均独立预测心血管事件；更关键的是，残粒胆固醇 ≥ 0.78 mmol/L（≥ 30 mg/dL）即可识别出更高心血管风险人群，哪怕这些人的 LDL-C 已经控制在 ≤ 2.59 mmol/L（≤ 100 mg/dL）的达标水平 [[6]](https://pubmed.ncbi.nlm.nih.gov/33272365/)。

拿本章算例来说，一张「TC 5.4、LDL-C 3.1、HDL-C 1.1、TG 2.4 mmol/L」的典型程序员化验单，LDL-C 还没触碰 3.4 mmol/L 的标红线，可一算派生项就会发现：non-HDL-C 已达 4.3 mmol/L（166.3 mg/dL，超 4.1 上限），残粒胆固醇高达 1.2 mmol/L（46.4 mg/dL，远超 0.78 mmol/L 高危分界），说明血液里堆积着大量由精制碳水、果糖饮品、酒精和内脏脂肪驱动的致病残粒颗粒（对应饮食干预见 [HLT-04](./04-metabolic-risks-fatty-liver-and-uric-acid.md)）。

- **载脂蛋白 B（ApoB）**：每一颗致动脉粥样硬化颗粒（无论是大而疏松的 LDL 还是小而致密的 sdLDL、VLDL 或 Lp(a)）表面都恰好嵌着 1 分子 ApoB-100，因此直接测 ApoB 相当于「按颗粒数清点炮弹总量」，而非只秤「总火药重量」。
  - 对高甘油三酯、糖尿病、中心性肥胖或 LDL-C 偏低但家族史阳性的高危人群，加测 ApoB 能显著提高风险分层精度 [[4]](https://pmc.ncbi.nlm.nih.gov/articles/PMC10498001/)。
- **一生至少测一次的「遗传隐形地雷」——脂蛋白(a)（Lp(a)）**：Lp(a) 是一种在 LDL 样颗粒上额外共价挂接载脂蛋白(a) 的特殊脂蛋白，其血浆浓度超过八成以上由 LPA 基因多态性决定，饮食与运动几乎很难将其大幅压低。
  - 2022 年欧洲动脉粥样硬化学会（EAS）共识声明基于数十万人群流行病学与孟德尔随机化遗传学证据指出，Lp(a) 升高是动脉粥样硬化性心血管病（ASCVD）和主动脉瓣狭窄的独立因果危险因素，即便在 LDL-C 很低的人群中风险依然连续存在；共识明确建议每位成年人一生至少检测一次 Lp(a)，给出 < 30 mg/dL（< 75 nmol/L）作为风险排除切点、30–50 mg/dL（75–125 nmol/L）为灰区、≥ 50 mg/dL（≥ 125 nmol/L）作为高危纳入切点 [[5]](https://pmc.ncbi.nlm.nih.gov/articles/PMC9639807/)（《中国血脂管理指南（2023）》沿用 300 mg/L 即 30 mg/dL 作为风险升高切点 [[4]](https://pmc.ncbi.nlm.nih.gov/articles/PMC10498001/)）。
  - 因为 Lp(a) 终生相对稳定，30 岁左右花几十元测一次存入健康档案即可；若不幸发现天生偏高，应对逻辑并不是焦虑无药可用，而是立刻把可调节风险因子（LDL-C、血压、血糖、吸烟、腰围与有氧心肺适能）管理得比普通人更严苛，并在专科医生指导下制定个体化一级预防策略 [[5]](https://pmc.ncbi.nlm.nih.gov/articles/PMC9639807/)。

![读懂核心生化面板要穿透参考上限看进阶派生项](assets/16-annual-checkup-decoding-and-biomarkers/fig-02.svg)

## 第 2 章 · 肝肾功与尿酸排雷：训练肌酸假升高、Gilbert 综合征与 CKD-EPI 2021

如果说血糖和血脂里藏着「没标红却已漂移」的漏报，那么肝肾功能化验单里最常困扰健身与加班程序员的恰恰是另一面——「标了红箭头，吓得立刻停蛋白粉或乱买护肝片，结果复查才发现是采样假阳性」。把生理机制拆透，就能稳稳接住这些告警。

### 2.1 ALT/AST 运动性假升高与良性 Gilbert 综合征

肝功能面板里最常见的几个字母是丙氨酸氨基转移酶（ALT）、天冬氨酸氨基转移酶（AST）、γ-谷氨酰转移酶（GGT）、碱性磷酸酶（ALP）以及总/直接/间接胆红素。

许多程序员看到 ALT 或 AST 升到 60–120 U/L 就条件反射地联想「肝炎或肝硬化」，却忽略了这两个酶并不只存在于肝细胞里——骨骼肌细胞内同样富含 AST 和一定量 ALT。

瑞典学者 Pettersson 等人在《British Journal of Clinical Pharmacology》（2008）做过一项极具说服力的前瞻性人体试验：他们招募了 15 名年龄 18–45 岁、平时有中等运动习惯但不常举重的健康男性，安排进行 1 小时标准大重量力量训练，随后在训练后 7 天内多次采血并在第 10–12 天复查 [[9]](https://pmc.ncbi.nlm.nih.gov/articles/PMC2291230/)。结果清晰得像受控故障注入实验：

- **肌源性酶学同步大幅升高且长尾持续**：八项临床生化指标中，AST、ALT、乳酸脱氢酶（LD）、肌酸激酶（CK）与肌红蛋白这五项在举重后全部显著升高（P < 0.01），并且至少持续升高满 7 天，部分受试者转氨酶水平达到临床上足以被误判为「药物性肝损伤」的病理高度 [[9]](https://pmc.ncbi.nlm.nih.gov/articles/PMC2291230/)；
- **真正反映胆道与肝内酶诱导的指标纹丝不动**：在同一批受试者身上，GGT、ALP 与血清胆红素全程稳稳留在正常参考范围内 [[9]](https://pmc.ncbi.nlm.nih.gov/articles/PMC2291230/)。

这组对照为程序员提供了一套极实用的肝酶排雷口诀：如果你平时规律健身、体检前几天刚做完大重量深蹲硬拉或跑了半马，或者前几天刚好赶发版熬夜、聚餐饮酒，体检单上仅见 AST/ALT 轻中度升高（且 AST 常高于 ALT，或同步查 CK 明显升高），而 GGT、ALP、胆红素正常且无乏力黄疸恶心等症状，先不必恐慌，更不要私自去买成分复杂的所谓「保肝护肝保健品」（部分草药或不明成分补剂本身就会引发药物性肝损伤）。

标准做法是停止剧烈抗阻与长跑、彻底戒酒、保证规律睡眠 1–2 周后去正规医院门诊复查肝功（必要时同查 CK）。

若 2 周后指标干净回落，即证实为运动或应激引起的采样污染；若持续不降、或者合并 GGT 同步升高、脂肪肝、乙肝/丙肝史或正在服用处方药/中草药，则前往消化内科或肝病科系统排查病因。

另一种在年轻程序员体检单上极易引发误会的「常客」，是孤立性间接（未结合）胆红素轻度升高——总胆红素略超上限（常见 21–50 μmol/L），拆分后以间接胆红素为主，而 ALT、AST、GGT、ALP、血常规血红蛋白与腹部超声全部正常。

在排除溶血（网织红细胞正常、无贫血）与其他肝胆器质性疾病后，这大概率属于人群中十分常见的良性遗传变异——Gilbert 综合征 [[11]](https://pmc.ncbi.nlm.nih.gov/articles/PMC11866151/)。

De Silva 等人在《World Journal of Hepatology》（2025）的综述中系统梳理了 Gilbert 综合征的分子机制：它源于肝脏胆红素尿苷二磷酸葡萄糖醛酸转移酶基因（UGT1A1）的多态性突变——欧裔人群以启动子区 UGT1A1*28（TA7 重复）为主，而东亚人群中外显子 1 的错义突变 UGT1A1*6（Gly71Arg）十分常见——导致肝脏把脂溶性未结合胆红素转化为水溶性结合胆红素的酶活性下调，却不引起肝细胞坏死、肝纤维化或肝功能衰竭 [[11]](https://pmc.ncbi.nlm.nih.gov/articles/PMC11866151/)。

长时间空腹、脱水、熬夜劳累或发热感染都会显著放大 Gilbert 综合征携带者的未结合胆红素水平，恰好撞上体检早晨空腹 12 小时加前晚没睡好，于是每年体检单总固定亮出一两个向上箭头。

该状态属良性体质，无需药物治疗，只需在未来使用经 UGT1A1 代谢或抑制该酶的特定处方药（如伊立替康）时主动告知医生即可 [[11]](https://pmc.ncbi.nlm.nih.gov/articles/PMC11866151/)。

### 2.2 CKD-EPI 2021 无种族 eGFR 公式、健身肌酸假升高与胱抑素 C 鉴别

再看肾功能面板。常规体检一般只给血清肌酐（Scr）、尿素氮（BUN）和尿酸，连估算肾小球滤过率（eGFR）有时都要自己算。

而不少常年练力量、肌肉量明显高于久坐均值、或按 [HLT-09](./09-strength-training-and-minimal-effective-dose.md) 每日服用 3–5 g 一水肌酸的程序员，会遇到一个令人心头一紧的结果：血清肌酐爬到 105–120 μmol/L，紧贴甚至越过男性常见上限（~104–110 μmol/L），一算纯肌酐 eGFR 甚至掉到 70–75 mL/min/1.73m²，看起来像「肾功能减退到 G2 期」。

要拆清真假，先看当前全球肾脏病学界统一推荐的标准公式——Inker 等人在《The New England Journal of Medicine》（2021）发布、并获 KDIGO 2024 慢性肾脏病（CKD）指南全面采纳的 CKD-EPI 2021 无种族公式 [[7]](https://pmc.ncbi.nlm.nih.gov/articles/PMC8822996/) [[8]](https://doi.org/10.1016/j.kint.2023.10.016)。

由于国内化验单肌酐单位常用 μmol/L，代入公式前需先换算为传统单位 mg/dL：$`\text{Scr}_{\text{mg/dL}} = \text{Scr}_{\mu\text{mol/L}} / 88.4`$。

1. **纯肌酐无种族公式（`eGFRcr`）**：

$$
\text{eGFR}_{\text{cr}} = 142 \times \min\!\left(\frac{\text{Scr}}{\kappa},\, 1\right)^{\alpha} \times \max\!\left(\frac{\text{Scr}}{\kappa},\, 1\right)^{-1.200} \times 0.9938^{\text{Age}} \times (1.012\text{ 若为女性})
$$

其中女性取 $`\kappa = 0.7`$、$`\alpha = -0.241`$，男性取 $`\kappa = 0.9`$、$`\alpha = -0.302`$，输出单位为 $`\text{mL/min/1.73m}^2`$ [[7]](https://pmc.ncbi.nlm.nih.gov/articles/PMC8822996/)。

为什么单靠肌酐会误杀健身程序员？因为肌酐核心上是骨骼肌内磷酸肌酸与肌酸每天按固定比例（约 2%）发生非酶促自发降解的副产物。总骨骼肌质量越大、日常外源性补充肌酸、或者采血前刚吃过大量熟肉/刚经历剧烈训练，血液里的肌酐生成通量就会自然高于同龄久坐人群。

Naeini 等人（2025，《BMC Nephrology》）汇总 21 项临床研究（12 项纳入肌酐荟萃分析）证实，补充肌酸会带来统计学显著的血清肌酐轻度上升（P = 0.03），但并不损害真实肾小球滤过率，且不引起胱抑素 C、实测 GFR、蛋白尿或微量白蛋白尿的异常改变 [[10]](https://pmc.ncbi.nlm.nih.gov/articles/PMC12590749/)。

2. **终极鉴别武器——胱抑素 C（Cystatin C）与联合无种族公式（`eGFRcr-cys`）**：胱抑素 C 由全身有核细胞以恒定速率生成，几乎不受骨骼肌质量、膳食蛋白或外源肌酸补充干扰。
   - Inker 等人（2021）在 12 项研究、4,050 名受试者的独立验证集中证实，同时纳入肌酐与胱抑素 C 的无种族联合公式比单用肌酐或单用胱抑素 C 更加精准 [[7]](https://pmc.ncbi.nlm.nih.gov/articles/PMC8822996/)：

$$
\text{eGFR}_{\text{cr-cys}} = 135 \times \min\!\left(\frac{\text{Scr}}{\kappa},\, 1\right)^{\alpha} \times \max\!\left(\frac{\text{Scr}}{\kappa},\, 1\right)^{-0.544} \times \min\!\left(\frac{\text{Scys}}{0.8},\, 1\right)^{-0.323} \times \max\!\left(\frac{\text{Scys}}{0.8},\, 1\right)^{-0.778} \times 0.9961^{\text{Age}} \times (0.963\text{ 若为女性})
$$

其中女性 $`\kappa = 0.7`$、$`\alpha = -0.219`$，男性 $`\kappa = 0.9`$、$`\alpha = -0.144`$，$`\text{Scys}`$ 为血清胱抑素 C（mg/L）[[7]](https://pmc.ncbi.nlm.nih.gov/articles/PMC8822996/)。

KDIGO 2024 指南明确建议：在纯肌酐 `eGFRcr` 容易失真的情境（如高肌肉量、健美或肌酸补充人群、或肌少症极端瘦弱人群），以及 eGFR 数值直接影响临床决策时，加测胱抑素 C 计算 `eGFRcr-cys`；同时，所有 CKD 风险评估均需实行「滤过率 + 尿白蛋白」双标联判——常规尿试纸只能抓到较重蛋白尿，合并高血压、糖尿病、高尿酸或肌酐临界偏高者，加查尿微量白蛋白/肌酐比（UACR，正常 A1 < 30 mg/g、中度升高 A2 30–300 mg/g、重度升高 A3 > 300 mg/g）才能在肾小球滤过膜早期渗漏时就捕获真损伤 [[8]](https://doi.org/10.1016/j.kint.2023.10.016)。

需一并留意，吸烟、明显炎症、甲状腺功能异常或糖皮质激素使用可能干扰胱抑素 C，结果解读仍需结合临床背景 [[8]](https://doi.org/10.1016/j.kint.2023.10.016)。

### 2.3 血尿酸的采血复核边界

血尿酸（SUA）的病理机制与饮食/药物干预已在 [HLT-04](./04-metabolic-risks-fatty-liver-and-uric-acid.md) 详述（按统一换算系数 $`1\ \text{mg/dL} = 59.48\ \mu\text{mol/L}`$，非同日两次空腹高于 420 μmol/L 诊断为高尿酸血症）。

放在体检解码语境里，只需记住一条采样防误判原则：体检前一晚喝酒（乙醇代谢产乳酸竞争抑制肾小管尿酸排泄）、吃海鲜内脏大餐、高强度无氧训练或晨起脱水，都能把单次血尿酸临时推高 40–80 μmol/L；而痛风急性发作期由于炎症应激反而可能出现血尿酸一过性「假正常」。

因此，单次体检尿酸轻度越线时，先按标准状态间隔 2–4 周复测一次确认基线，再决定生活方式干预与专科评估节奏。

![肌酐与转氨酶升高先排除训练肌酸等采样假阳性](assets/16-annual-checkup-decoding-and-biomarkers/fig-03.svg)

## 第 3 章 · 超声、CT 与心电图「假警报 vs 真危险信号」

高分辨率超声与薄层螺旋 CT 普及之后，体检报告里几乎人手自带一两个「结节」「回声增强」或「心律不齐」的字眼。很多工程师习惯把「结节」直接等价于「癌前病变」，把「心动过缓」等价于「心脏快停了」，白白陷入数周的焦虑失眠。

其实放射学与心脏病学早已建立了极其严谨的风险分层标尺，核心思路只有一句话：看分级、看尺寸、看动态变化，而不看单个名词本身。

### 3.1 甲状腺结节：ACR TI-RADS 与中国 C-TIRADS 分级对照

高分辨率颈部超声在普通成年人中检出甲状腺结节的比例极高，但正如美国放射学会（ACR）TI-RADS 白皮书开篇指出的核心临床现实：绝大多数超声检出的甲状腺结节都是良性的，建立 TI-RADS 风险分层系统的根本目的，正是在避免大量不必要穿刺活检与过度手术的同时，精准筛出少数真正需要细针穿刺（FNA）或随访的结节 [[12]](https://doi.org/10.1016/j.jacr.2017.01.046)。

国内体检报告目前最常同时或择一标注两套体系：国际通用的 ACR TI-RADS（2017）[[12]](https://doi.org/10.1016/j.jacr.2017.01.046) 与中华医学会超声医学分会发布的中国 C-TIRADS（2020，基于实性、微钙化、纵横比 > 1 垂直位、极低回声、边缘模糊/不规则或腺外侵犯五项可疑特征计分，囊肿/彗星尾征减分）[[13]](https://pubmed.ncbi.nlm.nih.gov/32827126/)。拿到甲状腺超声报告，直接对照下表即可迅速定心：

| 风险层级 | ACR TI-RADS（2017）[[12]](https://doi.org/10.1016/j.jacr.2017.01.046) | 中国 C-TIRADS（2020）[[13]](https://pubmed.ncbi.nlm.nih.gov/32827126/) | 临床处理与程序员行动路径 |
|---|---|---|---|
| 良性 / 极低危 | TR1（良性，0 分）、TR2（不可疑，2 分）：不穿刺、无需随访 | 2 类（良性，0% 恶性）：无需穿刺；3 类（可能良性，< 2% 恶性）：不推荐常规穿刺 | 放心归档；3 类按医生建议每 1–2 年年度体检超声复查对比尺寸与形态即可 |
| 轻度可疑 | TR3（轻度可疑，3 分）：≥ 2.5 cm 建议 FNA；≥ 1.5 cm 定期随访（1、3、5 年） | 4A 类（低度可疑，2%–10%）：> 1.5 cm 建议 FNA；若为多发结节，或紧邻被膜/气管/喉返神经，放宽至 > 1.0 cm 即可考虑 FNA | 带原报告与图像至甲乳外科或内分泌科复核；未达穿刺尺寸者按医嘱 6–12 个月复查超声 |
| 中高度可疑 | TR4（4–6 分）：≥ 1.5 cm FNA、≥ 1.0 cm 随访；TR5（≥ 7 分）：≥ 1.0 cm FNA、≥ 0.5 cm 随访 | 4B 类（中度可疑，10%–50%）及以上（4C / 5 类）：≥ 1.0 cm 建议 FNA；紧邻关键结构 ≥ 0.5 cm 即可考虑 FNA | 及时前往三甲医院甲状腺专科/超声介入科评估细针穿刺（FNA）与颈部淋巴结状态，不拖延亦不盲目恐慌 |

需要特别提醒一点：不同体检中心超声医师对边缘、回声的主观判读可能相差半个等级。一旦遇到 4A 及以上分级，先挂三甲医院甲状腺专科或超声科做一次高年资医师复扫，比立刻在搜索引擎里吓自己有效十倍。

### 3.2 肺部微小结节：Fleischner 2017 指南的「6 mm 防恐慌线」

随着低剂量胸部 CT 普及，许多 30 多岁从不吸烟的程序员在报告里第一次见到「右肺下叶见 3 mm 实性微小结节」几个字，瞬间觉得天塌了。

其实，胸腔影像学界权威的 Fleischner Society 2017 偶发肺结节管理指南（适用于 ≥ 35 岁无已知恶性肿瘤及免疫健全成人的偶发结节）专门为此提高了常规随访门槛 [[14]](https://pubmed.ncbi.nlm.nih.gov/28240562/)：

- **实性孤立微小结节 < 6 mm（体积 < 100 mm³）**：大型肺癌筛查试验（如 NELSON）证实，即便是高危吸烟人群，< 6 mm 实性结节的平均恶性风险也低于 1%，在低危非吸烟人群中更低 [[14]](https://pubmed.ncbi.nlm.nih.gov/28240562/)。
  - 因此 Fleischner 2017 明确推荐：低危人群（无吸烟史、无家族史、无高危职业暴露）发现 < 6 mm 孤立或多发实性结节，无需常规 CT 随访；高危人群（如重度吸烟史、上叶位置或形态可疑）可选择在 12 个月复查一次低剂量 CT [[14]](https://pubmed.ncbi.nlm.nih.gov/28240562/)。
- **实性孤立结节 6–8 mm**：低危人群在 6–12 个月复查 CT，若稳定可考虑在 18–24 个月再复查一次；高危人群在 6–12 个月复查，并在 18–24 个月再复查 [[14]](https://pubmed.ncbi.nlm.nih.gov/28240562/)。
- **实性孤立结节 > 8 mm（或伴分叶、毛刺、胸膜牵拉、实性成分持续增大等真危险信号）**：需在 3 个月内复查薄层 CT、视风险行 PET-CT 或胸外科/呼吸科多学科评估活检 [[14]](https://pubmed.ncbi.nlm.nih.gov/28240562/)。
- **亚实性结节（纯磨玻璃 GGN 或部分实性结节）需单独看待**：纯磨玻璃结节 < 6 mm 同样通常无需常规随访，≥ 6 mm 则需在 6–12 个月确认是否持续存在（许多炎性磨玻璃灶会在 3 个月内自行吸收消散），持续存在者此后每 2 年随访至满 5 年；若为 ≥ 6 mm 的部分实性结节（磨玻璃中出现实性成分），恶性潜能高于纯磨玻璃，需在 3–6 个月短期复查确认，实性成分持续存在且 ≥ 6 mm 者属重点专科评估危险信号 [[14]](https://pubmed.ncbi.nlm.nih.gov/28240562/)。

给程序员一条实操建议：复查肺结节时，尽量在同一家医院的同一台 CT 机拷贝 DICOM 原始薄层影像交给胸外科或呼吸科医生前后叠图比对，避免因为不同机构层厚不同（如 5 mm 厚层 vs 1 mm 薄层）把同一个 4 mm 良性肉芽肿量成「一年长大了 1.5 mm」。

### 3.3 运动人群的窦性心动过缓与窦性心律不齐

坚持 [HLT-08](./08-aerobic-fitness-and-zone2-vo2max.md) 中 Zone 2 有氧训练（如每周跑 3–4 次或规律骑行游泳）的程序员，心电图报告常会印上「窦性心动过缓（心率 50–58 bpm）」甚至「窦性心律不齐」。很多人误以为心率低于 60 bpm 就等于心脏供血不足。

2017 年发表于《Journal of the American College of Cardiology》的《国际运动员心电图判读标准共识》（Sharma 等）把运动适应性心电改变与病理性异常划得一清二楚 [[15]](https://doi.org/10.1016/j.jacc.2017.01.015)：规律耐力训练会扩大左心室舒张末期容积、提高单次搏出量（Stroke Volume），同时增强迷走神经（副交感神经）张力，心脏用更少的跳动次数就能满足同样的静息心输出量。

因此，在无任何临床症状且无遗传性心脏病/心源性猝死家族史的常锻炼人群中，静息心率 ≥ 30 bpm 的窦性心动过缓以及随呼吸节律轻微起伏的窦性心律不齐，均属于正常的训练相关生理适应，不需要进一步检查或治疗 [[15]](https://doi.org/10.1016/j.jacc.2017.01.015)。

真正的危险信号在于「异常低值」或「症状绑定」：如果静息心率 < 30 bpm、伴 PR 间期 ≥ 400 ms 或高度房室传导阻滞，或者平时在非运动状态下出现反复头晕、黑矇、晕厥、运动时心率爬不上去（变时功能不全）或不明胸闷气促，那么哪怕平时有锻炼习惯，也需及时前往心内科做 24 小时动态心电图（Holter）与轻度运动负荷测试评估传导系统 [[15]](https://doi.org/10.1016/j.jacc.2017.01.015)。

### 3.4 脂肪肝普通 B 超的盲区与 FIB-4 / FibroScan 纤维化分层

腹部 B 超写着「脂肪肝（轻/中度）」在程序员群体里司空见惯，但美国肝病学会（AASLD 2023 实践指引）指出了普通灰阶 B 超的两大技术局限：第一，常规 B 超对轻度肝脂肪变性（尤其在合并肥胖时）缺乏足够敏感度，且仅能给出主观半定量分级；第二，超声未报明显脂肪肝并不能排除脂肪性肝炎（MASH）或肝纤维化，而真正决定长期肝脏预后的核心变量正是纤维化分期 [[16]](https://pmc.ncbi.nlm.nih.gov/articles/PMC10735173/)。

因此，当年度体检报出脂肪肝，或你合并超重、糖尿病前期、高甘油三酯或转氨酶波动时，建议按 AASLD 2023 推荐的两步无创路径完成风险分层（具体饮食与减重 5%–10% 逆转方案见 [HLT-04](./04-metabolic-risks-fatty-liver-and-uric-acid.md)）[[16]](https://pmc.ncbi.nlm.nih.gov/articles/PMC10735173/)：

1. **第一步（零成本初筛）：用现有血常规和肝功算 FIB-4 指数**：

$$
\text{FIB-4} = \frac{\text{Age（岁）} \times \text{AST（U/L）}}{\text{血小板 PLT（}10^9\text{/L）} \times \sqrt{\text{ALT（U/L）}}}
$$

对于 65 岁以下成年人，FIB-4 < 1.3 具备极高的阴性预测值，可稳妥排除进展期肝纤维化，专注通过生活方式减重控腰围并每 1–2 年复算即可 [[16]](https://pmc.ncbi.nlm.nih.gov/articles/PMC10735173/)。
2. **第二步（进阶定量）：FIB-4 ≥ 1.3 或高危代谢人群加做瞬时弹性成像（FibroScan / VCTE）**：该检查无创无辐射，几分钟内同时输出受控衰减参数（CAP，定量脂肪含量）和肝脏硬度值（LSM，单位 kPa）。
   - 依据 AASLD 2023 切点，LSM < 8 kPa 可有效排除进展期纤维化，而 LSM ≥ 12 kPa 高度提示进展期肝纤维化，需立刻转诊肝病专科系统随访与干预 [[16]](https://pmc.ncbi.nlm.nih.gov/articles/PMC10735173/)。

![超声影像分清良性低危随访与高危就医信号，不被术语吓倒](assets/16-annual-checkup-decoding-and-biomarkers/fig-04.svg)

## 第 4 章 · 分龄精准加项策略、肿瘤标志物数学排雷与 72 小时防污染协议

商业体检机构最热衷推销的升级套餐，往往在页面最显眼处印着「加 800 元升级 12 项全癌基因/肿瘤标志物筛查，一滴血查遍全身癌」。对懂概率论和信噪比的程序员来说，避开这类消费陷阱只需要一个高中水平的贝叶斯公式。

### 4.1 为什么拒绝无指征「肿瘤标志物普筛大礼包」：贝叶斯 PPV 算术

一个筛查检测在现实中「报红灯时究竟有多大概率是真的得了病」，叫作阳性预测值（Positive Predictive Value，PPV）。设人群真实患病率为 $`P`$、检测敏感度为 $`\text{Sens}`$、特异度为 $`\text{Spec}`$，由贝叶斯定理可得：

$$
\text{PPV} = \frac{P \cdot \text{Sens}}{P \cdot \text{Sens} + (1 - P) \cdot (1 - \text{Spec})}
$$

当目标疾病在无症状健康人群中的基线患病率 $`P`$ 极低（例如十万分之十几）时，即便一项检测的敏感度高达 100%、特异度高达 98.5%，假阳性分母 $`(1 - P)(1 - \text{Spec}) \approx 1.5\%`$ 依然比真阳性分子 $`P \cdot \text{Sens} \approx 0.014\%`$ 大出整整两个数量级。

Kim 等人在《Journal of Gastroenterology and Hepatology》（2004）用 70,940 名韩国无症状体检成年人的真实大队列验证了这条数学定律 [[17]](https://pubmed.ncbi.nlm.nih.gov/14731128/)：全部受试者均接受腹部超声与血清 CA 19-9 检测（切点 > 37 U/mL），结果 1,063 人（1.5%）出现 CA 19-9 升高，但经过连续追踪、CT 或内镜逆行胰胆管造影（ERCP）彻底排查后，真正确诊胰腺癌的仅有 4 人。

按当地 30 岁以上人群胰腺癌患病率 13.66 / 100,000、敏感度 100% 与特异度 98.5% 代入贝叶斯公式复算，理论 PPV 仅为 0.90%（与原文报告的 0.9% 完全一致，每抓出 1 例真阳性背后伴随约 110 名假阳性；而在实际 70,940 人样本里 4 / 1,063 甚至低至 0.38%）[[17]](https://pubmed.ncbi.nlm.nih.gov/14731128/)。

CA 19-9、CEA、CA 125、CA 15-3、SCC 等血清肿瘤标志物在临床上的真正战场，是已确诊恶性肿瘤患者的疗效评估、术后复发监测或高危症状患者的辅助鉴别，而非健康年轻人的无差别普筛：胆囊炎、胆结石、良性肺结节、糖尿病、甲状腺炎、子宫内膜异位症、甚至轻度吸烟都会把这些指标顶出上限，引发连环增强 CT 辐射、有创穿刺和数月焦虑。

例外仅限于有明确高危指征的定向筛查——例如慢性乙肝/肝硬化患者每 6 个月联合查甲胎蛋白（AFP）与肝脏超声监测肝癌，或 50 岁以上男性经医生共同决策后评估前列腺特异性抗原（PSA）。

### 4.2 程序员分龄与分风险精准加项矩阵

把浪费在广谱肿瘤标志物上的预算省下来，按年龄段和个体风险因子投向真正被大型随机对照试验或国家级指南验证过「能降死亡率或阻断癌变」的检查，收益截然不同：

- **25–30 岁（建立终身基线 + 清除早期可控感染源）**：
  - **基础核心包**：血常规、尿常规、肝肾功能与血脂四项、空腹血糖、血压、身高体重与腰围、腹部（肝胆胰脾肾）及甲状腺超声。
  - **幽门螺杆菌 C13/C14 呼气试验（高性价比硬加项）**：C13 无放射性，备孕及孕妇亦安全。
    - Ford 等人在《Gut》（2020）系统综述与荟萃分析中汇总了 10 项随机对照试验（其中 7 项纳入 8,323 名健康幽门螺杆菌阳性成人，随访 ≥ 2 年），证实根除治疗可使健康成人未来胃癌发病风险降低 46%（RR = 0.54，95% CI 0.40–0.72，需治疗人数 NNT = 72），并使胃癌相关死亡风险降低 39%（RR = 0.61，95% CI 0.40–0.92，NNT = 135）[[18]](https://pubmed.ncbi.nlm.nih.gov/32205420/)。
    - 注意：呼气试验前需停用质子泵抑制剂（PPI，如奥美拉唑）至少 2 周、停用抗生素与铋剂至少 4 周，否则极易出现假阴性。
  - **乙肝三项（HBsAg、anti-HBs、total anti-HBc）**：美国 CDC 2023 年指南已正式将乙肝筛查升级为「所有 ≥ 18 岁成年人一生至少普筛一次三项面板」[[19]](https://pmc.ncbi.nlm.nih.gov/articles/PMC9997714/)。
    - 若 HBsAg 阴性、核心抗体 total anti-HBc 阴性且表面抗体 anti-HBs > 10 mIU/mL 说明具备疫苗保护力；若 HBsAg 阴性但 total anti-HBc 阳性（常伴 anti-HBs 阳性）提示既往感染已清除，未来若接受免疫抑制或肿瘤治疗需主动告知医生防病毒再激活；若三项全阴说明缺乏保护抗体，可按疾控与门诊规范补种乙肝疫苗；若 HBsAg 阳性则立即进入感染科/肝病科规范随访，避免沉默进展为肝硬化。
  - **25-OH 维生素 D（按需评估，非无差别必筛）**：这里保持与 [HLT-02](./02-macronutrients-and-glycemic-control.md) 完全一致的双侧平衡口径——一方面，Sowah 等人（2017，71 项职业研究）证实室内办公人群 25(OH)D 缺乏率（< 50 nmol/L）高达 78%、倒班工作者达 80%，显著高于户外人群的 48% [[20]](https://pmc.ncbi.nlm.nih.gov/articles/PMC5480134/)；另一方面，美国内分泌学会（Endocrine Society）2024 年临床实践指南基于随机对照试验证据，不建议 75 岁以下没有明确临床指征的一般健康成人常规普筛 25(OH)D 或盲目服用超过膳食参考摄入量（DRI）的高剂量经验性补剂（指南建议经验性补充的人群主要为 1–18 岁儿童青少年、≥ 75 岁老年人、孕妇及高危糖尿病前期成人）[[21]](https://www.endocrine.org/clinical-practice-guidelines/vitamin-d-for-prevention-of-disease)。
    - 因此，在年度体检中 25(OH)D 不必列为全民标配，但对常年早出晚归纯室内/夜班极少见太阳、或合并不明骨痛、肌无力、骨质疏松风险及高危糖尿病前期的程序员，可在门诊或体检时按需检测一次，确诊偏低后再遵医嘱以每日温和剂量补足，而非一边不测一边自己猛吃大剂量胶囊。

- **30–40 岁（代谢防线升级 + 视网膜与女性专科定向）**：
  - **代谢双升级**：把 HbA1c 纳入每年常规，并完成一生至少一次的 Lp(a) 检测 [[1]](https://pmc.ncbi.nlm.nih.gov/articles/PMC11635041/) [[5]](https://pmc.ncbi.nlm.nih.gov/articles/PMC9639807/)；已有超重、中心性肥胖（男腰围 ≥ 90 cm、女 ≥ 85 cm）或高血压者，加测 UACR 并每 1–2 年复核心电图。
  - **高度近视眼底检查 + 黄斑 OCT（程序员高频刚需）**：研发群体中高度近视（常见界定为近视度数 ≤ −6.00 D 或眼轴 ≥ 26 mm）比例极高。
    - Su 等人在《Translational Vision Science & Technology》（2026）分析了 3,726 名高度近视患者的 6,976 只眼，发现总体高达 26.9% 的眼存在至少一项 OCT 检出的视网膜并发症（视网膜劈裂 9.3%、黄斑前膜 6.2%、孔源性视网膜脱离 4.2%），且患病率随年龄显著攀升：20 岁以下仅 3.6%，20–40 岁升至 13.9%，40 岁以上猛增至 53.5%（P < 0.001），眼轴越长、年龄越大风险越高 [[26]](https://pmc.ncbi.nlm.nih.gov/articles/PMC13895468/)。
    - 常规体检里只看视力表和普通小瞳照相远远不够，高度近视程序员建议每年安排一次眼科散瞳眼底（或超广角眼底照相）联合黄斑 OCT；若日常突发闪光感、眼前漂浮物骤增或视野像拉窗帘一样缺损，属眼科急症，立刻就医排查视网膜裂孔与脱离。
  - **女性专项早筛（HPV + TCT 与乳腺超声）**：依据 USPSTF 宫颈癌筛查指南（Grade A 强推荐），21–29 岁女性每 3 年单独做一次宫颈细胞学检查（TCT）；30–65 岁女性推荐每 5 年单独查高危型 HPV（hrHPV）、或每 5 年做 hrHPV + TCT 联合筛查、或每 3 年单独做 TCT [[25]](https://www.uspreventiveservicestaskforce.org/uspstf/recommendation/cervical-cancer-screening)。
    - 同时，东亚女性致密型乳腺比例较高，30–40 岁起可每年做乳腺超声基线随访，40 岁以后按指南和专科医生意见结合乳腺钼靶（X 线摄影）排查微钙化。
  - **躯体化排查互链**：若持续出现不明原因情绪低落、极度疲倦或焦虑心悸（对应 [HLT-15](./15-mental-health-screening-and-help-seeking.md) 自筛前置排查），年度抽血时可同步加查甲状腺功能（TSH、FT3、FT4）与血清铁蛋白/叶酸/维生素 B12，先排除甲减与缺铁性贫血等躯体模仿病因。

- **40–45 岁及以上（肿瘤早筛硬杠杆与动脉斑块基线）**：
  - **无痛胃肠镜（最具确定性的消化道防癌杠杆）**：结直肠癌大多沿「腺瘤性息肉 → 进展期腺瘤 → 浸润癌」演进，留有长达 5–10 年的拦截窗口；肠镜检查时一旦发现息肉可直接镜下切除，同时完成筛查与一级预防。
    - 美国 USPSTF 2021 指南鉴于早发性结直肠癌在 40–49 岁人群中上升近 15%，正式将一般风险成人结直肠癌筛查起跑线由 50 岁提前至 45 岁（45–49 岁 Grade B 推荐，50–75 岁 Grade A 推荐）[[22]](https://www.uspreventiveservicestaskforce.org/uspstf/recommendation/colorectal-cancer-screening)。
    - 中国 2024 年早期结直肠癌临床实践指南则进一步分层：对有结直肠癌家族史的高危人群，建议在 40 岁即启动筛查，一般风险人群在 50 岁启动（75 岁终止；结合前述 USPSTF 指南，45 岁起亦可纳入个人早筛规划），并强调肠道准备充分度与内镜医师腺瘤检出率（ADR ≥ 20%）的质控门槛 [[23]](https://pmc.ncbi.nlm.nih.gov/articles/PMC11374253/)。
    - 考虑到东亚地区同时是胃癌高发区，若存在幽门螺杆菌感染史、胃癌家族史、长期高盐腌制饮食或反复上腹不适，在 40–45 岁安排一次无痛胃镜 + 肠镜联合基线检查，若完全正常且肠道准备良好，肠镜通常可间隔 5–10 年再复查（发现息肉则按病理结果由消化科制定 1–3 年复查间隔）。
  - **颈动脉超声**：40 岁以上合并高 LDL-C / 高 Lp(a)、高血压、糖尿病前期或长期吸烟者，加查颈动脉超声观察内中膜厚度（IMT）与有无粥样硬化斑块，为是否启动他汀类药物提供直接影像学基准 [[4]](https://pmc.ncbi.nlm.nih.gov/articles/PMC10498001/)。
  - **低剂量螺旋 CT（LDCT）仅限肺癌高危人群定向筛查**：依据 USPSTF 2021 肺癌筛查指南（Grade B 推荐），年度 LDCT 明确适用于 50–80 岁、具有 ≥ 20 包年吸烟史（每天包数 × 吸烟年数 ≥ 20）、仍在吸烟或戒烟不足 15 年的高危成人（戒烟满 15 年后停筛）[[24]](https://www.uspreventiveservicestaskforce.org/uspstf/recommendation/lung-cancer-screening)。
    - 若存在明确一级亲属肺癌史、长期重度二手烟/厨房油烟或职业石棉暴露，可在 40–45 岁后与呼吸科医生讨论个体化基线 LDCT 频率；至于 28 岁从不吸烟、无家族史的年轻程序员，完全不必每年刷一次胸部 CT 堆叠无益电离辐射与微小结节焦虑。

| 年龄 / 风险层 | 核心加项清单 | 权威指南依据 | 明确不推荐的消费陷阱 |
|---|---|---|---|
| 25–30 岁基准 | 基础生化/血尿常规/腹甲超声 + 幽门螺杆菌 C13/C14 + 乙肝三项；极少日照室内/夜班者按需查 25(OH)D | Ford 2020 [[18]](https://pubmed.ncbi.nlm.nih.gov/32205420/)；CDC 2023 [[19]](https://pmc.ncbi.nlm.nih.gov/articles/PMC9997714/)；Endocrine Society 2024 [[21]](https://www.endocrine.org/clinical-practice-guidelines/vitamin-d-for-prevention-of-disease) | 无指征广谱肿瘤标志物（CEA/CA19-9/CA125）、年轻非吸烟者年年做胸部 CT |
| 30–40 岁进阶 | 加 HbA1c、一生一次 Lp(a)、心电图；高度近视加散瞳眼底 + OCT；女性 30 岁+ 每 5 年 hrHPV 或 HPV+TCT + 乳腺超声 | ADA 2025 [[1]](https://pmc.ncbi.nlm.nih.gov/articles/PMC11635041/)；EAS 2022 [[5]](https://pmc.ncbi.nlm.nih.gov/articles/PMC9639807/)；Su 2026 [[26]](https://pmc.ncbi.nlm.nih.gov/articles/PMC13895468/)；USPSTF 2018 [[25]](https://www.uspreventiveservicestaskforce.org/uspstf/recommendation/cervical-cancer-screening) | 商业「全基因癌症预测包」、无症状微量元素头发检测 |
| 40–45 岁+ 早筛 | 无痛胃肠镜基线（一般 45 岁 / 高危 40 岁起）+ 颈动脉超声（代谢异常者）+ 脂肪肝 FIB-4/FibroScan 分层 | USPSTF 2021 [[22]](https://www.uspreventiveservicestaskforce.org/uspstf/recommendation/colorectal-cancer-screening)；中国早癌指南 2024 [[23]](https://pmc.ncbi.nlm.nih.gov/articles/PMC11374253/)；AASLD 2023 [[16]](https://pmc.ncbi.nlm.nih.gov/articles/PMC10735173/) | 用「抽血查胃肠癌标志物」替代胃肠镜 |
| 50 岁+ / 高危吸烟 | 50–80 岁且 ≥ 20 包年吸烟史（现吸或戒烟 < 15 年）年度 LDCT；男性 50+ 经医患共同决策评估 PSA | USPSTF 2021 [[24]](https://www.uspreventiveservicestaskforce.org/uspstf/recommendation/lung-cancer-screening) | 跳过戒烟干预单靠 CT 寻求心理安慰 |

![按年龄与风险精准加项，拒绝无指征肿瘤标志物大礼包](assets/16-annual-checkup-decoding-and-biomarkers/fig-05.svg)

### 4.3 体检前 72 小时「防采样污染协议」

检验医学界统计显示，实验室总误差中超过六成发生在分析前阶段（Preanalytical Phase），其中患者自身准备不规范占了极大比重。

欧洲临床化学与检验医学联合会分析前工作组（EFLM WG-PA，Simundic 等 2014）专门发布了空腹血样采集标准化框架 [[27]](https://doi.org/10.1016/j.cca.2013.11.008)，结合前文 Pettersson 抗阻肝酶动力学 [[9]](https://pmc.ncbi.nlm.nih.gov/articles/PMC2291230/)，可以压缩为一条清晰可执行的时间线协议：

- **T − 72 小时（停大重量抗阻与高强度耐力赛）**：暂停突破极限的大重量深蹲、硬拉、力竭力量训练与半马/高强度间歇跑，改以轻松步行或低强度伸展过渡。这样可以显著压低肌酸激酶、肌红蛋白、AST/ALT 漏出与一过性肌酐抬高风险（若最近刚完成一次前所未有的极限训练，稳妥起见可将体检推迟至 7–10 天后）。
- **T − 24 小时（禁酒、避高脂宵夜、保持平日作息）**：至少提前 24 小时彻底滴酒不沾，避免火锅烤串或高脂大餐，防止次日甘油三酯急剧拉高（甚至出现乳糜血干扰多项光学比色检测）与 GGT、尿酸抖动；同时无需为了「刷出好看体检单」在考前突击节食一周，保持过去几个月的真实饮食基线才测得出真状态。
- **T − 12 小时至 T − 8 小时（标准空腹窗口 + 允许少量白水）**：采血前空腹 8–12 小时（EFLM 标准推荐 12 小时、至少不短于 8 小时，但也不宜饿超过 14–16 小时以免诱发游离脂肪酸与 Gilbert 间接胆红素升高）[[11]](https://pmc.ncbi.nlm.nih.gov/articles/PMC11866151/) [[27]](https://doi.org/10.1016/j.cca.2013.11.008)。
  - 很多程序员误以为「空腹等于滴水不沾」，结果干渴脱水把血液浓缩、肌酐和尿酸人为拉高；事实上 EFLM 指南明确允许在空腹期间小口饮用纯白开水（例如晨起 100–200 ml，既防脱水又不影响血糖血脂），但晨间不喝咖啡、浓茶、含糖或代糖饮料，且不吸烟、不嚼含糖口香糖。
- **T − 0（07:00–09:00 晨间采血与规范留样）**：尽量安排在清晨 7:00 至 9:00 采血以匹配内分泌与生化指标的昼夜节律基线；测血压前先安静端坐休息 5 分钟、双脚平踩地面、袖带与心脏平齐且不憋尿；留取清洁中段尿；女性避开经期及经期前后 3 天留尿与做妇科/经阴超声（防止经血污染尿隐血假阳性）；高血压、糖尿病等慢性病患者平时规律服用的降压药或降糖药是否需要晨间小口白水送服或延后至采血后服用，提前遵照主治医师医嘱，切勿盲目自行断药。

![体检前 72 小时防采样污染协议决定化验单信噪比](assets/16-annual-checkup-decoding-and-biomarkers/fig-06.svg)

### 4.4 照抄就能用：满屏红箭头四级分流漏斗与三份完整体检报告速览图

真正让人焦虑的往往发生在一刻：打开体检 PDF 一下子弹出七八条红箭头，却不知道明天该挂消化科、胸外科、内分泌科还是直接急诊。

先用图 8 的「P0 急症信号 → P1 采样/假警报排雷 → P2 可逆代谢主轴 → P3 良性定期随访」四级漏斗花 5 分钟排清处理顺序，再对照图 7 与第 5 章五套完整真实场景的逐行解码实操：

![满屏红箭头体检单四级排优先级：先急症假警报再逆转](assets/16-annual-checkup-decoding-and-biomarkers/fig-08.svg)

![三份完整异常体检单逐行解码：轻度脂肪肝、四高结节与中年女高管](assets/16-annual-checkup-decoding-and-biomarkers/fig-07.svg)

## 第 5 章 · 四份完整年度体检报告逐行解读案例

以下四个案例均标注【示意】，全部衍生指标由 `tools/arith.py checkup` 复算，覆盖瘦型脂肪肝、四高加肺结节、44 岁女性多异常早筛以及健身肌酸假警报与肿瘤标志物排雷。

### 5.1 【示意】报告 A：28 岁 65 kg 瘦型爱喝果茶算法男的 4 项异常解读

- **异常项**：BMI 21.8 但腰围 87 cm；轻度脂肪肝、ALT 56 U/L（AST 29、PLT 245）、FPG 5.7 mmol/L、TG 2.40 mmol/L（TC 5.2 / LDL 3.0 / HDL 1.1），右甲状腺 6 mm C-TIRADS 3 类结节。
- **解读与处理**：甲状腺 3 类 6 mm 恶性率极低 [[13]](https://pubmed.ncbi.nlm.nih.gov/32827126/)，仅需 6–12 个月超声随访；代谢端算得 FIB-4 为 0.52（低危）、non-HDL-C 4.10、残粒胆固醇 1.10 mmol/L（超 0.78 警戒线 [[6]](https://pubmed.ncbi.nlm.nih.gov/33272365/)），FPG 5.7 跨过 ADA 5.6 前期线 [[1]](https://pmc.ncbi.nlm.nih.gov/articles/PMC11635041/)，补测 HbA1c 并顺做 C13 幽门螺杆菌呼气初筛 [[18]](https://pubmed.ncbi.nlm.nih.gov/32205420/)。
  - 停掉每日两杯果茶、换杂粮并加每周 2 次抗阻与 150 分钟有氧，6 个月减腰围 5.5 cm，复查 ALT 降至 24 U/L、TG 降至 1.25 mmol/L、脂肪肝转清。

### 5.2 【示意】报告 B：36 岁 92 kg 四高加 4 mm 肺结节架构师的科室分流

- **异常项**：BMI 29.7（非吸烟），中度脂肪肝（ALT 62 / AST 38 / PLT 210）、血尿酸 510 μmol/L、TC 5.70 / LDL 3.40 / HDL 1.00 / TG 3.10 mmol/L、诊室血压 138/88 mmHg、右肺下叶 4 mm 孤立实性结节。
- **解读与处理**：低危非吸烟者 < 6 mm 孤立实性肺结节恶性概率低于 1% [[14]](https://pubmed.ncbi.nlm.nih.gov/28240562/)，保留电子 DICOM 原片请胸外或呼吸科确认随访间隔即可，避免 3 个月反复照 CT；代谢端算得 non-HDL-C 4.70、残粒胆固醇 1.30、FIB-4 0.83，先做 14 天居家血压均值并挂心内科与风湿科评估是否用药护航，同步减重 7%–10%（详见 [HLT-04](./04-metabolic-risks-fatty-liver-and-uric-acid.md)），16 周后四高指标明显回落。

### 5.3 【示意】报告 C：44 岁女性技术总监的贫血、甲减与分龄早筛全景解读

- **异常项**：近半年畏寒乏力脱发；血红蛋白 106 g/L（MCV 74 fL，小细胞低色素贫血）、TSH 5.6 mIU/L、双侧乳腺结节 BI-RADS 3 类，未做过胃肠镜且距上次宫颈筛查已 4 年。
- **解读与处理**：先挂血液科与妇科查铁蛋白及月经过多或隐匿失血病因并规范补铁；挂内分泌科复查甲功全套鉴别亚临床甲减；乳腺 3 类多属良性按 6 个月超声复查（40 岁后遵医嘱合看钼靶），同时补齐宫颈 hrHPV 加 TCT 联合筛查 [[25]](https://www.uspreventiveservicestaskforce.org/uspstf/recommendation/cervical-cancer-screening) 并预约 45 岁无痛胃肠镜 [[22]](https://www.uspreventiveservicestaskforce.org/uspstf/recommendation/colorectal-cancer-screening) [[23]](https://pmc.ncbi.nlm.nih.gov/articles/PMC11374253/)。

### 5.4 【示意】报告 D：健身肌酸假警报、女性肌酐边界与 CA 19-9 虚惊排雷

- **举铁补肌酸假警报**：35 岁健身男基线肌酐 88 μmol/L（eGFRcr 101.2）。
  - 服 5 g/d 肌酸且检前 36 小时练完大重量硬拉，体检报 AST 74 / ALT 58（GGT 正常）及肌酐 115 μmol/L（eGFRcr 73.4）[[8]](https://doi.org/10.1016/j.kint.2023.10.016) [[9]](https://pmc.ncbi.nlm.nih.gov/articles/PMC2291230/) [[10]](https://pmc.ncbi.nlm.nih.gov/articles/PMC12590749/)。
  - 停训 10 天复查肝酶恢复正常，加查胱抑素 C（0.78 mg/L）与 UACR（< 15 mg/g），CKD-EPI 2021 联合公式算得 eGFRcr-cys 为 97.2，排除肾损虚惊。
  - 反观 32 岁低肌量女性，肌酐升到 95 μmol/L 时 eGFRcr 已跌至 70.4，必须及时加查胱抑素 C。
- **趋势与肿瘤标志物教训**：另一名 38 岁无症状工程师在商业套餐查出 CA 19-9 为 44 U/mL 失眠两夜——无症状普筛阳性预测值仅 0.9% [[17]](https://pubmed.ncbi.nlm.nih.gov/14731128/)，消化科排雷后次年删掉肿瘤包改查高度近视眼底 OCT [[26]](https://pmc.ncbi.nlm.nih.gov/articles/PMC13895468/)；同时记录 3 年纵向空腹血糖斜率（如 4.8 → 5.3 → 5.8 mmol/L [[3]](https://pubmed.ncbi.nlm.nih.gov/16207847/)）和 FIB-4（> 1.3 即加做 FibroScan），比单次红箭头更有预警价值。

## 第 6 章 · Runbook：程序员年度体检筹备、解码与异常随访自检清单

把全章机制、四级报告分流漏斗与多异常解码流程压缩为 16 条可按「查前—加项—读单—随访」四阶段勾选执行的个人健康可观测性 Runbook，建议每年预约体检前两周打开逐项核对。

- [ ] **建立个人 3–5 年纵向体检电子表格**：将每年报告的体重、腰围、WHtR、血压、FPG、HbA1c、TC/LDL-C/HDL-C/TG、non-HDL-C、残粒胆固醇、ALT/AST/GGT/胆红素、肌酐、eGFR、尿酸与超声结论录入同一张表；连续 3 年同向单调爬坡（如 FPG 年增 ≥ 0.3–0.5 mmol/L 或腰围年增 ≥ 3 cm）即便未标红也触发干预。
- [ ] **在 T − 72 小时启动「防采样污染协议」**：体检前 3 天停止大重量力竭抗阻训练与长距离高强度跑步；前 24 小时滴酒不沾并避开高脂油腻宵夜；前 8–12 小时进入空腹状态，晨起允许小口饮用 100–200 ml 纯白开水，不喝咖啡、浓茶、含糖/代糖饮且不吸烟。
- [ ] **规范 T − 0 采血与留样细节**：预约清晨 07:00–09:00 采血；测血压前静坐 5 分钟且不憋尿；留取清洁中段尿；女性避开经期及前后 3 天留尿与做妇科超声；慢病规律服药者提前向主治医师确认当天服药与采血顺序。
- [ ] **对商业体检套餐做「去噪加杠杆」裁剪**：主动删去无临床指征的广谱肿瘤标志物大礼包（CEA、CA 19-9、CA 125、CA 15-3 等，无症状 CA 19-9 普筛 PPV 仅 0.9%），把预算挪给本年龄段经指南证实的硬核项目。
- [ ] **落实 25–30 岁感染防线与维生素 D 按需口径**：完成至少一次幽门螺杆菌 C13/C14 呼气试验（前停 PPI ≥ 2 周、停抗生素 ≥ 4 周）与成人乙肝三项（确认 anti-HBs > 10 mIU/mL，全阴者评估补种）；对长期纯室内/夜班极少日照或伴乏力骨痛者按需评估 25(OH)D，不无指征盲补超大剂量。
- [ ] **30 岁起升级代谢、遗传血脂与高度近视专科筛查**：每年加查 HbA1c，一生至少测一次 Lp(a)；高度近视（≤ −6.00 D 或眼轴 ≥ 26 mm）每年安排眼科散瞳眼底（或超广角）加黄斑 OCT。
- [ ] **女性按龄补齐宫颈、乳腺与铁蛋白/甲功评估**：21–29 岁每 3 年 TCT、30–65 岁每 5 年 hrHPV 或联合筛查；乳腺 BI-RADS 3 类定期 6 个月复查（40+ 岁遵医嘱配钼靶）；伴乏力脱发或血红蛋白偏低者第一时间查铁蛋白、妇科病因与甲功全套。
- [ ] **40–45 岁起启动消化道与高危肿瘤早筛**：结直肠癌家族史等高危人群 40 岁起、一般风险人群 45 岁起预约无痛胃肠镜基线评估；40 岁+合并代谢异常者加查颈动脉超声；仅 50–80 岁且 ≥ 20 包年吸烟史（现吸或戒烟 < 15 年）人群纳入年度 LDCT 肺癌筛查。
- [ ] **拿到多异常 PDF 报告先跑图 8「四级分流漏斗」**：5 分钟内把所有红箭头拆进 P0 急症信号、P1 采样假警报排雷、P2 可逆代谢主轴与 P3 良性定期随访四个队列，消除盲目恐慌。
- [ ] **用双口径和免费减法二次复算血糖与血脂**：空腹血糖以 ADA 5.6 mmol/L 做个人早期警戒线、HbA1c 盯 5.7% 门槛；拿到血脂四项后立刻手算 non-HDL-C = TC − HDL-C（目标 < 4.1）与 Remnant-C = TC − LDL-C − HDL-C（警戒 ≥ 0.78 mmol/L），不因 LDL-C 未标红而放松。
- [ ] **按「停训复查 + 双标联判」排除肝酶与肌酐假警报**：孤立 ALT/AST 轻升且 GGT 正常、近 7 天有大重量训练/熬夜/饮酒者，停训戒酒规律休息 1–2 周复查；孤立间接胆红素轻升且肝酶/血常规/超声正常者，向医生核实良性 Gilbert 综合征；健身高肌肉量或补肌酸致肌酐偏高时，加测胱抑素 C（用 CKD-EPI 2021 `eGFRcr-cys` 复算）与 UACR（< 30 mg/g）鉴别真假肾损。
- [ ] **高度重视女性血肌酐轻度升高**：女性基础肌肉量较低，血清肌酐刚跨过 90–95 μmol/L 时 `eGFRcr` 可能已跌入 70 左右，绝不因「只超了一点点」忽视复查。
- [ ] **用分级和尺寸对照表读懂甲状腺与肺部结节**：甲状腺 TI-RADS 2–3 类定期超声随访，4A 及以上或达穿刺尺寸挂三甲专科复扫评估；低危成人 < 6 mm 偶发实性肺结节不必恐慌或频繁狂照 CT，6–8 mm 按 Fleischner 间隔同院同机薄层复查，> 8 mm 或部分实性结节实性成分 ≥ 6 mm 及时胸外科/呼吸科就诊。
- [ ] **给脂肪肝补齐 FIB-4 与 FibroScan 硬度评估**：体检报脂肪肝后，用本次年龄、AST、ALT 与血小板算出 FIB-4；< 1.3 低危专注减重 5%–10% 与戒含糖饮，≥ 1.3 或合并糖尿病/多代谢异常者加做 FibroScan（< 8 kPa 排除，≥ 12 kPa 转肝病专科）。
- [ ] **保留原始影像光盘/电子 DICOM 并坚持同院同机对比**：结节、囊肿与超声随访尽量在同一三甲医院同级别设备复查并携带既往原片，让放射/超声医师直接比对体积与形态动态变化。
- [ ] **严守体检危险信号即时转诊线**：凡出现无痛性肉眼血尿或持续蛋白尿（UACR ≥ 30 mg/g 复测确认）、不明原因中重度贫血或大便潜血阳性、心率 < 30 bpm 或伴黑矇晕厥胸痛、6 个月内无刻意节食体重意外下降 > 5%、或空腹血糖 ≥ 7.0 mmol/L / HbA1c ≥ 6.5% / 血压持续 ≥ 140/90 mmHg，跳过「观察一年再说」，两周内携带原始报告与影像光盘挂对应三甲专科门诊确诊处理。

## 延伸阅读

- **代谢基础与腰高比观测**：如何把本篇 3 年纵向表里的体重与腰围变化转化为每日可执行的 BMR / TDEE 预算与 NEAT 改造，参见 [HLT-01｜代谢与饮食｜代谢基础：BMR、TDEE、能量预算与三大供能通路](./01-metabolism-and-energy-budget.md)。
- **维生素 D 双侧证据与日常控糖**：关于室内工作者 25(OH)D 缺乏率、内分泌学会 2024 指南边界及降低 HbA1c 的进食顺序与 GL 工具，参见 [HLT-02｜代谢与饮食｜宏量营养与控糖：GI/GL、蛋白质底线与碳水真相](./02-macronutrients-and-glycemic-control.md)。
- **代谢四高逆转与肌酸循证细节**：查出脂肪肝、高尿酸、高残粒胆固醇或血压升高后的临床级饮食运动处方，参见 [HLT-04｜代谢与饮食｜程序员代谢四高自救：脂肪肝逆转、高尿酸痛风与血脂血压干预](./04-metabolic-risks-fatty-liver-and-uric-acid.md)；抗阻训练与一水肌酸的规范用法见 [HLT-09｜锻炼与体能｜抗阻训练与最小有效剂量：防肌少症、复合动作与每周 2×30 分钟方案](./09-strength-training-and-minimal-effective-dose.md)。
- **心理自筛的躯体前置排查**：持续疲劳、焦虑或抑郁情绪如何与甲减、贫血等体检异常项交叉鉴别，参见 [HLT-15｜心理与体检｜心理健康自筛与专业求助：焦虑抑郁边界、PHQ-9/GAD-7 与就医路径](./15-mental-health-screening-and-help-seeking.md)。
- **全书总分诊表、命令行计算器与兄弟书稿**：全书体检异常三维分诊总表汇入 [HLT-17｜索引｜全书自查清单、13 类外食红绿灯总表与体检分诊手册](./17-health-checklists-and-dining-reference.md)，CKD-EPI 2021 eGFR、non-HDL-C、残粒胆固醇与 FIB-4 命令行一键复算汇入 [HLT-18｜索引｜健康算术速查与 tools/arith.py 命令行计算器](./18-health-arithmetic-and-calculator.md)；关于生产系统告警信噪比与 SLO 可观测性设计可对照 [SRE-RunBook](https://zyaochen.github.io/sre-runbook/)，贝叶斯条件概率与低基率假阳性直觉可对照 [程序员的数学思维](https://zyaochen.github.io/programmer-math-thinking/)。

## 参考文献

[1] American Diabetes Association Professional Practice Committee. 2. Diagnosis and Classification of Diabetes: Standards of Care in Diabetes—2025. Diabetes Care (2025) [https://pmc.ncbi.nlm.nih.gov/articles/PMC11635041/](https://pmc.ncbi.nlm.nih.gov/articles/PMC11635041/)

[2] Bansal N. Prediabetes diagnosis and treatment: A review (citing WHO 2006 IFG 6.1–6.9 mmol/L criteria). World J Diabetes (2015) [https://pmc.ncbi.nlm.nih.gov/articles/PMC4360422/](https://pmc.ncbi.nlm.nih.gov/articles/PMC4360422/)

[3] Tirosh A, Shai I, Tekes-Manova D, et al. Normal fasting plasma glucose levels and type 2 diabetes in young men. N Engl J Med (2005) [https://pubmed.ncbi.nlm.nih.gov/16207847/](https://pubmed.ncbi.nlm.nih.gov/16207847/)

[4] Li JJ, Zhao SP, Zhao D, Lu GP, et al. (Joint Committee on the Chinese Guidelines for Lipid Management). 2023 Chinese guideline for lipid management. Front Pharmacol (2023) [https://pmc.ncbi.nlm.nih.gov/articles/PMC10498001/](https://pmc.ncbi.nlm.nih.gov/articles/PMC10498001/)

[5] Kronenberg F, Mora S, Stroes ESG, et al. Lipoprotein(a) in atherosclerotic cardiovascular disease and aortic stenosis: a European Atherosclerosis Society consensus statement. Eur Heart J (2022) [https://pmc.ncbi.nlm.nih.gov/articles/PMC9639807/](https://pmc.ncbi.nlm.nih.gov/articles/PMC9639807/)

[6] Castañer O, Pintó X, Subirana I, et al. Remnant Cholesterol, Not LDL Cholesterol, Is Associated With Incident Cardiovascular Disease. J Am Coll Cardiol (2020) [https://pubmed.ncbi.nlm.nih.gov/33272365/](https://pubmed.ncbi.nlm.nih.gov/33272365/)

[7] Inker LA, Eneanya ND, Coresh J, et al. New Creatinine- and Cystatin C-Based Equations to Estimate GFR without Race. N Engl J Med (2021) [https://pmc.ncbi.nlm.nih.gov/articles/PMC8822996/](https://pmc.ncbi.nlm.nih.gov/articles/PMC8822996/)

[8] Levin A, Ahmed SB, Carrero JJ, et al. Executive summary of the KDIGO 2024 Clinical Practice Guideline for the Evaluation and Management of Chronic Kidney Disease: known knowns and known unknowns. Kidney Int (2024) [https://doi.org/10.1016/j.kint.2023.10.016](https://doi.org/10.1016/j.kint.2023.10.016)

[9] Pettersson J, Hindorf U, Persson P, et al. Muscular exercise can cause highly pathological liver function tests in healthy men. Br J Clin Pharmacol (2008) [https://pmc.ncbi.nlm.nih.gov/articles/PMC2291230/](https://pmc.ncbi.nlm.nih.gov/articles/PMC2291230/)

[10] Naeini EK, Eskandari M, Mortazavi M, Gholaminejad A. Effect of creatine supplementation on kidney function: a systematic review and meta-analysis. BMC Nephrol (2025) [https://pmc.ncbi.nlm.nih.gov/articles/PMC12590749/](https://pmc.ncbi.nlm.nih.gov/articles/PMC12590749/)

[11] De Silva AP, Nuwanshika N, Niriella MA, de Silva HJ. Gilbert's syndrome: The good, the bad and the ugly. World J Hepatol (2025) [https://pmc.ncbi.nlm.nih.gov/articles/PMC11866151/](https://pmc.ncbi.nlm.nih.gov/articles/PMC11866151/)

[12] Tessler FN, Middleton WD, Grant EG, et al. ACR Thyroid Imaging, Reporting and Data System (TI-RADS): White Paper of the ACR TI-RADS Committee. J Am Coll Radiol (2017) [https://doi.org/10.1016/j.jacr.2017.01.046](https://doi.org/10.1016/j.jacr.2017.01.046)

[13] Zhou J, Yin L, Wei X, et al. 2020 Chinese guidelines for ultrasound malignancy risk stratification of thyroid nodules: the C-TIRADS. Endocrine (2020) [https://pubmed.ncbi.nlm.nih.gov/32827126/](https://pubmed.ncbi.nlm.nih.gov/32827126/)

[14] MacMahon H, Naidich DP, Goo JM, et al. Guidelines for Management of Incidental Pulmonary Nodules Detected on CT Images: From the Fleischner Society 2017. Radiology (2017) [https://pubmed.ncbi.nlm.nih.gov/28240562/](https://pubmed.ncbi.nlm.nih.gov/28240562/)

[15] Sharma S, Drezner JA, Baggish A, et al. International recommendations for electrocardiographic interpretation in athletes. J Am Coll Cardiol (2017) [https://doi.org/10.1016/j.jacc.2017.01.015](https://doi.org/10.1016/j.jacc.2017.01.015)

[16] Rinella ME, Neuschwander-Tetri BA, Siddiqui MS, et al. AASLD Practice Guidance on the clinical assessment and management of nonalcoholic fatty liver disease. Hepatology (2023) [https://pmc.ncbi.nlm.nih.gov/articles/PMC10735173/](https://pmc.ncbi.nlm.nih.gov/articles/PMC10735173/)

[17] Kim JE, Lee KT, Lee JK, et al. Clinical usefulness of carbohydrate antigen 19-9 as a screening test for pancreatic cancer in an asymptomatic population. J Gastroenterol Hepatol (2004) [https://pubmed.ncbi.nlm.nih.gov/14731128/](https://pubmed.ncbi.nlm.nih.gov/14731128/)

[18] Ford AC, Yuan Y, Moayyedi P. Helicobacter pylori eradication therapy to prevent gastric cancer: systematic review and meta-analysis. Gut (2020) [https://pubmed.ncbi.nlm.nih.gov/32205420/](https://pubmed.ncbi.nlm.nih.gov/32205420/)

[19] Conners EE, Panagiotakopoulos L, Hofmeister MG, et al. Screening and Testing for Hepatitis B Virus Infection: CDC Recommendations — United States, 2023. MMWR Recomm Rep (2023) [https://pmc.ncbi.nlm.nih.gov/articles/PMC9997714/](https://pmc.ncbi.nlm.nih.gov/articles/PMC9997714/)

[20] Sowah D, Fan X, Dennett L, Hagtvedt R, Straube S. Vitamin D levels and deficiency with different occupations: a systematic review. BMC Public Health (2017) [https://pmc.ncbi.nlm.nih.gov/articles/PMC5480134/](https://pmc.ncbi.nlm.nih.gov/articles/PMC5480134/)

[21] Endocrine Society (Demay MB, Pittas AG, et al.). Vitamin D for the Prevention of Disease: An Endocrine Society Clinical Practice Guideline (2024) [https://www.endocrine.org/clinical-practice-guidelines/vitamin-d-for-prevention-of-disease](https://www.endocrine.org/clinical-practice-guidelines/vitamin-d-for-prevention-of-disease)

[22] US Preventive Services Task Force (USPSTF). Screening for Colorectal Cancer: US Preventive Services Task Force Recommendation Statement (2021) [https://www.uspreventiveservicestaskforce.org/uspstf/recommendation/colorectal-cancer-screening](https://www.uspreventiveservicestaskforce.org/uspstf/recommendation/colorectal-cancer-screening)

[23] Li J, Yao H, Lu Y, Zhang S, et al. Chinese national clinical practice guidelines on prevention, diagnosis and treatment of early colorectal cancer. Chin Med J (Engl) (2024) [https://pmc.ncbi.nlm.nih.gov/articles/PMC11374253/](https://pmc.ncbi.nlm.nih.gov/articles/PMC11374253/)

[24] US Preventive Services Task Force (USPSTF). Screening for Lung Cancer: US Preventive Services Task Force Recommendation Statement (2021) [https://www.uspreventiveservicestaskforce.org/uspstf/recommendation/lung-cancer-screening](https://www.uspreventiveservicestaskforce.org/uspstf/recommendation/lung-cancer-screening)

[25] US Preventive Services Task Force (USPSTF). Screening for Cervical Cancer: US Preventive Services Task Force Recommendation Statement (2018) [https://www.uspreventiveservicestaskforce.org/uspstf/recommendation/cervical-cancer-screening](https://www.uspreventiveservicestaskforce.org/uspstf/recommendation/cervical-cancer-screening)

[26] Su Y, Abu Said AZ, Zheng L, et al. Prevalence and Demographic Risk Factors of OCT-Defined Retinal Complications in High Myopia: A Hospital-Based Cross-Sectional Study. Transl Vis Sci Technol (2026) [https://pmc.ncbi.nlm.nih.gov/articles/PMC13895468/](https://pmc.ncbi.nlm.nih.gov/articles/PMC13895468/)

[27] Simundic AM, Cornes M, Grankvist K, Lippi G, Nybo M (EFLM WG-PA). Standardization of collection requirements for fasting samples. Clin Chim Acta (2014) [https://doi.org/10.1016/j.cca.2013.11.008](https://doi.org/10.1016/j.cca.2013.11.008)

---

上一篇：[HLT-15｜心理与体检｜心理健康自筛与专业求助：焦虑抑郁边界、PHQ-9/GAD-7 与就医路径](./15-mental-health-screening-and-help-seeking.md) · [目录](./README.md) · 下一篇：[HLT-17｜索引｜全书自查清单、13 类外食红绿灯总表与体检分诊手册](./17-health-checklists-and-dining-reference.md)

# HLT-06｜作息与睡眠｜咖啡因、酒精与入睡排障：药代动力学曲线与 CBT-I 协议

> **一句话**：程序员夜里睡不着或凌晨早醒，往往源于下午过晚摄入的咖啡因残余、晚间借酒镇静后的代谢反跳，以及深夜写代码残留的认知高唤醒三者叠加；科学排障遵循先截断化学干扰、再建立 30 至 60 分钟关机坡道、慢性失眠一线启用多组件 CBT-I 的循证顺序，而非依赖酒精或盲目加量服用褪黑素。
>
> 🎯 **这篇文档解决什么问题**：
> - 拆解程序员最常踩中的四类入睡盲区：为什么下午三点喝一杯美式或五点喝一杯港式奶茶，晚上十一点躺下自以为不困倦，客观总睡眠时长却可能缩水超过一小时；为什么聚餐后喝两杯酒看似很快睡着，凌晨三点却极易醒来心悸口干、次日头昏脑涨；为什么关掉编辑器立刻上床满脑子还是报错堆栈；以及把褪黑素当日常安眠药到底哪里用错了。
> - 给出可复算的一级指数消除药代动力学模型、CYP1A2 快中慢三档半衰期残余对比、晚间酒精剂量与清零窗口估算，以及睡眠效率（SE）与 CBT-I 睡眠限制 6 周滴定算例，让入睡排障像排查线上延迟抖动一样有曲线可循。
> - 系统梳理美国医师学会（ACP 2016）与美国睡眠医学会（AASM 2021）推荐的一线非药物协议 CBT-I 五大核心组件，划清多组件 CBT-I、单纯睡眠卫生与褪黑素补充剂各自的循证边界。
>
> 使用方式：第 1–4 章讲生理机制、误区纠偏与量化计算；第 5 章看临床证据与干预算例；日常自检可直接翻到第 6 章 Runbook。文中数据核对于 2026 年 12 月，属循证健康科普与个人习惯工程参考，不替代执业医师、睡眠专科医生或精神科医生的个体诊断与治疗方案。

## 导读 · 先给结论

- **咖啡因只屏蔽困倦信号而不清除睡眠债，下午摄入存在严重主观盲区**：咖啡因通过竞争性拮抗大脑 A1 与 A2A 腺苷受体阻断 Process S 困倦信号，健康成人平均血浆半衰期约 5 小时，但受 CYP1A2 基因多态性及吸烟、口服避孕药等因素影响，实际跨度可达 1.5 至 9.5 小时 [[1]](https://www.ncbi.nlm.nih.gov/books/NBK223808/) [[2]](https://pmc.ncbi.nlm.nih.gov/articles/PMC9541543/) [[3]](https://doi.org/10.1124/pr.117.014407)。睡前 6 小时摄入 400 mg 咖啡因仍使客观总睡眠时长减少超过 1 小时，而受试者主观日志往往浑然不觉 [[4]](https://pmc.ncbi.nlm.nih.gov/articles/PMC3805807/)；24 项研究荟萃分析建议常规咖啡（107 mg）至少在睡前 8.8 小时截止 [[5]](https://doi.org/10.1016/j.smrv.2023.101764)。
- **饮品隐藏咖啡因极易击穿安全上限与睡眠截止线**：健康非孕期成年人每日咖啡因安全上限为 400 mg/d、单次不超过 200 mg（孕期上限 200 mg/d）[[6]](https://pmc.ncbi.nlm.nih.gov/articles/PMC5445139/) [[7]](https://pmc.ncbi.nlm.nih.gov/articles/PMC11314177/)。外带连锁咖啡平均咖啡因含量可达自制咖啡的 3 倍，美式咖啡单份均值约 143 mg [[7]](https://pmc.ncbi.nlm.nih.gov/articles/PMC11314177/)；实测显示港式茶餐厅奶茶均值高达 170 mg/杯（最高 220 mg）、台式奶茶均值 130 mg/杯 [[8]](https://www.cfs.gov.hk/english/programme/programme_rafs/programme_rafs_fci_01_04_Choice_444.html)，傍晚一杯奶茶对睡眠的杀伤力不亚于一杯浓美式。
- **酒精制造前半夜镇静假象，代价是后半夜反跳觉醒、REM 压缩与鼾症加重**：乙醇通过增强 GABA_A 受体抑制缩短入睡潜伏期，但随着肝脏代谢清零，后半夜触发明显的睡眠碎片化与微觉醒 [[9]](https://pubmed.ncbi.nlm.nih.gov/23347102/) [[10]](https://pmc.ncbi.nlm.nih.gov/articles/PMC5821259/)。最新 27 项研究荟萃分析证实，哪怕低剂量饮酒（≤ 0.50 g/kg，约 2 标准杯）就已延迟并削减 REM 睡眠，而缩短入睡时间要到高剂量（≥ 0.85 g/kg，约 5 标准杯）才出现 [[11]](https://doi.org/10.1016/j.smrv.2024.102030)；同时较高饮酒量使阻塞性睡眠呼吸暂停风险上升 25%（RR = 1.25）[[12]](https://pmc.ncbi.nlm.nih.gov/articles/PMC5840512/)。
- **深夜编码残留的认知高唤醒需要显式关机坡道，睡前 5 分钟写明日待办平均快 9 分钟入睡**：慢性与偶发入睡困难的核心生理特征是交感与皮层高唤醒以及对未竟任务的反刍 [[13]](https://doi.org/10.1016/j.smrv.2009.04.002)。多导睡眠图（PSG）随机试验表明，睡前花 5 分钟用纸笔写下具体明日待办清单的受试者平均 15.82 分钟入睡，比写已完成事项清单组（25.09 分钟）快约 9.3 分钟 [[14]](https://pmc.ncbi.nlm.nih.gov/articles/PMC5758411/)。
- **慢性失眠一线非药物方案是多组件 CBT-I，褪黑素仅适合相位调节**：ACP（2016）与 AASM（2021）均将多组件 CBT-I 列为成人慢性失眠的强推荐一线治疗，明确建议不把单纯睡眠卫生作为独立疗法 [[15]](https://pubmed.ncbi.nlm.nih.gov/27136449/) [[16]](https://pmc.ncbi.nlm.nih.gov/articles/PMC7853203/)；20 项 RCT 荟萃分析显示 CBT-I 平均缩短入睡潜伏期 19.0 分钟、减少夜醒 26.0 分钟、提升睡眠效率 9.9% [[17]](https://pubmed.ncbi.nlm.nih.gov/26054060/)。相反，AASM（2017）不建议用褪黑素治疗成人慢性失眠 [[20]](https://pmc.ncbi.nlm.nih.gov/articles/PMC5263087/)，其循证用武之地在于 0.5 至 3 mg 低剂量定时调节昼夜相位延迟或跨时区倒时差 [[21]](https://pmc.ncbi.nlm.nih.gov/articles/PMC4582061/) [[23]](https://pubmed.ncbi.nlm.nih.gov/12076414/)。

在全书六大健康运维维度中，本篇位于「昼夜节律与睡眠恢复」维度的排障与控制中枢。如果说 [HLT-05](./05-sleep-architecture-and-circadian-rhythm.md) 讲清了睡眠引擎的双过程底座（Process S 与 Process C）和光线授时原理，本篇则聚焦生产环境里最容易把睡眠底座打穿的三类高频干扰——咖啡因药代长尾、酒精双相破坏与编码认知高唤醒，并给出一套经大规模临床试验证实的无依赖修复协议（CBT-I）。后续 [HLT-07](./07-oncall-shift-and-circadian-recovery.md) 将进一步讨论夜间 On-Call 告警、战略小睡与周末社会时差的止损路径。

![咖啡因残余、酒精反跳与认知唤醒共同拖垮入睡](assets/06-caffeine-alcohol-and-sleep-hygiene/fig-01.svg)

| 章节 | 回答的日常问题 | 核心机制 / 模型 | 量化工具 / 阈值 |
|---|---|---|---|
| 第 1 章 | 下午咖啡或奶茶究竟在血里留多久 | 腺苷 A1/A2A 拮抗、一级消除动力学、CYP1A2 多态性 | 均值 $`t_{1/2}`$ ~5 h（1.5–9.5 h）；日上限 400 mg；截止 ≥8.8 h |
| 第 2 章 | 睡前小酌为什么越喝越浅、凌晨易醒 | GABA_A 前半夜镇静、乙醇清零后反跳觉醒、REM 压制与气道塌陷 | ≤0.50 g/kg 已损 REM；清零 ~8 g/h；呼吸暂停 RR = 1.25 |
| 第 3 章 | 写完代码躺下脑子停不下来怎么办 | 认知高唤醒模型、未竟任务外置卸载、30–60 分钟关机坡道 | 睡前 5 min 写具体明日待办：15.82 vs 25.09 min（快 ~9.3 min） |
| 第 4 章 | 慢性失眠如何不用安眠药一线改善、褪黑素怎么用 | CBT-I 五大核心组件、睡眠效率滴定状态机、褪黑素相位响应边界 | SE ≥ 85% 扩窗 +15 min；TIB 底线 ≥ 5.0 h；褪黑素 0.5–3 mg |
| 第 5 章 | 真实临床试验数据与个人 6 周排障怎么算 | Drake / Gardiner / Scullin / Trauer / HABIT 证据 + 双杯与 6 周算例 | 23:00 残余 52.0 / 72.6 / 107.3 mg；SE 70.6% → 89.3% |
| 第 6 章 | 明早买第一杯咖啡前就能执行的排障清单 | 咖啡因截止线、饮品剂量排查、关机坡道与 CBT-I 自检 Runbook | 12 条可观测检查项与专科转诊红旗 |

## 第 1 章 · 咖啡因药代动力学：腺苷拮抗、半衰期跨度与隐藏饮品剂量

对大多数软件工程师而言，咖啡因是工作日最早启动的外部依赖。问题在于，人们习惯按「喝完 30 分钟内提神的感觉」去评估一杯咖啡的作用周期，却普遍忽略它在血液和中枢神经系统里长达十余小时的消除尾延迟。像排查一个没有设置合理 TTL 的缓存键一样，理解咖啡因如何作用于大脑、按什么曲线衰减，是睡前排障的第一步。

### 1.1 腺苷受体拮抗：屏蔽告警而非清理队列

在 [HLT-05](./05-sleep-architecture-and-circadian-rhythm.md) 中已经提到，清醒期间神经元持续消耗 ATP，细胞外逐步累积的内源性代谢产物腺苷构成了睡眠稳态驱动压（Process S）。腺苷通过结合基底前脑与皮层神经元上的 A1 受体（抑制觉醒神经元放电）和纹状体等脑区的 A2A 受体，向中枢发出越来越强烈的「需要进入维护窗口」的困倦信号 [[2]](https://pmc.ncbi.nlm.nih.gov/articles/PMC9541543/)。

咖啡因（1,3,7-三甲基黄嘌呤）的分子结构与腺苷高度相似，口服后 45 至 60 分钟内即可完全吸收进入体循环并迅速穿过血脑屏障 [[1]](https://www.ncbi.nlm.nih.gov/books/NBK223808/)。Reichert 等人在 2022 年《Journal of Sleep Research》的系统综述中指出，咖啡因对 A1 和 A2A 受体具有相近的高亲和力，以竞争性拮抗剂身份抢占受体结合位点，且促进清醒的核心通路主要来自阻断 A2A 受体 [[2]](https://pmc.ncbi.nlm.nih.gov/articles/PMC9541543/)。用分布式系统的语言来类比：咖啡因并没有把堆积在消息队列里的腺苷消费掉，它只是把监控面板上的告警通道静音了。

这种「静音不删队列」的机制带来两项直接生理后果：

1. **腺苷反弹（Afternoon Crash）**：在咖啡因占据受体的数小时里，大脑细胞外腺苷仍在按清醒时长线性累积。一旦血浆咖啡因浓度衰减到有效拮抗阈值以下、受体重新空出，积压的大量腺苷集中结合，工程师就会在傍晚或次日清晨体会到突如其来的断崖式疲惫，进而诱发「下午四五点再续一杯」的恶性循环。
2. **削弱慢波深睡并轻度扰动生物钟**：即便带着残余咖啡因勉强入睡，残留的 A1/A2A 受体阻断依然会压低脑电图中的慢波活动（N3 深睡），增加浅睡 N1 占比，且较高剂量的晚间咖啡因还可通过腺苷信号通路轻度推迟松果体褪黑素起始分泌时间（DLMO）[[2]](https://pmc.ncbi.nlm.nih.gov/articles/PMC9541543/)。

### 1.2 一级消除动力学与 CYP1A2 的 6 倍代谢跨度

咖啡因在人体内几乎不被肾脏原形排出（肾小管会将其绝大部分重吸收），清除限速步骤在肝脏微粒体酶系——其中细胞色素 P450 的 CYP1A2 同工酶单独承担了超过 95% 的初级代谢任务，将咖啡因去甲基化转化为副黄嘌呤（Paraxanthine，约占主产物，自身也具有腺苷拮抗活性）、可可碱与茶碱 [[1]](https://www.ncbi.nlm.nih.gov/books/NBK223808/) [[3]](https://doi.org/10.1124/pr.117.014407)。

在常规饮食剂量下，血浆咖啡因消除近似服从一级指数衰减模型。若在 $`t = 0`$ 时刻摄入有效剂量 $`C_0`$（mg），经过 $`t`$ 小时后体内的残余等效咖啡因量 $`C(t)`$ 为：

$$
C(t) = C_0 \cdot 2^{-t / t_{1/2}}
$$

反过来，若希望单次摄入 $`C_0`$ 在入睡前衰减至某一较低残余目标 $`C_{\text{target}}`$（例如 50 mg 以下），所需的最小提前截止时长为：

$$
t_{\text{cutoff}} = t_{1/2} \cdot \log_2\!\left(\frac{C_0}{C_{\text{target}}}\right)
$$

美国医学研究所（IOM）汇总的经典药代学数据表明，健康非孕期成年人的咖啡因平均血浆半衰期约为 5 小时，但个体间的消除半衰期跨度宽达 1.5 至 9.5 小时（相差超过 6 倍）[[1]](https://www.ncbi.nlm.nih.gov/books/NBK223808/)。Nehlig 在 2018 年《Pharmacological Reviews》的权威综述中，将驱动这一巨大差异的变量拆成药代动力学（代谢快慢）与药效动力学（受体敏感度）两条主线 [[3]](https://doi.org/10.1124/pr.117.014407)：

| 调节因素 | 对咖啡因半衰期 $`t_{1/2}`$ 或敏感度的影响 | 生理机制与工程师自判线索 |
|---|---|---|
| CYP1A2 基因多态性 | 快代谢型约 3–4 h，慢代谢型常达 6–8 h+ | 决定肝脏 95% 咖啡因清除速率 [[3]](https://doi.org/10.1124/pr.117.014407)；同等下午茶有人安睡有人失眠 |
| ADORA2A 受体多态性 | 改变睡前残余咖啡因诱发焦虑与失眠的阈值 | 决定大脑 A2A 受体对同等血药浓度的敏感度 [[3]](https://doi.org/10.1124/pr.117.014407) |
| 吸烟（烟草多环芳烃） | 显著缩短半衰期（清除加速可达约 30%–50%） | 强诱导 CYP1A2 表达 [[1]](https://www.ncbi.nlm.nih.gov/books/NBK223808/) [[3]](https://doi.org/10.1124/pr.117.014407)；戒烟期间若不减咖啡易突发心悸失眠 |
| 口服避孕药（雌激素） | 半衰期可延长至约 1.5–2 倍 | 竞争性抑制 CYP1A2 酶活性 [[1]](https://www.ncbi.nlm.nih.gov/books/NBK223808/) [[3]](https://doi.org/10.1124/pr.117.014407) |
| 妊娠中晚期 | 半衰期大幅延长（晚期常达 9–11 h+） | 激素变化显著下调 CYP1A2，故孕期指南上限收紧至 200 mg/d [[1]](https://www.ncbi.nlm.nih.gov/books/NBK223808/) [[7]](https://pmc.ncbi.nlm.nih.gov/articles/PMC11314177/) |
| 肝功能减退与部分药物 | 显著延长半衰期（如氟伏沙明、环丙沙星） | 强抑制 CYP1A2，联用常规咖啡即可引发明显震颤与失眠 [[3]](https://doi.org/10.1124/pr.117.014407) |

用复算脚本对工程师最常见的一日两杯排班——上午 09:30 一杯 150 mg（双份浓缩或中杯美式）叠加下午 15:00 第二杯 150 mg——进行 23:00 睡前残余精确核算，三档半衰期的差异一目了然：

- **快代谢档（$`t_{1/2} = 4\ \text{h}`$）**：09:30 早杯历经 13.5 小时仅剩 14.5 mg，15:00 午杯历经 8.0 小时剩 37.5 mg，23:00 总残余 52.0 mg；多数快代谢者此时仍能顺利入睡，但深睡占比仍可能受到轻度压缩。
- **健康成人均值档（$`t_{1/2} = 5\ \text{h}`$）**：09:30 早杯剩 23.1 mg，15:00 午杯剩 49.5 mg，23:00 总残余达 72.6 mg——相当于临睡前刚喝下一份意式单倍浓缩。
- **慢代谢档（$`t_{1/2} = 7\ \text{h}`$）**：09:30 早杯剩 39.4 mg，15:00 午杯剩 67.9 mg，23:00 总残余高达 107.3 mg——相当于熄灯前一刻刚灌下一整杯标准手冲咖啡。

如果仅仅把下午那杯取消（只保留 09:30 的 150 mg），到 23:00 时均值档残余就会跌至 23.1 mg、慢代谢档也压到 39.4 mg。更值得警惕的是「17:00 团队下午茶点一杯港式奶茶（170 mg）」的场景：加上早杯 150 mg 后，23:00 残余在均值档高达 97.1 mg，在慢代谢档飙至 133.3 mg（实算输出详见第 5 章）。这也直接解释了为什么「拿同事下午四点喝美式照样倒头就睡的经验套在自己身上」在药代学上完全站不住脚。

![早午两杯各 150 mg 咖啡因到 23:00 最高残留 107 mg](assets/06-caffeine-alcohol-and-sleep-hygiene/fig-02.svg)

### 1.3 循证截止时间与隐藏咖啡因饮品地图

除了单点半衰期推算，临床睡眠医学在 2013 至 2023 年间给出了两项互为印证的硬证据：

- **Drake 等人（J Clin Sleep Med 2013）的居家随机双盲试验**：12 名健康正常睡眠者分别在习惯睡前 0 小时、3 小时和 6 小时服用 400 mg 咖啡因或安慰剂，同时记录主观睡眠日志与便携式客观睡眠监测仪数据 [[4]](https://pmc.ncbi.nlm.nih.gov/articles/PMC3805807/)。结果显示，哪怕在睡前 6 小时（相当于 23:00 睡者在 17:00 服用）摄入，客观监测到的总睡眠时长依然显著减少超过 1 小时（约 1.1–1.2 小时，$`p < 0.05`$）；而受试者主观睡眠日志仅察觉到 41 分钟缩短且未达统计显著（$`p = 0.08`$）[[4]](https://pmc.ncbi.nlm.nih.gov/articles/PMC3805807/)。这揭示了一个对程序员极具迷惑性的现象：即便你觉得「下午喝完晚上照样睡着了」，大脑的客观睡眠深度与总时长其实已经在静默丢包。按 $`t_{1/2} = 5\ \text{h}`$ 复算，17:00 服用 400 mg 到 23:00 仍有 174.1 mg 留在体内，慢代谢档更达 220.8 mg。
- **Gardiner 等人（Sleep Med Rev 2023）的 24 项研究系统综述与荟萃分析**：跨研究汇总显示，咖啡因摄入平均使总睡眠时长减少 45 分钟、睡眠效率下降 7%、入睡潜伏期延长 9 分钟、入睡后清醒时长（WASO）增加 12 分钟，同时浅睡 N1 增加 6.1 分钟（+1.7%）、慢波深睡 N3/N4 减少 11.4 分钟（−1.4%）[[5]](https://doi.org/10.1016/j.smrv.2023.101764)。基于剂量-时间元回归模型，研究者给出了清晰的循证截止线：为避免总睡眠时长缩水，一杯标准咖啡（约 107 mg / 250 ml）宜至少在睡前 8.8 小时喝完（23:00 入睡者对应约 14:10 前），而一份高剂量运动氮泵补剂（217.5 mg）则需提前至少 13.2 小时 [[5]](https://doi.org/10.1016/j.smrv.2023.101764)。

在日常剂量管控上，欧洲食品安全局（EFSA）与美国食品药品监督管理局（FDA）为健康非孕期成年人划定的安全红线一致：全日习惯性总摄入不超过 400 mg/d，单次摄入不超过 200 mg；孕期与哺乳期女性上限收紧至 200 mg/d [[6]](https://pmc.ncbi.nlm.nih.gov/articles/PMC5445139/) [[7]](https://pmc.ncbi.nlm.nih.gov/articles/PMC11314177/)。但在办公区和外卖场景中，许多程序员误以为「只喝了一杯咖啡 + 一杯奶茶」远不到 400 mg，实测数据却屡屡打脸：

| 常见饮品类别 | 实测单份咖啡因参考区间 | 权威实测来源与易踩雷点 |
|---|---|---|
| 连锁外带美式咖啡（中/大杯） | 均值约 143 mg（部分大杯/特浓可达 200–300 mg） | 299 份咖啡实测：外带店均值是自制咖啡的 3 倍，19% 美式样本破 200 mg（全样本 4%，单杯极值 309.4 mg 为卡布奇诺）[[7]](https://pmc.ncbi.nlm.nih.gov/articles/PMC11314177/) |
| 常规滤泡/滴滤现磨咖啡 | 均值约 200 mg（区间 110–380 mg） | 香港食物安全中心（CFS）80 份实测，单杯最高达 380 mg [[8]](https://www.cfs.gov.hk/english/programme/programme_rafs/programme_rafs_fci_01_04_Choice_444.html) |
| 意式浓缩（单/双份）与拿铁 | 单份浓缩均值 97 mg（62–170 mg）；拿铁均值 90 mg（54–140 mg） | 同店同款咖啡在不同日期萃取波动仍很大，双份浓缩拿铁常在 130–180 mg [[8]](https://www.cfs.gov.hk/english/programme/programme_rafs/programme_rafs_fci_01_04_Choice_444.html) |
| 港式茶餐厅丝袜奶茶 | 均值 170 mg（区间 73–220 mg） | 极高隐藏咖啡因重灾区，红茶反复拉茶萃取，一杯常超普通拿铁 [[8]](https://www.cfs.gov.hk/english/programme/programme_rafs/programme_rafs_fci_01_04_Choice_444.html) |
| 台式现摇奶茶 / 鲜奶茶 | 均值 130 mg（区间 100–160 mg） | 很多程序员午后为「戒咖啡」改点鲜奶茶或乌龙轻乳茶，实则同样摄入 100+ mg 咖啡因 [[8]](https://www.cfs.gov.hk/english/programme/programme_rafs/programme_rafs_fci_01_04_Choice_444.html) |
| 自制速溶 / 一茶匙手冲淡咖啡 | 约 23–80 mg | 家庭/工位自冲单杯剂量显著低于商业连锁外带大杯 [[7]](https://pmc.ncbi.nlm.nih.gov/articles/PMC11314177/) |
| 运动氮泵 / 浓功能饮料 | 单份常达 150–250+ mg | 晚间健身前饮用氮泵是典型的「练完精神到凌晨两点」诱因 [[5]](https://doi.org/10.1016/j.smrv.2023.101764) |

对 23:00–23:30 准备入睡的工程师，一条低摩擦的工程默认策略是把全日咖啡因额度收敛到 150–300 mg，将截止线设在 13:30–14:00（慢代谢者或近期失眠者直接提前到 12:00 前），下午三点后若需要手边有一杯温热饮品维持节律，替换为无咖啡因的大麦茶、路易波士茶、淡柠檬水或真正的低因咖啡（Decaf，注意低因并非完全零咖啡因，通常仍含数毫克至十几毫克残余）。

## 第 2 章 · 酒精「假助眠」：GABA 镇静、后半夜反跳与气道塌陷

在技术团队的聚餐文化或高压加班后的独自放松里，睡前喝一两罐精酿啤酒、两杯红酒或一小杯威士忌「帮助入睡」极其常见。主观体验上，喝酒确实让人更快失去意识——但这恰恰是睡眠生理学里最具欺骗性的「镇静≠修复性睡眠」陷阱。把大脑敲晕和让系统进入有序的睡眠周期，在脑电波和神经递质层面上是两件截然不同的事。

### 2.1 双相破坏机制：前半夜强制镇静，后半夜交感反跳

Colrain 等人（Handb Clin Neurol 2014）与 Ebrahim 等人（Alcohol Clin Exp Res 2013）对健康志愿者夜间饮酒睡眠实验的系统回顾，把酒精对单夜睡眠的干扰清晰地划分为前后两半场 [[9]](https://pubmed.ncbi.nlm.nih.gov/23347102/) [[10]](https://pmc.ncbi.nlm.nih.gov/articles/PMC5821259/)：

- **前半夜（血酒精浓度处于高位，约入睡后 0–3.5 小时）**：乙醇作为中枢神经系统抑制剂，能够增强大脑 γ-氨基丁酸 A 型（GABA_A）受体的抑制性突触传递，令丘脑-皮层回路出现超极化并诱发高幅慢波 δ 活动 [[10]](https://pmc.ncbi.nlm.nih.gov/articles/PMC5821259/)。结果是入睡潜伏期缩短、前半夜表面上看起来睡得很「死」、慢波睡眠比例相对上升，但与此同时，脑干 GABA 能中间神经元强力激活了「REM 关闭（REM-off）」通路，导致全夜第一段 REM 睡眠的起始时间在所有测试剂量下都出现显著延迟 [[9]](https://pubmed.ncbi.nlm.nih.gov/23347102/) [[10]](https://pmc.ncbi.nlm.nih.gov/articles/PMC5821259/)。
- **后半夜（乙醇代谢趋近清零，约凌晨 02:00–05:00）**：肝脏乙醇脱氢酶与乙醛脱氢酶以接近零级动力学（恒定速率，健康成人通常约每小时清除 7–10 g 纯乙醇，算例中取约 8 g/h）分解血液中的酒精。一旦血酒精浓度跌回低位，前半夜被人为按住的谷氨酸能兴奋系统与交感神经张力出现补偿性反跳；后半夜睡眠随之高度碎片化，清醒次数与浅睡 N1 占比大幅上升，伴随口渴、盗汗、心率偏高与反复微觉醒 [[9]](https://pubmed.ncbi.nlm.nih.gov/23347102/) [[10]](https://pmc.ncbi.nlm.nih.gov/articles/PMC5821259/)。

用复算脚本估算一位 70 kg 成年程序员在 21:00 晚餐饮酒后的清除时间点：摄入约 28 g 纯乙醇（按美标 14 g/杯计为 2 标准杯，折合两罐 350 ml 5% 啤酒，剂量为 0.40 g/kg）按 8 g/h 清除大约需要 3.5 小时，恰好在次日凌晨 00:30 至 02:00 前后清零并进入后半夜反跳期；若聚餐喝到约 60 g 纯乙醇（按国际常见 12 g/杯计约 5 标准杯，剂量为 0.86 g/kg），清除耗时达 7.5 小时，整个后半夜直到天亮都处于酒精代谢产物乙醛、利尿脱水与交感反跳的叠加冲击中。

### 2.2 剂量-效应真相：低剂量就已损 REM，高剂量才缩入睡时间

许多工程师会为自己辩护：「我不喝醉，就睡前小酌一两杯微醺一下，总归利大于弊吧？」Gardiner 等人于 2025 年发表在《Sleep Medicine Reviews》的最新系统综述与荟萃分析（汇总 27 项健康成人睡前饮酒实验），用严格的剂量-效应曲线否定了「小酌助眠划算」的幻想 [[11]](https://doi.org/10.1016/j.smrv.2024.102030)：

- **低剂量（$`\le 0.50\ \text{g/kg}`$，70 kg 成人约 2 标准杯）**：已经明确出现 REM 睡眠起始延迟与 REM 总时长缩减，但此时甚至还观测不到显著的入睡潜伏期缩短效应——也就是说，喝两杯酒往往还没换来「更快入睡」，却先赔掉了负责程序性记忆整合与情绪去敏的 REM 睡眠 [[11]](https://doi.org/10.1016/j.smrv.2024.102030)。
- **高剂量（$`\ge 0.85\ \text{g/kg}`$，70 kg 成人约 5 标准杯）**：此时才观测到入睡潜伏期（SOL）和进入 N3 潜伏期的明显缩短，但代价是 REM 睡眠剥夺进一步加剧，后半夜觉醒与次日宿醉认知滑坡呈级联放大 [[11]](https://doi.org/10.1016/j.smrv.2024.102030)。

此外，酒精的镇静作用极易产生生理耐受：连续数周依靠睡前饮酒入睡后，原来的 1–2 杯很快失去催眠效果，迫使饮酒者不断加量以维持同等镇静感，而一旦停饮又会遭遇数晚严重的戒断性反跳失眠，滑向「失眠—借酒—耐受加量—更重失眠」的依赖闭环 [[10]](https://pmc.ncbi.nlm.nih.gov/articles/PMC5821259/)。同时别忘了 [HLT-03](./03-dining-out-and-workday-eating.md) 与 [HLT-04](./04-metabolic-risks-fatty-liver-and-uric-acid.md) 提到的代谢代价：乙醇不仅提供 7 kcal/g 热量并暂停肝脏脂肪氧化，还直接抑制肾脏尿酸排泄并诱发甘油三酯上升。

### 2.3 上气道肌张力下降：把良性打鼾推向睡眠呼吸暂停

对于超重、颈围偏粗或平日就偶有打鼾的程序员，睡前饮酒还叠加了一层极易被忽视的呼吸风险。酒精对咽喉部上气道扩张肌（如颏舌肌）具有选择性肌松效应，在仰卧睡眠时令软腭与舌根更易向后塌陷，同时钝化大脑对低氧和高碳酸血症的觉醒反射，延长每一次呼吸暂停的持续时间。

Simou 等人（Sleep Med 2018）纳入 21 项流行病学对照研究的系统综述与荟萃分析给出了定量风险评估：较高水平的饮酒使成年人发生阻塞性睡眠呼吸暂停（OSA）的风险显著上升 25%（相对风险 RR = 1.25，95% CI: 1.13–1.38，$`p < 0.0001`$），且该关联在不同研究设计和酒精定义口径下保持稳健 [[12]](https://pmc.ncbi.nlm.nih.gov/articles/PMC5840512/)。如果一名程序员平时只在饮酒夜被伴侣抱怨「呼噜声震天且中途憋气数秒后突然喘醒」，次日早晨口干头痛、白天开会不可控打瞌睡，这既说明酒精正在触发上气道塌陷，也是前往呼吸与睡眠门诊筛查 OSA 的重要线索。

![酒精前半夜镇静假助眠，后半夜反跳觉醒并压制 REM](assets/06-caffeine-alcohol-and-sleep-hygiene/fig-03.svg)

因此，从睡眠工程视角看，酒精不具备作为助眠工具的正收益；如果遇到无法回避的社交聚餐饮酒，止损原则有三：将饮酒截止时间尽量提前至睡前 3–4 小时以上、把总量压在低剂量以下（能不喝则用无醇啤酒或苏打水替代）、每喝一杯酒同步补一杯白水以缓冲利尿脱水与次日晨起头痛。

## 第 3 章 · 深夜编码的认知高唤醒与 30–60 分钟关机坡道

戒掉了下午茶咖啡，晚上也滴酒未沾，为什么不少工程师依然在 23:30 钻进被窝后两眼发亮、翻来覆去一小时睡不着？排查完化学干扰后，下一个高发故障源藏在神经系统的「停机流程」里——很多程序员试图对大脑执行 `kill -9` 硬关机。

### 3.1 为什么关掉 IDE 立刻躺下会失眠：高唤醒模型拆解

写代码、排查线上并发死锁或评审复杂架构设计，本质上是对前额叶工作记忆、背外侧执行控制网络与交感神经系统的持续高强度调用。当工程师在 22:55 刚刚提交一个修复补丁、盯着 CI 流水线变绿或还在思考一个偶发边界条件，23:00 就直接关灯上床，身体虽然水平躺下，但神经内分泌与皮层电活动仍停留在「生产值班」状态。

Dieter Riemann 等人在 2010 年《Sleep Medicine Reviews》发表的经典综述中，整合了自主神经、神经内分泌、脑电高频 β/γ 活动与神经影像学证据，提出了现代睡眠医学的核心病理框架——失眠高唤醒模型（Hyperarousal Model）[[13]](https://doi.org/10.1016/j.smrv.2009.04.002)。模型指出，失眠不仅表现为夜间脑电高频唤醒偏高与交感心率居高不下，更由三类维持因子把偶发睡不着固化成长期顽疾：

1. **认知反刍（Cognitive Rumination）**：大脑在安静黑暗的环境里缺乏外部输入，立刻把未解决的线上 bug、明早评审会的话术或绩效焦虑拉回前台循环重播，甚至开始焦虑「已经 00:40 了，明天早会肯定没精神」，形成二次焦虑回路。
2. **条件性觉醒联结（Conditioned Arousal）**：连续几十个夜晚在床上刷手机工作群、想代码逻辑、盯着闹钟生闷气，大脑就会通过巴甫洛夫经典条件反射把「床垫 + 枕头 + 关灯」与「清醒、挫败、战斗状态」牢牢绑定。许多程序员都有过这种诡异体验：晚上 22:30 在客厅沙发上困得眼皮打架，一走回卧室躺上床瞬间精神抖擞——这正是床已经成为条件性觉醒触发器的典型信号 [[13]](https://doi.org/10.1016/j.smrv.2009.04.002)。
3. **维持性代偿行为**：昨晚没睡好，今晚就提前两小时上床「抢睡」、次日早上赖床补觉或下午猛灌咖啡，反而进一步摊薄夜间睡眠驱动压（Process S），把失眠锁死在系统里。

### 3.2 睡前 5 分钟外置工作记忆：Scullin (2018) PSG 试验

面对「脑子里塞满明天要干的活、怕忘了反复过电影」的典型程序员入睡障碍，心理学家 Michael Scullin 团队在 2018 年《Journal of Experimental Psychology: General》上做了一项设计极巧的实验室多导睡眠图（PSG）随机对照试验 [[14]](https://pmc.ncbi.nlm.nih.gov/articles/PMC5758411/)。

研究招募了 57 名 18 至 30 岁健康成年人在受控睡眠实验室过夜（固定熄灯时间约 22:24–22:28），在临睡前安排 5 分钟纸笔写作任务，并将受试者随机分为两组：
- **明日待办清单组（To-Do List，$`N = 28`$）**：写下未来几天需要记住并完成的未竟任务；
- **已完成事项组（Completed List，$`N = 29`$）**：写下过去几天已经完成的工作与事项。

整夜金标准 PSG 脑电记录给出了非常清晰的结果：写明日待办清单组的客观入睡潜伏期平均为 15.82 分钟（SD 14.07），而写已完成事项组平均为 25.09 分钟（SD 15.94）——仅仅 5 分钟的纸笔外置，就让待办组平均快了 9.27 分钟（约 9 分钟）入睡（$`t(55) = 2.32,\ p = 0.02,\ d = 0.63`$）[[14]](https://pmc.ncbi.nlm.nih.gov/articles/PMC5758411/)。更有意思的是剂量相关性分析：在明日待办组内部，清单条目写得越具体细致（如具体到哪个接口、哪一步验证），入睡速度反而越快；而在已完成组里，写得越细反而呈现入睡更慢的反向趋势（回忆过去的工作细节可能顺带勾起对后续遗留问题的联想）[[14]](https://pmc.ncbi.nlm.nih.gov/articles/PMC5758411/)。

从认知工程角度理解，这一结果非常直观：人类工作记忆就像容量极小的易失性内存（RAM），遇到尚未持久化的重要任务，大脑后台会不断运行「防遗忘轮询线程」（蔡格尼克效应），阻止皮层降频进入 N1/N2；把明日任务具体写到纸上，相当于对大脑执行了一次优雅的 `checkpoint + flush to disk`，向执行控制网络发送「状态已安全落盘，明早开机直接恢复现场」的信号，前额叶得以放心卸载。

### 3.3 设计一套低摩擦的 30–60 分钟「关机坡道」

正如高并发数据库停服前需要先摘流量、排空在途请求、刷脏页再停进程，大脑从深度编码切换到 N1 入睡同样需要一条 30 至 60 分钟的平滑降载坡道（Wind-down Ramp）。结合 [HLT-05](./05-sleep-architecture-and-circadian-rhythm.md) 的光线与体温机制以及本篇的高唤醒卸载证据，推荐按以下四步执行：

1. **T − 60 分钟（逻辑硬切）**：停止写新代码、不合并高风险 PR、不读争论性技术群消息或财经情绪新闻。如确需处理晚间值班，则把真正的坡道起点顺延到事务彻底收尾后，而非边回消息边躺床。
2. **T − 45 分钟（5 分钟纸笔 Brain Dump）**：在书桌（不要在床上）用纸质便签写下明早开工的前 3 至 5 个具体可执行动作——精确到「核对 `order_service` 超时重试日志」「补完 PR #42 边界单测」这一颗粒度，写完合上笔记本。优先使用纸笔，防止打开手机备忘录时顺手点进即时通讯或信息流。
3. **T − 30 分钟（感官与体温降载）**：将房间照明切至低照度暖色台灯（远离顶灯冷白光），冲一次温水澡或泡脚以促外周血管扩张、借后续散热带走核心体温，随后在卧室外的椅子或微暗客厅阅读轻松纸质书、听平缓音频或做 5 分钟慢速延长呼气放松（详见 [HLT-14](./14-stress-physiology-and-burnout-prevention.md) 的生理叹息与呼吸练习）。特别避开「躺在床上刷短视频当放松」的假恢复——高对比度近距强光叠加算法多巴胺刺激会持续延长入睡潜伏期。
4. **T − 0 分钟（仅在困倦时入场 + 20 分钟熔断）**：感到眼皮发沉、哈欠连连时再上床；把手机充电线移出床头伸手可及范围，闹钟表盘扣下避免反复看表算时间。如果躺下后感觉超过约 20 分钟仍大脑清醒，立刻执行下一章的刺激控制熔断，起身离开床铺到暗光区做单调低刺激活动，待困意回来再重进卧室。

![关机坡道配 5 分钟明日待办可平均快 9 分钟入睡](assets/06-caffeine-alcohol-and-sleep-hygiene/fig-04.svg)

## 第 4 章 · 慢性失眠一线协议 CBT-I 与褪黑素循证边界

对于偶尔因为上线冲刺或下午误喝奶茶造成的 1–2 晚急性睡不好，做好前三章的化学截断与关机坡道通常就能在几天内自愈。但如果入睡困难、夜间易醒或早醒每周出现 3 次以上、持续超过 3 个月并伴随显著日间疲劳与注意力下降，就进入了临床「慢性失眠障碍（Chronic Insomnia Disorder）」的范畴。此时最常见的错误做法有三种：硬背「睡前喝热牛奶、卧室点香薰」等零散睡眠卫生偏方、网购 5 mg 甚至 10 mg 褪黑素软糖当糖吃，或者自行找熟人开安眠药长期吞服。

现代循证医学对成人慢性失眠给出了高度一致的全球共识。美国医师学会（ACP 2016）临床实践指南明确给出强推荐（中等质量证据）：所有成人慢性失眠患者均以失眠认知行为疗法（Cognitive Behavioral Therapy for Insomnia，CBT-I）作为初始一线治疗；仅在单独 CBT-I 疗效不足时，才由临床医生与患者共享决策、权衡获益与不良反应后考虑短期联用处方药物 [[15]](https://pubmed.ncbi.nlm.nih.gov/27136449/)。美国睡眠医学会（AASM 2021）行为与心理治疗指南同样给予多组件 CBT-I 最高级别的「强推荐（STRONG）」，同时罕见地给出了一条反向建议：不建议将「单纯睡眠卫生（Sleep Hygiene）」作为成人慢性失眠的单组件治疗方案 [[16]](https://pmc.ncbi.nlm.nih.gov/articles/PMC7853203/)。

### 4.1 为什么单纯「睡眠卫生」治不好慢性失眠

很多程序员看到这里会惊讶：不喝咖啡、卧室调暗、睡前不看手机，难道不管用吗？答案需要分场景看：睡眠卫生对于预防健康人的偶发睡眠波动非常有效，但一旦大脑已经形成慢性失眠的条件性高唤醒和低效卧床习惯，单靠优化卧室环境和戒咖啡，就像只给一台已经死锁的服务器擦拭机箱灰尘——外部卫生变好了，但「上床就清醒焦虑」的条件反射和「躺 9 小时只睡 6 小时」的碎片化睡眠驱动压并没有被重置。因此，AASM 2021 指南与 2023 年《Lancet》HABIT 随机对照试验均证实，单纯发放睡眠卫生手册的疗效显著劣于结构化 CBT-I 或核心行为组件 [[16]](https://pmc.ncbi.nlm.nih.gov/articles/PMC7853203/) [[18]](https://doi.org/10.1016/S0140-6736%2823%2900683-9)。

### 4.2 多组件 CBT-I 的五大核心工程模块

标准的面授或数字化多组件 CBT-I 通常为期 4 至 8 周，由以下五个相互协同的模块构成，其中前两项（刺激控制与睡眠限制）是撬动生理改变效应量最大的核心引擎 [[16]](https://pmc.ncbi.nlm.nih.gov/articles/PMC7853203/) [[17]](https://pubmed.ncbi.nlm.nih.gov/26054060/)：

1. **刺激控制疗法（Stimulus Control Therapy，SCT）——重建「床 = 睡眠」单向路由**：
   - 床只用于睡眠与亲密接触，绝不在床上写代码、回工作消息、吃外卖、看剧或争吵；
   - 只有真正感到困倦时才上床，不为了「凑够 8 小时」在毫无睡意时提前硬躺；
   - 上床后若估测约 15–20 分钟仍未入睡（不要盯表精确计时，凭主观感觉即可），果断离开床铺与卧室，在暗淡暖光下做极其单调低刺激的事（如翻阅平淡的纸质散文），直到重新出现明显困意再回床，整夜可重复执行；
   - 无论昨晚实际睡了几小时，每天固定同一时间起床（锚定 Process C），且白天尽量不靠长午睡透支夜间 Process S。
2. **睡眠限制疗法（Sleep Restriction Therapy，SRT）——压缩低效卧床，推高睡眠效率 SE ≥ 85%**：
   - 慢性失眠者常陷入「怕睡不够→越早躺下→醒着翻腾越久→睡眠越碎」的悖论。衡量睡眠紧实度的核心工程指标是睡眠效率（Sleep Efficiency，SE）：

$$
\text{SE} = \frac{\text{实际总睡眠时长（TST）}}{\text{在床总时长（TIB）}} \times 100\%
$$

   - 睡眠限制的操作像一次受控的「限流提纯」：先连续记录 14 天睡眠日志算出基线平均实际睡眠时长（TST），锁定每天固定起床时间（例如 07:00），将初始规定的在床总时长（TIB）设为等于基线平均 TST（设置不可突破的安全底线：TIB 绝不低于 5.0 小时 / 300 分钟，以防过度剥夺引发安全隐患）。
   - 短暂压缩卧床窗口会迅速推高晚间腺苷睡眠驱动压（Process S），让原本碎片化的睡眠在几天至两周内被压紧成高连续性的整块睡眠。此后每周复核过去 5–7 天日志的均值睡眠效率，按清晰的状态机规则滴定窗口：
     - 周均 $`\text{SE} \ge 85\%`$（部分临床方案在 85%–89% 扩张 +15 分钟、≥ 90% 扩张 +15 至 +30 分钟）：将上床时间提前 15 分钟（起床时间固定不动）；
     - 周均 $`80\% \le \text{SE} < 85\%`$：保持当前卧床窗口不变，继续巩固一周；
     - 周均 $`\text{SE} < 80\%`$：将卧床窗口回调收紧 15 分钟，但始终守住 ≥ 5.0 小时底线。
   - **安全禁忌提示**：睡眠限制实施前 1–2 周可能出现短暂日间困倦加剧；存在双相情感障碍（睡眠剥夺可能诱发躁狂）、癫痫、重度日间嗜睡、未治疗阻塞性睡眠呼吸暂停或需要从事长途驾驶/高危机械作业的个体，切勿自行激进压缩睡眠窗口，需在睡眠专科医师或认证 CBT-I 治疗师监护下调整。
3. **认知重构（Cognitive Restructuring）——拆解灾难化睡眠信念**：
   - 识别并检验程序员高频出现的非理性睡眠信念，例如「今晚没睡满 8 小时，明天评审肯定搞砸」「半夜醒来一次就等于整晚白睡了」。用历史日志实证替代灾难化想象——事实上，绝大多数人在偶发睡 5–6 小时的次日依然能靠代偿完成核心工作，而真正消耗次日精力的，往往是凌晨躺在床上因恐惧失眠产生的持续交感紧张。
4. **放松训练（Relaxation Training）——直接下调交感与肌张力**：
   - 配合渐进式肌肉放松（PMR）、腹式慢呼吸（延长呼气时间激活迷走神经）或正念身体扫描，降低睡前骨骼肌紧绷与心率，建议先在白天非睡前时段练习熟练，再迁移到晚间关机坡道。
5. **睡眠卫生教育（Sleep Hygiene）——清除环境与化学噪声底座**：
   - 统筹落实第 1–2 章与 [HLT-05](./05-sleep-architecture-and-circadian-rhythm.md) 的基础参数：咖啡因截止线、避免睡前饮酒与尼古丁、卧室凉爽（约 18–20 °C）安静遮光、晨间户外光照锚定与规律日间活动。睡眠卫生单打独斗力不从心，但在多组件 CBT-I 里是不可或缺的底层支撑。

![睡眠限制先压卧床推高 SE 至 85%，再逐周放宽](assets/06-caffeine-alcohol-and-sleep-hygiene/fig-05.svg)

### 4.3 褪黑素补充剂的循证边界：是「授时时钟」而非「安眠药」

在程序员的床头柜里，跨境电商买来的 5 mg 或 10 mg 褪黑素软糖几乎是标配。然而，绝大多数人误解了它的药理定位——褪黑素（Melatonin）是松果体在黑暗环境下分泌的内源性昼夜节律激素，它的生理角色是向全身外周生物钟广播「天黑了」的相位信号（Chronobiotic / Zeitgeber），并不像苯二氮䓬类或 Z 类药物那样直接强力压制中枢觉醒系统。

综合四项权威临床证据，褪黑素的真实收益与使用红线极为清晰：

1. **对原发性慢性失眠的绝对收益很小，AASM 不作推荐**：Ferracioli-Oda 等人（PLoS One 2013）汇总 19 项 RCT（1,683 名受试者）的荟萃分析显示，相比安慰剂，褪黑素对原发性睡眠障碍仅使入睡潜伏期平均缩短 7.06 分钟（95% CI: 4.37–9.75，$`p < 0.001`$）、总睡眠时长仅增加 8.25 分钟（95% CI: 1.74–14.75，$`p = 0.013`$）、主观睡眠质量改善幅度为轻度（SMD = 0.22）[[19]](https://pmc.ncbi.nlm.nih.gov/articles/PMC3656905/)。基于临床获益微弱及证据质量有限，AASM 2017 年成人慢性失眠药物治疗临床指南（Sateia 等）明确提出建议：临床医生不将褪黑素（以及苯海拉明、曲唑酮、色氨酸、缬草等）用于成人入睡困难型或睡眠维持困难型慢性失眠的常规治疗 [[20]](https://pmc.ncbi.nlm.nih.gov/articles/PMC5263087/)。
2. **真正的循证主场是昼夜相位延迟与跨时区倒时差**：AASM 2015 年内源性昼夜节律睡眠-觉醒障碍指南（Auger 等）对「按时机服用的褪黑素」治疗睡眠相位延迟障碍（DSWPD，即典型顽固晚睡晚起型夜猫子）和非 24 小时节律障碍给出了明确正向背书 [[21]](https://pmc.ncbi.nlm.nih.gov/articles/PMC4582061/)。而在跨时区场景下，Herxheimer 与 Petrie 的 Cochrane 系统综述（10 项 RCT）发现，跨越 5 个及以上时区（尤其东飞）时，在目的地目标睡前（22:00–24:00）服用褪黑素可显著减轻时差反应，需治数（NNT）低至 2；且 0.5 mg 至 5 mg 的有效率相近，超过 5 mg 并无额外收益，反而若服药时机选错（如白天过早服用）会引发困倦并延迟节律适应 [[23]](https://pubmed.ncbi.nlm.nih.gov/12076414/)。
3. **市售保健品品控波动惊人，盲目高剂量存在隐蔽风险**：Erland 与 Saxena（J Clin Sleep Med 2017）采用超高效液相色谱-质谱对市面上 31 款常见商业褪黑素补充剂（涵盖胶囊、液体、咀嚼片）进行实测，结果令人警醒：实际褪黑素含量相对标签宣称值偏差高达 −83% 至 +478%，超过 71% 的产品未能落在标签值 ±10% 误差带内，同一产品不同批次间的波动最高达 465%；更棘手的是，26%（8/31）的样本检出了受控神经递质血清素（5-羟色胺，含量 1 至 75 μg）[[22]](https://pmc.ncbi.nlm.nih.gov/articles/PMC5263083/)。

因此，如果程序员确实处于跨时区出差（详见 [HLT-07](./07-oncall-shift-and-circadian-recovery.md)）或阶段性纠正晚睡相位延迟（DSWPD），合理用法是选择具备第三方质检认证（如 USP Verified 等）的极简片剂，从 0.5 至 3 mg 低剂量起步，在目标睡前 1–2 小时（相位大幅提前时按指南在习惯睡前数小时）定时短期使用，并同步配合次日晨间强户外光；若存在癫痫病史、正在服用华法林等抗凝药，或处于妊娠/哺乳期，使用前需先咨询执业医师 [[23]](https://pubmed.ncbi.nlm.nih.gov/12076414/)。切勿在 01:00 睡不着时临时吞一把 10 mg 软糖，超大剂量易导致次日晨起宿醉样昏沉与多梦，还会把次夜的昼夜相位拨乱。

![慢性失眠首选 CBT-I，褪黑素仅适合相位调节](assets/06-caffeine-alcohol-and-sleep-hygiene/fig-06.svg)

## 第 5 章 · 典型场景与临床/流行病学证据：从咖啡因与 HABIT 试验到程序员排障推演

前四章拆解了咖啡因药代曲线、酒精双相破坏、编码认知高唤醒以及 CBT-I 与褪黑素的循证分工。本章先汇总支撑这些决策的五组一手临床试验与荟萃分析，再通过一组完整的程序员个人算例，把双杯咖啡核算和 6 周睡眠限制滴定落实到精确的时钟与分钟上。

### 5.1 【临床/队列证据】咖啡因截止时间、酒精剂量分化与睡前待办多导睡眠图证据

1. **睡前 0 / 3 / 6 小时 400 mg 咖啡因居家双盲试验（Drake et al., J Clin Sleep Med 2013）**：纳入 12 名健康正常睡眠者，随机交叉在习惯睡前 0 h、3 h、6 h 给予 400 mg 咖啡因或安慰剂 [[4]](https://pmc.ncbi.nlm.nih.gov/articles/PMC3805807/)。客观便携睡眠监测证实三个时间点均产生统计学显著的睡眠破坏（全部 $`p < 0.05`$），即便在睡前 6 小时服用，客观总睡眠时长仍减少超过 1 小时（约 1.1–1.2 小时）；然而受试者在 6 小时条件下的主观日记仅报告减少 41 分钟（$`p = 0.08`$），说明依赖自我感觉来判断下午咖啡是否影响睡眠存在高度漏报风险 [[4]](https://pmc.ncbi.nlm.nih.gov/articles/PMC3805807/)。
2. **咖啡因与酒精对后续睡眠影响的两项系统综述（Gardiner et al., Sleep Med Rev 2023 & 2025）**：在 2023 年纳入 24 项研究的咖啡因荟萃分析中，咖啡因使总睡眠减少 45 分钟、睡眠效率降 7%、入睡潜伏期增 9 分钟、WASO 增 12 分钟、N3/N4 慢波深睡减 11.4 分钟，提出 107 mg 咖啡至少睡前 8.8 小时、217.5 mg 运动补剂至少睡前 13.2 小时的定量截止线 [[5]](https://doi.org/10.1016/j.smrv.2023.101764)。在 2025 年纳入 27 项研究的酒精荟萃分析中，团队进一步揭示酒精呈清晰剂量-效应关系：低剂量（$`\le 0.50\ \text{g/kg}`$，约 2 标准杯）即已延迟并缩减 REM 睡眠，而缩短入睡潜伏期与 N3 潜伏期要到高剂量（$`\ge 0.85\ \text{g/kg}`$，约 5 标准杯）才显现，且高剂量同步恶化 REM 剥夺 [[11]](https://doi.org/10.1016/j.smrv.2024.102030)。配合 Simou 等人（2018，21 项对照研究）的荟萃结果，较高饮酒量还将阻塞性睡眠呼吸暂停风险推高 25%（RR = 1.25，95% CI: 1.13–1.38）[[12]](https://pmc.ncbi.nlm.nih.gov/articles/PMC5840512/)。
3. **睡前 5 分钟写作任务的 PSG 随机试验（Scullin et al., J Exp Psychol Gen 2018）**：57 名 18–30 岁健康成人在受控睡眠实验室接受整夜多导睡眠图监测，睡前 5 分钟随机分配写明日待办清单（$`N = 28`$）或近期已完成事项（$`N = 29`$）[[14]](https://pmc.ncbi.nlm.nih.gov/articles/PMC5758411/)。客观 PSG 显示待办清单组平均入睡潜伏期为 15.82 分钟，显著快于已完成事项组的 25.09 分钟（快约 9.3 分钟，$`p = 0.02,\ d = 0.63`$），且待办写得越具体，入睡速度越快 [[14]](https://pmc.ncbi.nlm.nih.gov/articles/PMC5758411/)。

### 5.2 【临床/队列证据】慢性失眠 CBT-I 荟萃分析与英国基层医疗 HABIT 随机试验

1. **面授多组件 CBT-I 20 项 RCT 荟萃分析（Trauer et al., Ann Intern Med 2015）**：纳入 20 项针对成人原发性慢性失眠的随机对照试验（共 1,162 名受试者，女性占 64%，平均年龄 56 岁），干预方案均至少包含认知治疗、刺激控制、睡眠限制、睡眠卫生与放松训练中的三项 [[17]](https://pubmed.ncbi.nlm.nih.gov/26054060/)。治疗结束后，CBT-I 相对无活性对照使睡眠日志测得的入睡潜伏期（SOL）缩短 19.03 分钟（95% CI: 14.12–23.93）、入睡后清醒时长（WASO）减少 26.00 分钟（95% CI: 15.48–36.52）、睡眠效率（SE）提升 9.91 个百分点（95% CI: 8.09%–11.73%）、总睡眠时长增加 7.61 分钟（95% CI: −0.51–15.74），且获益在后续随访节点呈现延续趋势，全程无药物耐受或不良事件报告 [[17]](https://pubmed.ncbi.nlm.nih.gov/26054060/)。
2. **英国基层医疗 4 次睡眠限制疗法大型实用随机对照试验（HABIT，Kyle et al., Lancet 2023）**：针对完整 CBT-I 临床资源稀缺的现实瓶颈，英国 35 家基层诊所招募 642 名慢性失眠障碍成人（平均年龄 55.4 岁），按 1:1 随机分入「4 次护士指导的睡眠限制疗法 + 睡眠卫生手册」（$`n = 321`$）或「单纯睡眠卫生手册」（$`n = 321`$），主要终点为 6 个月时的失眠严重指数量表（ISI）得分 [[18]](https://doi.org/10.1016/S0140-6736%2823%2900683-9)。结果显示，6 个月随访时睡眠限制组平均 ISI 降至 10.9 分（SD 5.5），显著优于单纯睡眠卫生组的 13.9 分（SD 5.2），校正均值差达 −3.05 分（95% CI: −3.83 至 −2.28，$`p < 0.0001`$，效应量 Cohen's $`d = -0.74`$），每获得一个质量调整生命年（QALY）的增量成本仅 2,076 英镑（在 20,000 英镑阈值下具 95.3% 成本效益概率），且两组未出现与干预相关的严重不良事件 [[18]](https://doi.org/10.1016/S0140-6736%2823%2900683-9)。这一里程碑试验直接验证了即便只抓住「睡眠限制」这一个高杠杆核心组件，效果也远超单纯背诵睡眠卫生建议。

### 5.3 【示意】32 岁慢代谢程序员两杯咖啡核算与 6 周 CBT-I 睡眠限制滴定

以下为按机制构造的示意场景，数字为算例，全部数值均由标准库复算脚本直接输出，读者可代入个人作息时间与睡眠日志数据重算。

**场景 A：一日咖啡因排班对比与截止线计算（目标入睡时间 23:00）**

一名 32 岁服务端开发工程师（体重 70 kg），工作日习惯上午 09:30 喝一杯中杯冰美式（约 150 mg 咖啡因），下午 15:00 犯困时再补一杯美式（150 mg）或 17:00 随团队点一杯港式丝袜奶茶（按香港 CFS 实测均值计 170 mg）。不同排班与代谢速度下，23:00 熄灯时刻体内残余咖啡因的精确对照如下：

| 排班方案 | 总摄入量 | 快代谢 $`t_{1/2}=4\ \text{h}`$（23:00 残余） | 均值代谢 $`t_{1/2}=5\ \text{h}`$（23:00 残余） | 慢代谢 $`t_{1/2}=7\ \text{h}`$（23:00 残余） |
|---|---|---|---|---|
| 09:30 早杯 150 mg + 15:00 午杯 150 mg | 300 mg | 52.0 mg（早 14.5 + 午 37.5） | 72.6 mg（早 23.1 + 午 49.5） | 107.3 mg（早 39.4 + 午 67.9） |
| 09:30 早杯 150 mg + 13:00 提前午杯 150 mg | 300 mg | 41.0 mg | 60.6 mg | 95.1 mg |
| 仅 09:30 早杯 150 mg（戒下午含因饮品） | 150 mg | 14.5 mg | 23.1 mg | 39.4 mg |
| 09:30 早杯 150 mg + 17:00 港式奶茶 170 mg | 320 mg | 74.6 mg | 97.1 mg | 133.3 mg |
| 对照：Drake (2013) 17:00 单次 400 mg | 400 mg | 141.4 mg | 174.1 mg | 220.8 mg |

再从反向截止时间公式 $`t_{\text{cutoff}} = t_{1/2} \cdot \log_2(C_0 / 50)`$ 核对单杯降至 50 mg 以下所需的提前量：
- 若喝一杯 107 mg 常规咖啡，快 / 均 / 慢三档分别需提前 4.4 h、5.5 h、7.7 h；
- 若喝一杯 150 mg 中杯美式，三档分别需提前 6.3 h、7.9 h、11.1 h（对慢代谢者而言，23:00 入睡意味着 11:54 之后就不再续杯）；
- 若健身前喝一份 217.5 mg 氮泵，三档分别需提前 8.5 h、10.6 h、14.8 h，与 Gardiner (2023) 荟萃分析给出的 13.2 小时截止线高度呼应 [[5]](https://doi.org/10.1016/j.smrv.2023.101764)。

**场景 B：慢性低效卧床程序员的 6 周 CBT-I 睡眠限制滴定**

这名工程师近 4 个月持续出现入睡难与凌晨醒后难续睡。连续记录 14 天睡眠日志后，基线均值呈现典型的「久躺低效」画像：每晚 23:00 上床、次日 07:30 起床（在床总时长 TIB = 510 分钟 / 8.5 小时），平均耗时 50 分钟才入睡（SOL = 50 分钟），夜间累计清醒 100 分钟（WASO = 100 分钟），实际总睡眠时长仅 360 分钟（TST = 6.0 小时），基线睡眠效率 SE = 360 / 510 × 100% = 70.6%（远低于 85% 健康紧实线）。

在排除阻塞性睡眠呼吸暂停、重度抑郁或双相障碍等需优先专科处理的红旗后，他在保持咖啡因 13:00 截止、晚间零酒精与 45 分钟关机坡道（含 5 分钟纸笔明日待办）的基础上，锁定每天固定 07:00 起床，启动 CBT-I 睡眠限制与刺激控制协议：初始处方 TIB = 基线 TST = 360 分钟（6.0 小时，高于 300 分钟 / 5.0 小时安全底线），即初始上床窗口定为 01:00–07:00。

| 阶段 | 处方卧床窗口（TIB） | 周均实际睡眠（TST） | 周均睡眠效率（SE） | 滴定判定与动作 |
|---|---|---|---|---|
| 基线（14 天均值） | 23:00–07:30（510 min / 8.50 h） | 360 min（6.00 h） | 70.6% | 启动限制：缩至基线 TST 360 min |
| 第 1 周 | 01:00–07:00（360 min / 6.00 h） | 315 min（5.25 h） | 87.5% | SE ≥ 85% → 下周提前 15 min 上床 |
| 第 2 周 | 00:45–07:00（375 min / 6.25 h） | 330 min（5.50 h） | 88.0% | SE ≥ 85% → 下周提前 15 min 上床 |
| 第 3 周（版本发布高压） | 00:30–07:00（390 min / 6.50 h） | 325 min（5.42 h） | 83.3% | 80% ≤ SE < 85% → 保持窗口不变 |
| 第 4 周 | 00:30–07:00（390 min / 6.50 h） | 345 min（5.75 h） | 88.5% | SE ≥ 85% → 下周提前 15 min 上床 |
| 第 5 周 | 00:15–07:00（405 min / 6.75 h） | 360 min（6.00 h） | 88.9% | SE ≥ 85% → 下周提前 15 min 上床 |
| 第 6 周 | 00:00–07:00（420 min / 7.00 h） | 375 min（6.25 h） | 89.3% | SE ≥ 85% → 第 7 周扩至 23:45–07:00（7.25 h） |

可以看到整个 6 周轨迹里两个非常关键的心理与工程节点：第一，第 1–2 周虽然白天的确会略感困倦，实际总睡眠暂时略低于 6 小时，但高涨的 Process S 迅速把躺在床上清醒煎熬的时间从 150 分钟压到了 45 分钟以内，睡眠效率一举跨过 87%；第二，第 3 周遇到项目高压波动、SE 回落至 83.3% 时，状态机既没有盲目扩窗，也没有恐慌回退，而是平稳保持一周待稳态恢复，第 6 周结束时实际睡眠增至 375 分钟且 SE 稳定在 89.3%（较基线提升 18.7 个百分点），后续再按 15 分钟步长温和回探至个人自然舒适的 7.25–7.5 小时窗口即可。

## 第 6 章 · Runbook：程序员咖啡因截止线、入睡排障与 CBT-I 自检清单

把全篇药代动力学与 CBT-I 协议压缩成一套按优先级分层的日常排障清单。建议从第 1–4 项化学与行为降噪开始，若连续两周仍存在显著入睡或维持困难，再启动第 7–11 项日志观测与 CBT-I 流程。

- [ ] **摸底个人全日咖啡因总量**：连续 3 个工作日记录全部含咖啡因饮品（外带咖啡、茶餐厅/台式奶茶、浓茶、可乐、能量饮料、氮泵），核对总量不超过 400 mg/d、单次不超过 200 mg（孕期/哺乳期 ≤ 200 mg/d）。
- [ ] **设定硬性咖啡因截止线**：按目标入睡时间倒推至少 8–9 小时停喝咖啡与浓茶（23:00 入睡对应 14:00–14:30 前）；若自判属慢代谢敏感型或正服口服避孕药，将截止线进一步提前至 12:00 前，下午切换无因饮品。
- [ ] **封堵下午茶隐藏奶茶陷阱**：将港式丝袜奶茶（均值 170 mg）与台式鲜奶茶（均值 130 mg）视同中大杯美式计入咖啡因配额，14:00 后改点无茶底果饮、大麦茶、纯气泡水或真正低因饮品。
- [ ] **取消「睡前小酌助眠」路径**：停止把啤酒、葡萄酒或烈酒当作入睡辅助；确有社交聚餐饮酒时，尽量在睡前 3–4 小时以上收尾、控制在低剂量以内，并同步等比补水；若饮酒夜出现响亮打鼾或呼吸憋醒，尽快预约睡眠门诊排查 OSA。
- [ ] **部署 30–60 分钟关机坡道**：在目标睡前 60 分钟停止写代码、调 bug 与刷工作群消息；在睡前 30 分钟切换低照度暖光并降低卧室温度至约 18–20 °C，手机充电位迁出床头伸手范围。
- [ ] **执行 5 分钟纸笔明日待办倾倒**：睡前 45 分钟在书桌用纸质便签写下明早开工的 3–5 项具体动作（颗粒度到具体文件/接口/任务），不写「今天做完了什么」或自我检讨流水，写完合本离开工作区。
- [ ] **严格执行刺激控制与 20 分钟离床熔断**：只把床用于睡眠与亲密接触，绝不在床上办公或刷信息流；仅在明显困倦时上床，若躺下约 20 分钟仍清醒且伴烦躁，果断离床去暗光区看平淡纸书，待困意回来再躺回，同时扣下时钟不看几点。
- [ ] **连续 14 天记睡眠日志算出真实 SE**：每天晨起花 1 分钟记录昨晚关灯时间、估测入睡耗时、夜醒累计时长与最终离床时间，计算 14 天均值 TST、TIB 与睡眠效率 SE；若 SE 持续低于 85% 且困扰已超 3 个月，启动多组件 CBT-I（可寻求医院睡眠科、认证治疗师或循证数字化 CBT-I 课程）。
- [ ] **睡眠限制严守固定起床与 5 小时安全底线**：实施睡眠限制时，每日（含周末）固定起床锚点不漂移，初始与回缩后的在床窗口 TIB 绝不低于 5.0 小时（300 分钟），按周均 SE（≥85% 扩 +15 min、80%–84.9% 维持、<80% 缩 −15 min）平滑滴定；双相障碍、癫痫或高危驾驶者先经专科医生评估。
- [ ] **把褪黑素放回「相位调节」正确抽屉**：不将褪黑素作为原发性慢性失眠的日常安眠药长期吞服；仅在跨 ≥5 时区出差倒时差或配合光照纠正明确晚睡相位延迟（DSWPD）时，选用第三方质检认证的 0.5–3 mg 低剂量片剂按时机短期使用。
- [ ] **警惕「戒烟 / 换药」触发的隐形咖啡因过量**：启动戒烟或开始服用口服避孕药、氟伏沙明、环丙沙星等抑制 CYP1A2 的处方药时，主动将原有咖啡量减半并前移截止线，防止血药浓度翻倍诱发突发失眠与心悸。
- [ ] **设置睡眠专科与精神科转诊红旗**：若出现夜间打鼾伴呼吸暂停或晨起窒息感、睡眠中腿部强烈不适抽动（不宁腿综合征）、不可控日间猝睡、持续超过 2 周的显著情绪低落或广泛焦虑（见 [HLT-15](./15-mental-health-screening-and-help-seeking.md) PHQ-9/GAD-7 自筛），或规范执行行为干预 4–6 周后失眠仍严重影响安全与功能，及时前往三甲医院睡眠医学中心或精神心理科完成多导睡眠图与医学评估。

## 延伸阅读

- **睡眠双过程底座与光线授时**：本篇的咖啡因腺苷拮抗、关机坡道暖光与睡眠限制均建立在 Process S / Process C 与 90 分钟睡眠架构之上，建议回看 [HLT-05｜作息与睡眠｜睡眠架构与昼夜节律：双过程模型、深睡恢复与光线锚点](./05-sleep-architecture-and-circadian-rhythm.md)。
- **夜间告警与跨时区恢复**：当夜间 P0 故障或跨洋会议打断整夜睡眠时，如何用 10–20 分钟战略小睡、咖啡小睡与 T+0/T+8/T+16 协议避免「双夜连环崩」，接着读 [HLT-07｜作息与睡眠｜熬夜、On-Call 与跨时区恢复：止损协议、战略小睡与社会时差](./07-oncall-shift-and-circadian-recovery.md)。
- **饮品热量与酒精代谢风险**：奶茶奶盖与晚间饮酒除扰乱睡眠外，如何叠加推高热量盈余、脂肪肝与血尿酸，参见 [HLT-03｜代谢与饮食｜外食、食堂与聚餐实战：烹调增量、饮品陷阱与 13 类场景点菜](./03-dining-out-and-workday-eating.md) 与 [HLT-04｜代谢与饮食｜程序员代谢四高自救：脂肪肝逆转、高尿酸痛风与血脂血压干预](./04-metabolic-risks-fatty-liver-and-uric-acid.md)。
- **压力控制面与焦虑抑郁分诊**：若慢性失眠背后叠加了长期 HPA 轴过载、职业倦怠或临床焦虑抑郁症状，参见 [HLT-14｜心理与体检｜压力生理与职业倦怠：HPA 轴、HRV 指标与循证减压微协议](./14-stress-physiology-and-burnout-prevention.md) 与 [HLT-15｜心理与体检｜心理健康自筛与专业求助：焦虑抑郁边界、PHQ-9/GAD-7 与就医路径](./15-mental-health-screening-and-help-seeking.md)。
- **命令行一键复算与兄弟书稿**：本篇咖啡因指数衰减与睡眠效率计算公式将汇总入 [HLT-18｜索引｜健康算术速查与 tools/arith.py 命令行计算器](./18-health-arithmetic-and-calculator.md)；对生产环境 On-Call 值班制度与告警降噪工程感兴趣的读者可对照 [SRE-RunBook](https://zyaochen.github.io/sre-runbook/)，想进一步了解一阶指数衰减背后的数学结构可对照 [程序员的数学思维](https://zyaochen.github.io/programmer-math-thinking/)。

## 参考文献

[1] Institute of Medicine (US) Committee on Military Nutrition Research. Pharmacology of Caffeine. In: Caffeine for the Sustainment of Mental Task Performance: Formulations for Military Operations (2001) [https://www.ncbi.nlm.nih.gov/books/NBK223808/](https://www.ncbi.nlm.nih.gov/books/NBK223808/)

[2] Reichert CF, Deboer T, Landolt HP. Adenosine, caffeine, and sleep-wake regulation: state of the science and perspectives. J Sleep Res (2022) [https://pmc.ncbi.nlm.nih.gov/articles/PMC9541543/](https://pmc.ncbi.nlm.nih.gov/articles/PMC9541543/)

[3] Nehlig A. Interindividual Differences in Caffeine Metabolism and Factors Driving Caffeine Consumption. Pharmacol Rev (2018) [https://doi.org/10.1124/pr.117.014407](https://doi.org/10.1124/pr.117.014407)

[4] Drake C, Roehrs T, Shambroom J, Roth T. Caffeine effects on sleep taken 0, 3, or 6 hours before going to bed. J Clin Sleep Med (2013) [https://pmc.ncbi.nlm.nih.gov/articles/PMC3805807/](https://pmc.ncbi.nlm.nih.gov/articles/PMC3805807/)

[5] Gardiner C, Weakley J, Burke LM, et al. The effect of caffeine on subsequent sleep: A systematic review and meta-analysis. Sleep Med Rev (2023) [https://doi.org/10.1016/j.smrv.2023.101764](https://doi.org/10.1016/j.smrv.2023.101764)

[6] Temple JL, Bernard C, Lipshultz SE, et al. The Safety of Ingested Caffeine: A Comprehensive Review. Front Psychiatry (2017) [https://pmc.ncbi.nlm.nih.gov/articles/PMC5445139/](https://pmc.ncbi.nlm.nih.gov/articles/PMC5445139/)

[7] Wierzejska RE, Gielecińska I. Evaluation of the Caffeine Content in Servings of Popular Coffees in Terms of Its Safe Intake—Can We Drink 3–5 Cups of Coffee per Day, as Experts Advise? Nutrients (2024) [https://pmc.ncbi.nlm.nih.gov/articles/PMC11314177/](https://pmc.ncbi.nlm.nih.gov/articles/PMC11314177/)

[8] Centre for Food Safety (Hong Kong) & Consumer Council. Caffeine Content in Coffee and Milk Tea Prepared in Local Food Premises (2013) [https://www.cfs.gov.hk/english/programme/programme_rafs/programme_rafs_fci_01_04_Choice_444.html](https://www.cfs.gov.hk/english/programme/programme_rafs/programme_rafs_fci_01_04_Choice_444.html)

[9] Ebrahim IO, Shapiro CM, Williams AJ, Fenwick PB. Alcohol and sleep I: effects on normal sleep. Alcohol Clin Exp Res (2013) [https://pubmed.ncbi.nlm.nih.gov/23347102/](https://pubmed.ncbi.nlm.nih.gov/23347102/)

[10] Colrain IM, Nicholas CL, Baker FC. Alcohol and the sleeping brain. Handb Clin Neurol (2014) [https://pmc.ncbi.nlm.nih.gov/articles/PMC5821259/](https://pmc.ncbi.nlm.nih.gov/articles/PMC5821259/)

[11] Gardiner C, Weakley J, Burke LM, et al. The effect of alcohol on subsequent sleep in healthy adults: A systematic review and meta-analysis. Sleep Med Rev (2025) [https://doi.org/10.1016/j.smrv.2024.102030](https://doi.org/10.1016/j.smrv.2024.102030)

[12] Simou E, Britton J, Leonardi-Bee J. Alcohol and the risk of sleep apnoea: a systematic review and meta-analysis. Sleep Med (2018) [https://pmc.ncbi.nlm.nih.gov/articles/PMC5840512/](https://pmc.ncbi.nlm.nih.gov/articles/PMC5840512/)

[13] Riemann D, Spiegelhalder K, Feige B, et al. The hyperarousal model of insomnia: a review of the concept and its evidence. Sleep Med Rev (2010) [https://doi.org/10.1016/j.smrv.2009.04.002](https://doi.org/10.1016/j.smrv.2009.04.002)

[14] Scullin MK, Krueger ML, Ballard HK, Pruett N, Bliwise DL. The effects of bedtime writing on difficulty falling asleep: A polysomnographic study comparing to-do lists and completed activity lists. J Exp Psychol Gen (2018) [https://pmc.ncbi.nlm.nih.gov/articles/PMC5758411/](https://pmc.ncbi.nlm.nih.gov/articles/PMC5758411/)

[15] Qaseem A, Kansagara D, Forciea MA, Cooke M, Denberg TD (ACP). Management of Chronic Insomnia Disorder in Adults: A Clinical Practice Guideline From the American College of Physicians. Ann Intern Med (2016) [https://pubmed.ncbi.nlm.nih.gov/27136449/](https://pubmed.ncbi.nlm.nih.gov/27136449/)

[16] Edinger JD, Arnedt JT, Bertisch SM, et al. (AASM). Behavioral and psychological treatments for chronic insomnia disorder in adults: an American Academy of Sleep Medicine clinical practice guideline. J Clin Sleep Med (2021) [https://pmc.ncbi.nlm.nih.gov/articles/PMC7853203/](https://pmc.ncbi.nlm.nih.gov/articles/PMC7853203/)

[17] Trauer JM, Qian MY, Doyle JS, Rajaratnam SMW, Cunnington D. Cognitive Behavioral Therapy for Chronic Insomnia: A Systematic Review and Meta-analysis. Ann Intern Med (2015) [https://pubmed.ncbi.nlm.nih.gov/26054060/](https://pubmed.ncbi.nlm.nih.gov/26054060/)

[18] Kyle SD, Siriwardena AN, Espie CA, et al. Clinical and cost-effectiveness of nurse-delivered sleep restriction therapy for insomnia in primary care (HABIT): a pragmatic, superiority, open-label, randomised controlled trial. Lancet (2023) [https://doi.org/10.1016/S0140-6736%2823%2900683-9](https://doi.org/10.1016/S0140-6736%2823%2900683-9)

[19] Ferracioli-Oda E, Qawasmi A, Bloch MH. Meta-analysis: melatonin for the treatment of primary sleep disorders. PLoS One (2013) [https://pmc.ncbi.nlm.nih.gov/articles/PMC3656905/](https://pmc.ncbi.nlm.nih.gov/articles/PMC3656905/)

[20] Sateia MJ, Buysse DJ, Krystal AD, Neubauer DN, Heald JL (AASM). Clinical Practice Guideline for the Pharmacologic Treatment of Chronic Insomnia in Adults: An American Academy of Sleep Medicine Clinical Practice Guideline. J Clin Sleep Med (2017) [https://pmc.ncbi.nlm.nih.gov/articles/PMC5263087/](https://pmc.ncbi.nlm.nih.gov/articles/PMC5263087/)

[21] Auger RR, Burgess HJ, Emens JS, et al. (AASM). Clinical Practice Guideline for the Treatment of Intrinsic Circadian Rhythm Sleep-Wake Disorders: An Update for 2015. J Clin Sleep Med (2015) [https://pmc.ncbi.nlm.nih.gov/articles/PMC4582061/](https://pmc.ncbi.nlm.nih.gov/articles/PMC4582061/)

[22] Erland LAE, Saxena PK. Melatonin Natural Health Products and Supplements: Presence of Serotonin and Significant Variability of Melatonin Content. J Clin Sleep Med (2017) [https://pmc.ncbi.nlm.nih.gov/articles/PMC5263083/](https://pmc.ncbi.nlm.nih.gov/articles/PMC5263083/)

[23] Herxheimer A, Petrie KJ. Melatonin for the prevention and treatment of jet lag. Cochrane Database Syst Rev (2002) [https://pubmed.ncbi.nlm.nih.gov/12076414/](https://pubmed.ncbi.nlm.nih.gov/12076414/)

---

上一篇：[HLT-05｜作息与睡眠｜睡眠架构与昼夜节律：双过程模型、深睡恢复与光线锚点](./05-sleep-architecture-and-circadian-rhythm.md) · [目录](./README.md) · 下一篇：[HLT-07｜作息与睡眠｜熬夜、On-Call 与跨时区恢复：止损协议、战略小睡与社会时差](./07-oncall-shift-and-circadian-recovery.md)

/* Pure-JS health arithmetic engine for the Programmer's Health Workbench.
 * Mathematical parity with tools/arith.py (verified by automated cross-test).
 * Zero dependencies; works in both browser (window.HealthCalc) and CommonJS/ESM.
 */
(function (root, factory) {
  if (typeof module === 'object' && module.exports) {
    module.exports = factory();
  } else {
    root.HealthCalc = factory();
  }
}(typeof self !== 'undefined' ? self : this, function () {
  'use strict';

  const KCAL_TO_KJ = 4.184;
  const KCAL_PER_KG_ADIPOSE = 7700.0;
  const HALL_SLOPE_KCAL_PER_KG = 100.0 / KCAL_TO_KJ;
  const CHOL_MMOL_TO_MGDL = 38.67;
  const CR_MGDL_TO_UMOL = 88.4;
  const NA_MW = 22.990;
  const NACL_MW = 58.443;
  const NA_TO_SALT_EXACT = NACL_MW / NA_MW;
  const ECF_NA_MMOL_PER_L = 140.0;
  const LB_TO_KG = 0.45359237;

  const HANSRAJ_KNOTS = [
    [0, 11.0],
    [15, 27.0],
    [30, 40.0],
    [45, 49.0],
    [60, 60.0],
  ];

  const COMPENDIUM_ACTIVITIES = [
    { name: '休闲共享单车通勤 (<16 km/h)', code: '01010', met: 4.0, category: '中等' },
    { name: '通勤/午间快走 (5.6-6.3 km/h)', code: '17200', met: 4.8, category: '中等' },
    { name: '居家全身体感健身 (中高强)', code: '22280', met: 5.0, category: '中等' },
    { name: '羽毛球双打/单打', code: '15030', met: 5.5, category: '中等' },
    { name: '慢速自由泳往返', code: '18240', met: 5.8, category: '中等' },
    { name: '中等通勤/公路车骑行 (16-19 km/h)', code: '01020', met: 6.8, category: '剧烈' },
    { name: '公园/跑步机慢跑', code: '12020', met: 7.5, category: '剧烈' },
    { name: '慢速节律跳绳 (<100 次/分)', code: '15552', met: 8.3, category: '剧烈' },
  ];

  const PHQ9_QUESTIONS = [
    '做事时提不起劲或没有兴趣',
    '感到心情低落、沮丧或绝望',
    '入睡困难、睡不安稳或睡眠过多',
    '感觉疲倦或没有活力',
    '食欲不振或吃太多',
    '觉得自己很糟，或觉得自己很失败，让自己或家人失望',
    '对事物专注有困难（例如读代码、看文档或看视频）',
    '动作或说话缓慢到别人察觉，或相反地坐立不安、烦躁爱动',
    '有不如死掉或用某种方式伤害自己的念头',
  ];

  const GAD7_QUESTIONS = [
    '感觉紧张、焦虑或急切',
    '不能够停止或控制担忧',
    '对各种各样的事情担忧过多',
    '很难放松下来',
    '由于不安而无法静坐',
    '变得容易烦恼或急躁',
    '感到似乎将有可怕的事情发生而害怕',
  ];

  function roundTo(val, digits) {
    const f = Math.pow(10, digits);
    return Math.round((val + Number.EPSILON) * f) / f;
  }

  function parseClock(hhmm) {
    const parts = String(hhmm || '').trim().split(':');
    if (parts.length !== 2) return null;
    const h = Number(parts[0]);
    const m = Number(parts[1]);
    if (!Number.isInteger(h) || !Number.isInteger(m) || h < 0 || h > 23 || m < 0 || m > 59) {
      return null;
    }
    return h + m / 60.0;
  }

  function fmtClock(hourFloat) {
    const mod = ((hourFloat % 24) + 24) % 24;
    const mins = Math.floor(mod * 60 + 0.5) % (24 * 60);
    const h = Math.floor(mins / 60);
    const m = mins % 60;
    return `${String(h).padStart(2, '0')}:${String(m).padStart(2, '0')}`;
  }

  function formatDurationHours(hours) {
    const totalSec = hours * 3600;
    if (hours >= 1.0) {
      let h = Math.floor(hours);
      let m = Math.floor((hours - h) * 60 + 0.5);
      if (m === 60) { h += 1; m = 0; }
      return m > 0 ? `${h} h ${String(m).padStart(2, '0')} min` : `${h} h`;
    }
    if (totalSec >= 60.0) {
      let m = Math.floor(totalSec / 60);
      let s = Math.floor(totalSec - m * 60 + 0.5);
      if (s === 60) { m += 1; s = 0; }
      return s > 0 ? `${m} min ${String(s).padStart(2, '0')} s` : `${m} min`;
    }
    return `${totalSec.toFixed(1)} s`;
  }

  // 1. Checkup & Metabolic Triage (HLT-04 / HLT-16)
  function ckdEpi2021Cr(scrUmol, age, sex) {
    const scrMgDl = scrUmol / CR_MGDL_TO_UMOL;
    const kappa = sex === 'female' ? 0.7 : 0.9;
    const alpha = sex === 'female' ? -0.241 : -0.302;
    const sexFactor = sex === 'female' ? 1.012 : 1.0;
    const ratio = scrMgDl / kappa;
    return (
      142.0 *
      Math.pow(Math.min(ratio, 1.0), alpha) *
      Math.pow(Math.max(ratio, 1.0), -1.200) *
      Math.pow(0.9938, age) *
      sexFactor
    );
  }

  function ckdEpi2021CrCys(scrUmol, scysMgL, age, sex) {
    const scrMgDl = scrUmol / CR_MGDL_TO_UMOL;
    const kappa = sex === 'female' ? 0.7 : 0.9;
    const alpha = sex === 'female' ? -0.219 : -0.144;
    const sexFactor = sex === 'female' ? 0.963 : 1.0;
    const rCr = scrMgDl / kappa;
    const rCys = scysMgL / 0.8;
    return (
      135.0 *
      Math.pow(Math.min(rCr, 1.0), alpha) *
      Math.pow(Math.max(rCr, 1.0), -0.544) *
      Math.pow(Math.min(rCys, 1.0), -0.323) *
      Math.pow(Math.max(rCys, 1.0), -0.778) *
      Math.pow(0.9961, age) *
      sexFactor
    );
  }

  function calcCheckup(p) {
    const out = { metrics: [], flags: [] };
    const age = Number(p.age);
    const sex = p.sex === 'female' ? 'female' : 'male';

    if (p.scr > 0 && age > 0) {
      const egfrCr = roundTo(ckdEpi2021Cr(p.scr, age, sex), 1);
      const egfrCys = p.scys > 0 ? roundTo(ckdEpi2021CrCys(p.scr, p.scys, age, sex), 1) : null;
      const effective = egfrCys !== null ? egfrCys : egfrCr;
      let status = 'ok';
      let summary = '肾小球滤过率处于常规区间';
      if (effective < 60) {
        status = 'alert';
        summary = '低于 60，建议结合尿蛋白 (UACR) 到肾内科复查';
      } else if (effective < 90) {
        status = 'warn';
        summary = egfrCys === null
          ? '60-89 轻度偏低，若肌量高或近期练力量可加查胱抑素 C 鉴别'
          : '60-89 区间，建议结合尿常规与 UACR 纵向随访';
      }
      out.egfr = { egfrCr, egfrCys, scrMgDl: roundTo(p.scr / CR_MGDL_TO_UMOL, 2), status, summary };
      out.metrics.push({
        label: egfrCys !== null ? 'eGFR (肌酐+胱抑素C)' : 'eGFRcr (CKD-EPI 2021)',
        value: `${effective}`,
        unit: 'mL/min/1.73m²',
        status,
        note: summary,
        ratio: Math.min(1, Math.max(0, (effective - 30) / 90)),
        link: './notes/16-annual-checkup-decoding-and-biomarkers/',
      });
    }

    if (p.tc > 0 && p.ldl > 0 && p.hdl > 0 && p.tg > 0) {
      const nonHdl = roundTo(p.tc - p.hdl, 2);
      const remnant = roundTo(Math.max(0, p.tc - p.ldl - p.hdl), 2);
      const tgHdl = roundTo(p.tg / p.hdl, 2);
      let lStatus = 'ok';
      let lNote = 'non-HDL-C 与甘油三酯处于较理想范围';
      if (p.tg >= 5.6 || p.ldl >= 4.9) {
        lStatus = 'alert';
        lNote = p.tg >= 5.6
          ? '空腹 TG >= 5.6 mmol/L 存在急性胰腺炎风险，建议尽快心内/内分泌专科评估'
          : 'LDL-C >= 4.9 mmol/L，建议心内科评估家族性高胆固醇与用药指征';
      } else if (nonHdl >= 4.1 || p.ldl >= 3.4 || p.tg >= 1.7) {
        lStatus = 'warn';
        lNote = '血脂偏高或存在残粒胆固醇抬升，可先控精制碳水/饱和脂/酒 3 个月后复查';
      }
      out.lipids = {
        nonHdl,
        nonHdlMgdl: roundTo(nonHdl * CHOL_MMOL_TO_MGDL, 1),
        remnant,
        tgHdl,
        status: lStatus,
        note: lNote,
      };
      out.metrics.push({
        label: 'non-HDL-C / 残粒胆固醇 / TG÷HDL',
        value: `${nonHdl} / ${remnant} / ${tgHdl}`,
        unit: 'mmol/L',
        status: lStatus,
        note: lNote,
        ratio: Math.min(1, nonHdl / 5.5),
        link: './notes/04-metabolic-risks-fatty-liver-and-uric-acid/',
      });
    }

    if (p.ast > 0 && p.alt > 0 && p.plt > 0 && age > 0) {
      const fib4 = roundTo((age * p.ast) / (p.plt * Math.sqrt(p.alt)), 2);
      let fStatus = 'ok';
      let fNote = '< 1.3，低纤维化风险（65 岁以下可排除进展期纤维化）';
      if (fib4 > 2.67) {
        fStatus = 'alert';
        fNote = '> 2.67，高风险区间，建议消化/肝病科评估与 FibroScan 检查';
      } else if (fib4 >= 1.3) {
        fStatus = 'warn';
        fNote = '1.3-2.67 不确定区，建议结合超声或肝弹性成像复核';
      }
      if (p.alt > 80) {
        fStatus = 'alert';
        fNote = `ALT ${p.alt} U/L 已高于上限 2 倍（FIB-4 = ${fib4}），先排除检前剧烈运动/饮酒/用药并专科复查`;
      } else if (p.alt > 40 && fStatus === 'ok') {
        fStatus = 'warn';
        fNote = `ALT ${p.alt} U/L 轻度升高（FIB-4 = ${fib4}），常见于脂肪肝或检前熬夜运动，建议 4-12 周复查`;
      }
      out.fib4 = { fib4, status: fStatus, note: fNote };
      out.metrics.push({
        label: 'FIB-4 肝纤维化初筛 / ALT',
        value: `${fib4} / ${p.alt}`,
        unit: 'U/L',
        status: fStatus,
        note: fNote,
        ratio: Math.min(1, fib4 / 3.2),
        link: './notes/04-metabolic-risks-fatty-liver-and-uric-acid/',
      });
    }

    if (p.fpg > 0) {
      let gStatus = 'ok';
      let gNote = '空腹血糖处于正常范围 (< 6.1 mmol/L)';
      if (p.fpg >= 7.0) {
        gStatus = 'alert';
        gNote = '>= 7.0 mmol/L 达糖尿病诊断切点，建议尽快去内分泌科加查 HbA1c 与 OGTT';
      } else if (p.fpg >= 6.1) {
        gStatus = 'warn';
        gNote = '6.1-6.9 mmol/L 属空腹血糖受损（糖前期），建议加查 HbA1c 并配合控重与餐后步行';
      } else if (p.fpg >= 5.6) {
        gStatus = 'warn';
        gNote = '5.6-6.0 mmol/L 为 ADA 偏高灰区，留意 3 年纵向趋势';
      }
      out.metrics.push({
        label: '空腹血糖 (FPG)',
        value: `${p.fpg}`,
        unit: 'mmol/L',
        status: gStatus,
        note: gNote,
        ratio: Math.min(1, Math.max(0, (p.fpg - 3.5) / 5.0)),
        link: './notes/02-macronutrients-and-glycemic-control/',
      });
    }

    if (p.ua > 0) {
      let uStatus = 'ok';
      let uNote = '血尿酸 <= 420 μmol/L，常规范围';
      if (p.ua > 540) {
        uStatus = 'alert';
        uNote = '> 540 μmol/L，建议风湿免疫科评估启动降尿酸治疗（指南干预切点）';
      } else if (p.ua > 420) {
        uStatus = 'warn';
        uNote = '> 420 μmol/L 高尿酸血症；优先控含糖果糖饮品、啤酒与浓肉汤，不误戒豆腐蔬菜';
      }
      out.metrics.push({
        label: '血尿酸 (SUA)',
        value: `${p.ua}`,
        unit: 'μmol/L',
        status: uStatus,
        note: uNote,
        ratio: Math.min(1, Math.max(0, (p.ua - 200) / 420)),
        link: './notes/04-metabolic-risks-fatty-liver-and-uric-acid/',
      });
    }

    if (p.sbp > 0 && p.dbp > 0) {
      let bStatus = 'ok';
      let bNote = '血压 < 120/80 mmHg，理想区间';
      if (p.sbp >= 180 || p.dbp >= 120) {
        bStatus = 'alert';
        bNote = '>= 180/120 mmHg 属高血压危象区间，如伴胸痛/头痛/气促请立即急诊';
      } else if (p.sbp >= 140 || p.dbp >= 90) {
        bStatus = 'alert';
        bNote = '>= 140/90 mmHg，建议连续 7 天居家早晚静坐测压，持续偏高及时心内科评估';
      } else if (p.sbp >= 120 || p.dbp >= 80) {
        bStatus = 'warn';
        bNote = '正常高值 / 血压偏高区，外食减钠与每周 150 分钟有氧收益明显';
      }
      out.metrics.push({
        label: '血压 (SBP / DBP)',
        value: `${p.sbp} / ${p.dbp}`,
        unit: 'mmHg',
        status: bStatus,
        note: bNote,
        ratio: Math.min(1, Math.max(0, (p.sbp - 90) / 90)),
        link: './notes/04-metabolic-risks-fatty-liver-and-uric-acid/',
      });
    }

    const alerts = out.metrics.filter(m => m.status === 'alert').length;
    const warns = out.metrics.filter(m => m.status === 'warn').length;
    if (alerts > 0) {
      out.overall = { status: 'alert', title: `${alerts} 项触及专科复查线`, detail: '先带原始化验单预约对应专科确认，同时排除检前熬夜、饮酒或剧烈运动造成的假升高。' };
    } else if (warns > 0) {
      out.overall = { status: 'warn', title: `${warns} 项处于偏高或灰区`, detail: '多属可逆代谢或采样波动区间，重点看 3-5 年纵向趋势并在 3 个月后同条件复查。' };
    } else {
      out.overall = { status: 'ok', title: '所填核心指标均在常规区间', detail: '建议保存本次数值做纵向基线，关注逐年漂移而非单次箭头。' };
    }
    return out;
  }

  // 2. Caffeine Kinetics & Social Jetlag (HLT-05 / 06 / 07)
  function calcCaffeine(doses, bedtimeStr, halfLifeH, targetMg) {
    const bedH = parseClock(bedtimeStr);
    const hl = Math.max(1.5, Number(halfLifeH) || 5.0);
    const tgt = Number(targetMg) || 50.0;
    const valid = (doses || []).filter(d => parseClock(d.time) !== null && Number(d.mg) > 0);
    const totalIntake = roundTo(valid.reduce((s, d) => s + Number(d.mg), 0), 1);

    function evalAt(targetClockH, hLife) {
      let tot = 0;
      const breakdown = [];
      for (const d of valid) {
        const h = parseClock(d.time);
        const dt = ((targetClockH - h) % 24 + 24) % 24;
        const rem = Number(d.mg) * Math.pow(2.0, -dt / hLife);
        breakdown.push({ time: d.time, mg: Number(d.mg), elapsedH: roundTo(dt, 2), residualMg: roundTo(rem, 1) });
        tot += rem;
      }
      return { totalMg: roundTo(tot, 1), breakdown };
    }

    const primary = evalAt(bedH, hl);
    const sensitivity = {
      '4h': evalAt(bedH, 4.0).totalMg,
      '5h': evalAt(bedH, 5.0).totalMg,
      '7h': evalAt(bedH, 7.0).totalMg,
    };

    const refDose = valid.length ? Number(valid[valid.length - 1].mg) : 150.0;
    const leadH = refDose <= tgt ? 0 : hl * Math.log2(refDose / tgt);
    const cutoffClock = fmtClock(bedH - leadH);

    // Build 20-hour curve from 07:00 to 27:00 (next day 03:00), step 0.25h
    const curve = [];
    const startH = 7.0;
    const endH = 27.0;
    const bedRel = bedH < startH ? bedH + 24.0 : bedH;
    for (let t = startH; t <= endH + 1e-6; t += 0.25) {
      let c = 0;
      for (const d of valid) {
        let dh = parseClock(d.time);
        if (dh < startH) dh += 24.0;
        if (t >= dh) {
          c += Number(d.mg) * Math.pow(2.0, -(t - dh) / hl);
        }
      }
      curve.push({ t, mg: roundTo(c, 1) });
    }

    return {
      bedtime: bedtimeStr,
      bedRel,
      halfLifeH: hl,
      totalIntake,
      exceeds400: totalIntake > 400.0,
      bedtimeResidualMg: primary.totalMg,
      breakdown: primary.breakdown,
      sensitivity,
      cutoffLeadHours: roundTo(leadH, 2),
      latestCutoff: cutoffClock,
      targetMg: tgt,
      curve,
    };
  }

  function calcSocialJetlag(workSleep, workWake, freeSleep, freeWake) {
    const ws = parseClock(workSleep);
    const ww = parseClock(workWake);
    const fs = parseClock(freeSleep);
    const fw = parseClock(freeWake);
    if ([ws, ww, fs, fw].some(x => x === null)) return null;
    const durW = ((ww - ws) % 24 + 24) % 24;
    const msw = (ws + durW / 2) % 24;
    const durF = ((fw - fs) % 24 + 24) % 24;
    const msf = (fs + durF / 2) % 24;
    const rawDiff = Math.abs(((msf - msw) % 24 + 24) % 24);
    const deltaMs = Math.min(rawDiff, 24 - rawDiff);
    const status = deltaMs >= 2.0 ? 'alert' : (deltaMs >= 1.0 ? 'warn' : 'ok');
    return {
      durWorkH: roundTo(durW, 2),
      durFreeH: roundTo(durF, 2),
      msw: fmtClock(msw),
      msf: fmtClock(msf),
      deltaMsH: roundTo(deltaMs, 2),
      deltaMsMin: roundTo(deltaMs * 60, 0),
      status,
      label: deltaMs >= 2.0 ? '偏高 (>=2 h，接近每周跨 2 个时区)' : (deltaMs >= 1.0 ? '轻度偏大 (1-2 h)' : '节律稳定 (<1 h)'),
    };
  }

  // 3. Diet Budget & Overnight Scale-Jump Split (HLT-01 / 02 / 03)
  function calcDietBudget(p) {
    const sex = p.sex === 'female' ? 'female' : 'male';
    const age = Number(p.age);
    const height = Number(p.height);
    const weight = Number(p.weight);
    const pal = Number(p.pal) || 1.45;
    const deficit = Number(p.deficit) || 400;
    const weeks = Number(p.weeks) || 12;
    const proteinPerKg = Number(p.proteinPerKg) || 1.4;
    const bodyFat = p.bodyFat > 0 && p.bodyFat < 70 ? Number(p.bodyFat) : null;

    const hM = height / 100.0;
    const bmi = roundTo(weight / (hM * hM), 2);
    const bmiCn = bmi < 18.5 ? '偏瘦' : (bmi < 24 ? '正常' : (bmi < 28 ? '超重' : '肥胖'));
    const msj = 10.0 * weight + 6.25 * height - 5.0 * age + (sex === 'male' ? 5.0 : -161.0);
    const km = bodyFat !== null ? 370.0 + 21.6 * weight * (1.0 - bodyFat / 100.0) : null;
    const tdee = msj * pal;
    const tdee145 = msj * 1.45;
    const safeHi = tdee - 300.0;
    const safeLo = Math.max(msj, tdee - 500.0);

    const days = weeks * 7;
    const staticKg = (deficit * days) / KCAL_PER_KG_ADIPOSE;
    const steadyKg = deficit / HALL_SLOPE_KCAL_PER_KG;
    const hallKg = steadyKg * (1.0 - Math.pow(2.0, -days / 365.0));

    const proteinG = roundTo(weight * proteinPerKg, 1);
    const weeklyTarget = roundTo((safeHi >= msj ? (safeLo + safeHi) / 2 : tdee) * 7, 0);

    // Overnight feast water split
    const surplus = Number(p.feastSurplus) || 800;
    const extraGlyc = Number(p.extraGlycogen) || 250;
    const extraNa = Number(p.extraSodium) || 3000;
    const maxFatKg = surplus / KCAL_PER_KG_ADIPOSE;
    const glycWaterKg = (extraGlyc * 4.0) / 1000.0;
    const ecfKg = ((extraNa / NA_MW) / ECF_NA_MMOL_PER_L) * 0.59;
    const giKg = 0.25;
    const totalJump = maxFatKg + glycWaterKg + ecfKg + giKg;

    return {
      bmi,
      bmiCn,
      bmrMsj: roundTo(msj, 1),
      bmrKm: km !== null ? roundTo(km, 1) : null,
      tdee: roundTo(tdee, 1),
      tdee145: roundTo(tdee145, 1),
      safeLo: roundTo(safeLo, 1),
      safeHi: roundTo(safeHi, 1),
      belowBmrWarning: safeHi < msj,
      weeklyTarget,
      proteinG,
      proteinPerMeal: roundTo(proteinG / 3, 1),
      staticLossKg: roundTo(staticKg, 2),
      hallLossKg: roundTo(hallKg, 2),
      hallSteadyKg: roundTo(steadyKg, 2),
      feastSplit: {
        maxFatKg: roundTo(maxFatKg, 3),
        glycWaterKg: roundTo(glycWaterKg, 2),
        ecfKg: roundTo(ecfKg, 2),
        giKg,
        totalJumpKg: roundTo(totalJump, 2),
        nonFatPct: roundTo(((totalJump - maxFatKg) / totalJump) * 100, 1),
      },
      saltExactG: roundTo((extraNa / 1000.0) * NA_TO_SALT_EXACT, 2),
    };
  }

  // 4. Ergonomics & Noise Dose (HLT-10 / 11 / 12)
  function hansrajLoadKg(angleDeg) {
    const a = Math.min(60, Math.max(0, Number(angleDeg) || 0));
    for (let i = 0; i < HANSRAJ_KNOTS.length - 1; i++) {
      const [a0, l0] = HANSRAJ_KNOTS[i];
      const [a1, l1] = HANSRAJ_KNOTS[i + 1];
      if (a >= a0 && a <= a1) {
        const lb = l0 + ((a - a0) / (a1 - a0)) * (l1 - l0);
        return { lb: roundTo(lb, 1), kg: roundTo(lb * LB_TO_KG, 2) };
      }
    }
    return { lb: 60.0, kg: roundTo(60.0 * LB_TO_KG, 2) };
  }

  function calcErgo(heightCm, neckAngleDeg, fixedDeskCm) {
    const h = Math.min(220, Math.max(130, Number(heightCm) || 175));
    const fixed = Number(fixedDeskCm) || 75.0;
    const shoe = 2.5;
    const kb = 2.5;
    const seatH = 0.250 * h + shoe;
    const seatedElbow = seatH + 0.145 * h;
    const seatedDesk = seatedElbow - kb;
    const standingDesk = 0.625 * h + shoe - kb;
    const seatedEye = seatH + 0.445 * h;
    const standingEye = 0.935 * h + shoe;
    const monTopSeated = seatedEye - 2.0;
    const monTopStanding = standingEye - 2.0;
    const armDist = 0.380 * h;
    const viewMin = Math.max(50.0, roundTo(armDist - 7.0, 1));
    const viewMax = Math.min(75.0, roundTo(armDist + 7.0, 1));
    const fixedExcess = roundTo(fixed - seatedDesk, 1);

    const baseKg = 11.0 * LB_TO_KG;
    const neck = hansrajLoadKg(neckAngleDeg);
    return {
      seatH: roundTo(seatH, 1),
      seatedDesk: roundTo(seatedDesk, 1),
      fixedExcess: fixedExcess === 0 ? 0 : fixedExcess,
      standingDesk: roundTo(standingDesk, 1),
      monTopSeated: roundTo(monTopSeated, 1),
      monTopStanding: roundTo(monTopStanding, 1),
      monAboveDesk: roundTo(monTopSeated - seatedDesk, 1),
      viewDist: [viewMin, viewMax],
      neck: {
        angleDeg: Number(neckAngleDeg) || 0,
        loadLb: neck.lb,
        loadKg: neck.kg,
        multiplier: roundTo(neck.kg / baseKg, 2),
      },
    };
  }

  function calcNoise(levelDba, hoursPerDay, daysPerWeek) {
    const lvl = Number(levelDba);
    const hrs = Math.max(0, Number(hoursPerDay) || 0);
    const days = Math.min(7, Math.max(1, Number(daysPerWeek) || 5));
    const nioshSafeH = 8.0 * Math.pow(2.0, (85.0 - lvl) / 3.0);
    const whoSafeWeekH = 40.0 * Math.pow(2.0, (80.0 - lvl) / 3.0);
    const nioshDailyPct = (hrs / nioshSafeH) * 100.0;
    const whoWeeklyPct = ((hrs * days) / whoSafeWeekH) * 100.0;
    const status = (nioshDailyPct >= 100 || whoWeeklyPct >= 100)
      ? 'alert'
      : ((nioshDailyPct >= 70 || whoWeeklyPct >= 70) ? 'warn' : 'ok');
    return {
      levelDba: lvl,
      nioshSafeH: roundTo(nioshSafeH, 2),
      nioshSafeHuman: formatDurationHours(nioshSafeH),
      whoSafeWeekH: roundTo(whoSafeWeekH, 2),
      whoSafeWeekHuman: formatDurationHours(whoSafeWeekH),
      nioshDailyPct: roundTo(nioshDailyPct, 1),
      whoWeeklyPct: roundTo(whoWeeklyPct, 1),
      status,
    };
  }

  // 5. Cardio HR Zones & Compendium METs (HLT-08)
  function calcCardio(age, hrRest, weightKg, targetKcal) {
    const a = Number(age);
    const r = Number(hrRest);
    const w = Number(weightKg);
    const kcal = Number(targetKcal) || 300;
    const hrmax = 208.0 - 0.7 * a;
    const hrr = hrmax - r;
    const bands = [
      { id: 'Z1', name: 'Zone 1 恢复轻度', lo: 0.50, hi: 0.60 },
      { id: 'Z2', name: 'Zone 2 有氧基础', lo: 0.60, hi: 0.70 },
      { id: 'Z3', name: 'Zone 3 节奏灰区', lo: 0.70, hi: 0.80 },
      { id: 'Z4', name: 'Zone 4 乳酸阈', lo: 0.80, hi: 0.90 },
      { id: 'Z5', name: 'Zone 5 VO2max', lo: 0.90, hi: 1.00 },
    ];
    const zones = bands.map(b => ({
      id: b.id,
      name: b.name,
      pct: `${Math.round(b.lo * 100)}-${Math.round(b.hi * 100)}%`,
      bpm: [roundTo(r + b.lo * hrr, 1), roundTo(r + b.hi * hrr, 1)],
    }));
    const activities = COMPENDIUM_ACTIVITIES.map(act => ({
      ...act,
      grossMin: roundTo(kcal / ((act.met * w) / 60.0), 1),
      netMin: roundTo(kcal / (((act.met - 1.0) * w) / 60.0), 1),
    }));
    return {
      hrmaxTanaka: roundTo(hrmax, 1),
      hrr: roundTo(hrr, 1),
      norwegian4x4: [roundTo(0.85 * hrmax, 1), roundTo(0.95 * hrmax, 1)],
      zones,
      activities,
      effectiveTeeKcal: roundTo(kcal * 0.72, 1),
    };
  }

  // 6. HRV Baseline & PHQ-9 / GAD-7 Screen (HLT-14 / 15)
  function calcHrv(meanMs, sdMs, todayMs, rhrMean, rhrToday) {
    const mu = Number(meanMs);
    const sd = Number(sdMs);
    const today = Number(todayMs);
    const z = (today - mu) / sd;
    const deltaPct = ((today - mu) / mu) * 100.0;
    const deltaRhr = (rhrMean > 0 && rhrToday > 0) ? roundTo(rhrToday - rhrMean, 1) : null;
    let status = 'ok';
    let label = '处于个人正常波动带 (SWC)';
    if (z < -1.5) {
      status = 'alert';
      label = '低于 -1.5 SD，提示急性负荷偏高或感染前驱，宜减量恢复';
    } else if (z < -0.5 || (deltaRhr !== null && deltaRhr >= 3.0)) {
      status = 'warn';
      label = '低于个人基线，建议减少晚间工作负荷并保证睡眠';
    }
    return {
      swc: [roundTo(mu - 0.5 * sd, 1), roundTo(mu + 0.5 * sd, 1)],
      yellowCut: roundTo(mu - 1.0 * sd, 1),
      redCut: roundTo(mu - 1.5 * sd, 1),
      zScore: roundTo(z, 2),
      deltaPct: roundTo(deltaPct, 1),
      deltaRhr,
      status,
      label,
    };
  }

  function calcMentalScreen(phq9Items, gad7Items) {
    const pTotal = phq9Items.reduce((s, x) => s + x, 0);
    const gTotal = gad7Items.reduce((s, x) => s + x, 0);
    const item9 = phq9Items[8] || 0;
    const crisis = item9 >= 1;

    const pTier = pTotal <= 4 ? '正常范围' : (pTotal <= 9 ? '轻度' : (pTotal <= 14 ? '中度' : (pTotal <= 19 ? '中重度' : '重度')));
    const gTier = gTotal <= 4 ? '正常范围' : (gTotal <= 9 ? '轻度' : (gTotal <= 14 ? '中度' : '重度'));

    let status = 'ok';
    let level = '日常维护（正常范围）';
    let action = '维持规律睡眠、户外活动与工作边界，高压项目结束后可按需复测。';
    if (crisis) {
      status = 'alert';
      level = '危机提示（PHQ-9 第 9 题 >= 1 分）';
      action = '请尽量不要独处，立即联系信任的亲友，并拨打全国统一心理援助热线 12356 或 120，或前往公立医院急诊精神科。';
    } else if (pTotal >= 15 || gTotal >= 15) {
      status = 'alert';
      level = '建议尽快专科评估（中重度/重度）';
      action = '建议尽快预约公立三甲医院精神科或临床心理科，同步排查甲状腺、贫血等躯体模仿病因。';
    } else if (pTotal >= 10 || gTotal >= 10) {
      status = 'warn';
      level = '建议预约专科初评（中度阳性）';
      action = '可预约公立医院精神科或临床心理科面诊，结合睡眠与压力调整评估循证心理治疗（CBT/ACT）。';
    } else if (pTotal >= 5 || gTotal >= 5) {
      status = 'warn';
      level = '轻度症状（观察与支持）';
      action = '先连续两周调整睡眠、户外光照与减压习惯，也可预约循证心理咨询，2 周后复测对比。';
    }

    return {
      phq9Total: pTotal,
      phq9Tier: pTier,
      gad7Total: gTotal,
      gad7Tier: gTier,
      item9,
      crisis,
      status,
      level,
      action,
    };
  }

  return {
    PHQ9_QUESTIONS,
    GAD7_QUESTIONS,
    calcCheckup,
    calcCaffeine,
    calcSocialJetlag,
    calcDietBudget,
    calcErgo,
    calcNoise,
    calcCardio,
    calcHrv,
    calcMentalScreen,
    fmtClock,
  };
}));

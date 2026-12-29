/* UI controller & minimal inline SVG visualizations for the Health Workbench. */
(function () {
  'use strict';

  const C = window.HealthCalc;
  const $ = (sel) => document.querySelector(sel);
  const $$ = (sel) => Array.from(document.querySelectorAll(sel));

  function esc(str) {
    return String(str)
      .replace(/&/g, '&amp;')
      .replace(/</g, '&lt;')
      .replace(/>/g, '&gt;')
      .replace(/"/g, '&quot;');
  }

  function numVal(id) {
    const el = document.getElementById(id);
    if (!el || el.value === '') return 0;
    const v = Number(el.value);
    return Number.isFinite(v) ? v : 0;
  }

  // ── Theme toggle ──────────────────────────────────────────────────────
  const themeBtn = $('#theme-toggle');
  function applyTheme(t) {
    document.documentElement.setAttribute('data-theme', t);
    themeBtn.textContent = t === 'dark' ? '亮色' : '暗色';
    try { localStorage.setItem('phg-theme', t); } catch (_) {}
  }
  const savedTheme = (() => { try { return localStorage.getItem('phg-theme'); } catch (_) { return null; } })();
  const prefersDark = window.matchMedia && window.matchMedia('(prefers-color-scheme: dark)').matches;
  applyTheme(savedTheme || (prefersDark ? 'dark' : 'light'));
  themeBtn.addEventListener('click', () => {
    const cur = document.documentElement.getAttribute('data-theme');
    applyTheme(cur === 'dark' ? 'light' : 'dark');
  });

  // ── Tab routing (supports URL hash #checkup/#sleep/#diet/#ergo/#cardio/#mental) ──
  const VALID_TABS = new Set(['checkup', 'sleep', 'diet', 'ergo', 'cardio', 'mental']);
  function activateTab(tab, pushHash) {
    if (!VALID_TABS.has(tab)) tab = 'checkup';
    $$('.tab-btn').forEach(b => b.classList.toggle('is-active', b.dataset.tab === tab));
    $$('.panel').forEach(p => p.classList.toggle('is-active', p.id === `panel-${tab}`));
    if (pushHash && location.hash !== `#${tab}`) {
      history.replaceState(null, '', `#${tab}`);
    }
  }
  $$('.tab-btn').forEach(b => b.addEventListener('click', () => activateTab(b.dataset.tab, true)));
  window.addEventListener('hashchange', () => {
    const h = location.hash.replace(/^#/, '');
    if (VALID_TABS.has(h)) activateTab(h, false);
  });
  const initHash = location.hash.replace(/^#/, '');
  activateTab(VALID_TABS.has(initHash) ? initHash : 'checkup', false);

  // ── 01 Checkup ────────────────────────────────────────────────────────
  function renderCheckup() {
    const res = C.calcCheckup({
      sex: $('#ck-sex').value,
      age: numVal('ck-age'),
      scr: numVal('ck-scr'),
      scys: numVal('ck-scys'),
      tc: numVal('ck-tc'),
      ldl: numVal('ck-ldl'),
      hdl: numVal('ck-hdl'),
      tg: numVal('ck-tg'),
      ast: numVal('ck-ast'),
      alt: numVal('ck-alt'),
      plt: numVal('ck-plt'),
      fpg: numVal('ck-fpg'),
      ua: numVal('ck-ua'),
      sbp: numVal('ck-sbp'),
      dbp: numVal('ck-dbp'),
    });

    const rows = res.metrics.map(m => `
      <div class="metric-row">
        <div class="metric-head">
          <span class="metric-name">${esc(m.label)}</span>
          <span class="metric-num"><span class="pill ${m.status}">${esc(m.value)} ${esc(m.unit)}</span></span>
        </div>
        <div class="bar-track"><div class="bar-fill ${m.status}" style="width:${Math.round(m.ratio * 100)}%"></div></div>
        <div class="metric-note">
          <span>${esc(m.note)}</span>
          <a href="${esc(m.link)}">查看依据 →</a>
        </div>
      </div>
    `).join('');

    $('#ck-output').innerHTML = `
      <div class="banner ${res.overall.status}">
        <p class="banner-title">${esc(res.overall.title)}</p>
        <p class="banner-body">${esc(res.overall.detail)}</p>
      </div>
      <div class="metric-list">${rows || '<p class="card-sub">在左侧填入任意指标即可实时分流。</p>'}</div>
    `;
  }

  const CK_PRESETS = {
    typical: { sex: 'male', age: 35, scr: 88, scys: '', tc: 5.4, ldl: 3.1, hdl: 1.1, tg: 2.4, ast: 32, alt: 54, plt: 220, fpg: 5.7, ua: 445, sbp: 128, dbp: 82 },
    gym:     { sex: 'male', age: 31, scr: 112, scys: 0.78, tc: 4.5, ldl: 2.4, hdl: 1.4, tg: 1.1, ast: 42, alt: 38, plt: 245, fpg: 5.0, ua: 370, sbp: 116, dbp: 74 },
    female:  { sex: 'female', age: 32, scr: 95, scys: '', tc: 4.7, ldl: 2.6, hdl: 1.5, tg: 1.0, ast: 21, alt: 19, plt: 260, fpg: 5.1, ua: 310, sbp: 112, dbp: 72 },
  };
  $$('[data-ck-preset]').forEach(btn => {
    btn.addEventListener('click', () => {
      const p = CK_PRESETS[btn.dataset.ckPreset];
      if (!p) return;
      Object.entries(p).forEach(([k, v]) => {
        const el = document.getElementById(`ck-${k}`);
        if (el) el.value = v;
      });
      renderCheckup();
    });
  });
  $$('#panel-checkup input, #panel-checkup select').forEach(el => el.addEventListener('input', renderCheckup));

  // ── 02 Sleep & Caffeine ───────────────────────────────────────────────
  let doses = [
    { time: '09:30', mg: 150, label: '早杯美式' },
    { time: '14:30', mg: 150, label: '午后美式' },
  ];

  function renderDoseInputs() {
    $('#caf-doses').innerHTML = doses.map((d, i) => `
      <div class="dose-row">
        <input type="time" value="${esc(d.time)}" data-dose-idx="${i}" data-field="time">
        <input type="number" value="${esc(d.mg)}" min="10" max="500" step="10" data-dose-idx="${i}" data-field="mg">
        <span class="dose-label">${esc(d.label || `${d.mg} mg`)}</span>
        <button class="icon-del" type="button" data-del-dose="${i}" aria-label="删除">×</button>
      </div>
    `).join('');

    $$('#caf-doses input').forEach(inp => {
      inp.addEventListener('input', () => {
        const idx = Number(inp.dataset.doseIdx);
        doses[idx][inp.dataset.field] = inp.dataset.field === 'mg' ? Number(inp.value) || 0 : inp.value;
        renderSleep();
      });
    });
    $$('[data-del-dose]').forEach(btn => {
      btn.addEventListener('click', () => {
        doses.splice(Number(btn.dataset.delDose), 1);
        renderDoseInputs();
        renderSleep();
      });
    });
  }

  $$('[data-add-dose]').forEach(btn => {
    btn.addEventListener('click', () => {
      const [time, mg, label] = btn.dataset.addDose.split(',');
      doses.push({ time, mg: Number(mg), label });
      renderDoseInputs();
      renderSleep();
    });
  });

  function buildCaffeineSvg(res) {
    const W = 620, H = 190, padL = 42, padR = 16, padT = 16, padB = 28;
    const cw = W - padL - padR, ch = H - padT - padB;
    const startH = 7.0, endH = 27.0;
    const maxMg = Math.max(120, ...res.curve.map(pt => pt.mg)) * 1.12;

    const xOf = (t) => padL + ((t - startH) / (endH - startH)) * cw;
    const yOf = (mg) => padT + ch - (mg / maxMg) * ch;

    const pts = res.curve.map(pt => `${xOf(pt.t).toFixed(1)},${yOf(pt.mg).toFixed(1)}`).join(' ');
    const areaPts = `${xOf(startH).toFixed(1)},${yOf(0).toFixed(1)} ${pts} ${xOf(endH).toFixed(1)},${yOf(0).toFixed(1)}`;
    const y50 = yOf(50);
    const xBed = xOf(Math.min(endH, Math.max(startH, res.bedRel)));
    const yBed = yOf(res.bedtimeResidualMg);

    const xTicks = [8, 12, 16, 20, 24, 27].map(h => {
      const x = xOf(h).toFixed(1);
      const lbl = `${String(h % 24).padStart(2, '0')}:00`;
      return `<line x1="${x}" y1="${padT}" x2="${x}" y2="${padT + ch}" stroke="var(--border)" stroke-width="1"/>
              <text x="${x}" y="${H - 8}" text-anchor="middle" fill="var(--ink-3)" font-size="10" font-family="var(--mono)">${lbl}</text>`;
    }).join('');

    const yStep = maxMg > 300 ? 100 : 50;
    let yTicks = '';
    for (let v = 0; v <= maxMg; v += yStep) {
      const y = yOf(v).toFixed(1);
      yTicks += `<line x1="${padL}" y1="${y}" x2="${W - padR}" y2="${y}" stroke="var(--border)" stroke-width="1"/>
                 <text x="${padL - 6}" y="${(Number(y) + 3).toFixed(1)}" text-anchor="end" fill="var(--ink-3)" font-size="10" font-family="var(--mono)">${v}</text>`;
    }

    const bedColor = res.bedtimeResidualMg >= 80 ? 'var(--alert)' : (res.bedtimeResidualMg >= 50 ? 'var(--warn)' : 'var(--ok)');

    return `
      <svg viewBox="0 0 ${W} ${H}" role="img" aria-label="咖啡因体内残留衰减曲线">
        ${yTicks}
        ${xTicks}
        <line x1="${padL}" y1="${y50.toFixed(1)}" x2="${W - padR}" y2="${y50.toFixed(1)}" stroke="var(--warn)" stroke-width="1.2" stroke-dasharray="4 4"/>
        <text x="${W - padR - 4}" y="${(y50 - 5).toFixed(1)}" text-anchor="end" fill="var(--warn)" font-size="10" font-family="var(--mono)">50 mg 留意线</text>
        <polygon points="${areaPts}" fill="var(--accent)" opacity="0.10"/>
        <polyline points="${pts}" fill="none" stroke="var(--accent)" stroke-width="2" stroke-linejoin="round"/>
        <line x1="${xBed.toFixed(1)}" y1="${padT}" x2="${xBed.toFixed(1)}" y2="${padT + ch}" stroke="${bedColor}" stroke-width="1.4" stroke-dasharray="3 3"/>
        <circle cx="${xBed.toFixed(1)}" cy="${yBed.toFixed(1)}" r="4.5" fill="${bedColor}"/>
        <text x="${(xBed - 6).toFixed(1)}" y="${padT + 12}" text-anchor="end" fill="${bedColor}" font-size="10.5" font-family="var(--mono)" font-weight="600">入睡 ${esc(res.bedtime)} · ${res.bedtimeResidualMg} mg</text>
      </svg>
    `;
  }

  function renderSleep() {
    const caf = C.calcCaffeine(doses, $('#caf-bed').value, Number($('#caf-hl').value), 50);
    const sj = C.calcSocialJetlag($('#sj-ws').value, $('#sj-ww').value, $('#sj-fs').value, $('#sj-fw').value);

    const cafStatus = caf.bedtimeResidualMg >= 80 ? 'alert' : (caf.bedtimeResidualMg >= 50 ? 'warn' : 'ok');
    const cafNote = caf.bedtimeResidualMg >= 80
      ? '睡前残留偏高，容易拉长入睡时间并压缩前半夜深睡（N3）。'
      : (caf.bedtimeResidualMg >= 50
          ? '睡前残留超过 50 mg，对咖啡因较敏感的人可能睡得偏浅。'
          : '睡前残留低于 50 mg，对夜间睡眠架构影响较小。');

    const sjBlock = sj ? `
      <div class="section-label">周末社会时差</div>
      <div class="kpi-grid cols-3">
        <div class="kpi"><div class="kpi-label">工作日中点 MSW</div><div class="kpi-val">${sj.msw}</div><div class="kpi-sub">时长 ${sj.durWorkH} h</div></div>
        <div class="kpi"><div class="kpi-label">周末中点 MSF</div><div class="kpi-val">${sj.msf}</div><div class="kpi-sub">时长 ${sj.durFreeH} h</div></div>
        <div class="kpi"><div class="kpi-label">社会时差 ΔMS</div><div class="kpi-val ${sj.status}">${sj.deltaMsH} h</div><div class="kpi-sub">${esc(sj.label)}</div></div>
      </div>
    ` : '';

    $('#sleep-output').innerHTML = `
      <div class="kpi-grid cols-3">
        <div class="kpi">
          <div class="kpi-label">睡前残留 (${esc(caf.bedtime)})</div>
          <div class="kpi-val ${cafStatus}">${caf.bedtimeResidualMg} mg</div>
          <div class="kpi-sub">4h / 5h / 7h 半衰期: ${caf.sensitivity['4h']} / ${caf.sensitivity['5h']} / ${caf.sensitivity['7h']}</div>
        </div>
        <div class="kpi">
          <div class="kpi-label">今日总摄入</div>
          <div class="kpi-val ${caf.exceeds400 ? 'warn' : 'ok'}">${caf.totalIntake} mg</div>
          <div class="kpi-sub">成人常规上限 400 mg/d</div>
        </div>
        <div class="kpi">
          <div class="kpi-label">建议最晚截止</div>
          <div class="kpi-val">${caf.latestCutoff}</div>
          <div class="kpi-sub">按末杯降至 50 mg 倒推 (${caf.cutoffLeadHours} h)</div>
        </div>
      </div>
      <div class="chart-box">
        ${buildCaffeineSvg(caf)}
        <div class="chart-caption">
          <span>${esc(cafNote)}</span>
          <span class="mono">t½ = ${caf.halfLifeH} h</span>
        </div>
      </div>
      ${sjBlock}
    `;
  }
  $$('#panel-sleep input, #panel-sleep select').forEach(el => el.addEventListener('input', renderSleep));

  // ── 03 Diet Budget & 122-Item Dining Traffic Light ────────────────────
  function renderDiet() {
    const res = C.calcDietBudget({
      sex: $('#dt-sex').value,
      age: numVal('dt-age'),
      height: numVal('dt-h'),
      weight: numVal('dt-w'),
      pal: numVal('dt-pal'),
      bodyFat: numVal('dt-bf'),
      deficit: numVal('dt-def'),
      weeks: 12,
      proteinPerKg: numVal('dt-prot'),
      feastSurplus: numVal('dt-sur'),
      extraGlycogen: numVal('dt-gly'),
      extraSodium: numVal('dt-na'),
    });

    const f = res.feastSplit;
    const fatPct = Math.max(2, Math.round((f.maxFatKg / f.totalJumpKg) * 100));
    const glycPct = Math.round((f.glycWaterKg / f.totalJumpKg) * 100);
    const ecfPct = Math.round((f.ecfKg / f.totalJumpKg) * 100);

    const warnBanner = res.belowBmrWarning
      ? `<div class="banner warn"><p class="banner-title">当前活动水平偏低，直接减 300 kcal 会低于 BMR</p><p class="banner-body">建议先靠日常步行把 PAL 提到 1.45（对应 TDEE ${res.tdee145} kcal/d），再温和控制饮食，比硬饿更容易长期坚持。</p></div>`
      : '';

    $('#diet-output').innerHTML = `
      ${warnBanner}
      <div class="kpi-grid cols-4">
        <div class="kpi"><div class="kpi-label">BMR (MSJ)</div><div class="kpi-val">${Math.round(res.bmrMsj)}</div><div class="kpi-sub">${res.bmrKm ? `KM ${Math.round(res.bmrKm)} kcal` : `BMI ${res.bmi} (${res.bmiCn})`}</div></div>
        <div class="kpi"><div class="kpi-label">日均总耗 TDEE</div><div class="kpi-val">${Math.round(res.tdee)}</div><div class="kpi-sub">kcal/d · 周 ${res.weeklyTarget}</div></div>
        <div class="kpi"><div class="kpi-label">温和减脂窗</div><div class="kpi-val ok">${Math.round(res.safeLo)}–${Math.round(res.safeHi)}</div><div class="kpi-sub">kcal/d (不低于 BMR)</div></div>
        <div class="kpi"><div class="kpi-label">每日蛋白质</div><div class="kpi-val">${res.proteinG} g</div><div class="kpi-sub">三餐均分 ~${res.proteinPerMeal} g/餐</div></div>
      </div>

      <div class="metric-row">
        <div class="metric-head">
          <span class="metric-name">12 周减重预测（Hall 动态模型 vs 静态 7700 直线）</span>
          <span class="metric-num">Hall ${res.hallLossKg} kg / 静态 ${res.staticLossKg} kg</span>
        </div>
        <div class="metric-note"><span>体重下降会同步压低代谢与活动耗能，真实掉秤速度通常低于静态直线（1 年稳态半衰期）。</span></div>
      </div>

      <div class="metric-row">
        <div class="metric-head">
          <span class="metric-name">大餐次日预计涨秤 +${f.totalJumpKg} kg 的真实构成</span>
          <span class="metric-num"><span class="pill ok">非脂肪占比 ${f.nonFatPct}%</span></span>
        </div>
        <div class="bar-track" style="display:flex;gap:1px;">
          <div style="width:${fatPct}%;background:var(--alert);" title="真脂肪"></div>
          <div style="width:${glycPct}%;background:var(--warn);" title="糖原+结合水"></div>
          <div style="width:${ecfPct}%;background:var(--accent);" title="高钠储水"></div>
        </div>
        <div class="metric-note">
          <span>理论真脂肪上限 ${f.maxFatKg} kg · 糖原与水 ${f.glycWaterKg} kg · 高钠储水 ${f.ecfKg} kg (约 ${res.saltExactG} g 盐) · 胃肠存留 ${f.giKg} kg</span>
        </div>
      </div>
    `;
  }
  $$('#panel-diet input:not(#dining-q), #panel-diet select').forEach(el => el.addEventListener('input', renderDiet));

  // Dining-out data loader & live filter
  let diningData = null;
  let diningLight = 'all';
  let diningCatId = 0;

  function renderDiningTable() {
    if (!diningData) return;
    const q = ($('#dining-q').value || '').trim().toLowerCase();
    const rows = diningData.items.filter(it => {
      if (diningLight !== 'all' && it.light !== diningLight) return false;
      if (diningCatId !== 0 && it.categoryId !== diningCatId) return false;
      if (q && !(it.name.toLowerCase().includes(q) || it.note.toLowerCase().includes(q) || it.category.toLowerCase().includes(q))) {
        return false;
      }
      return true;
    });

    const catObj = diningCatId ? diningData.categories.find(c => c.id === diningCatId) : null;
    $('#dining-tip').innerHTML = catObj && catObj.tip
      ? `<div class="cat-tip"><strong>${esc(catObj.name)}</strong>（${esc(catObj.meta)}）：${esc(catObj.tip)}</div>`
      : '';

    $('#dining-tbody').innerHTML = rows.length
      ? rows.map(it => `
          <tr>
            <td><span class="pill ${it.light}">${esc(it.lightZh)}</span></td>
            <td style="white-space:nowrap;color:var(--ink-2);">${esc(it.category)}</td>
            <td style="font-weight:500;">${esc(it.name)}</td>
            <td class="num">${esc(it.energy)}</td>
            <td style="color:var(--ink-2);">${esc(it.note)}</td>
          </tr>
        `).join('')
      : '<tr><td colspan="5" style="color:var(--ink-3);text-align:center;padding:18px;">没有匹配的菜品，试试换个关键词。</td></tr>';
  }

  fetch('./dining-data.json')
    .then(r => r.json())
    .then(data => {
      diningData = data;
      const btns = [`<button class="chip-btn is-active" type="button" data-cat-id="0">全部 (${data.totalItems})</button>`]
        .concat(data.categories.map(c => `<button class="chip-btn" type="button" data-cat-id="${c.id}">${esc(c.name)} (${c.count})</button>`));
      $('#dining-cats').innerHTML = btns.join('');
      $$('[data-cat-id]').forEach(b => {
        b.addEventListener('click', () => {
          diningCatId = Number(b.dataset.catId);
          $$('[data-cat-id]').forEach(x => x.classList.toggle('is-active', x === b));
          renderDiningTable();
        });
      });
      renderDiningTable();
    })
    .catch(() => {
      $('#dining-tbody').innerHTML = '<tr><td colspan="5" style="color:var(--ink-3);">外食数据加载失败，请通过本地 HTTP 服务打开页面。</td></tr>';
    });

  $('#dining-q').addEventListener('input', renderDiningTable);
  $$('[data-light]').forEach(b => {
    b.addEventListener('click', () => {
      diningLight = b.dataset.light;
      $$('[data-light]').forEach(x => x.classList.toggle('is-active', x === b));
      renderDiningTable();
    });
  });

  // ── 04 Ergo & Noise ───────────────────────────────────────────────────
  function renderErgo() {
    const h = numVal('eg-h') || 175;
    const desk = numVal('eg-desk') || 75;
    const ang = numVal('eg-ang');
    $('#eg-ang-val').textContent = `${ang}°`;

    const dba = numVal('ns-dba');
    $('#ns-dba-val').textContent = `${dba} dBA`;
    const hrs = numVal('ns-hrs');
    const days = numVal('ns-days') || 5;

    const e = C.calcErgo(h, ang, desk);
    const n = C.calcNoise(dba, hrs, days);

    const neckStatus = e.neck.angleDeg >= 30 ? 'alert' : (e.neck.angleDeg >= 15 ? 'warn' : 'ok');
    const deskTip = e.fixedExcess > 2.5
      ? `现有 ${desk} cm 固定桌比你的肘高高出 ${e.fixedExcess} cm，容易耸肩——建议把座椅调高 ${e.fixedExcess} cm，脚下垫同等高度的脚踏。`
      : `现有 ${desk} cm 桌面与你的坐姿肘高（${e.seatedDesk} cm）差值在 ${Math.abs(e.fixedExcess)} cm 以内，配合扶手即可自然对齐。`;

    $('#ergo-output').innerHTML = `
      <div class="section-label">按身高 ${h} cm 推算的工位尺寸</div>
      <div class="kpi-grid cols-4">
        <div class="kpi"><div class="kpi-label">椅面高度</div><div class="kpi-val">${e.seatH} cm</div><div class="kpi-sub">脚掌平踩地面</div></div>
        <div class="kpi"><div class="kpi-label">坐姿桌高</div><div class="kpi-val">${e.seatedDesk} cm</div><div class="kpi-sub">对齐前臂与键盘</div></div>
        <div class="kpi"><div class="kpi-label">站姿桌高</div><div class="kpi-val">${e.standingDesk} cm</div><div class="kpi-sub">升降桌记忆键</div></div>
        <div class="kpi"><div class="kpi-label">屏幕顶边 / 视距</div><div class="kpi-val">${e.monTopSeated} cm</div><div class="kpi-sub">视距 ${e.viewDist[0]}-${e.viewDist[1]} cm</div></div>
      </div>
      <div class="banner ${e.fixedExcess > 2.5 ? 'warn' : 'ok'}">
        <p class="banner-title">固定办公桌适配提示</p>
        <p class="banner-body">${esc(deskTip)}</p>
      </div>

      <div class="metric-row">
        <div class="metric-head">
          <span class="metric-name">颈椎前倾 ${e.neck.angleDeg}° 对应等效负荷（Hansraj 模型）</span>
          <span class="metric-num"><span class="pill ${neckStatus}">${e.neck.loadKg} kg (${e.neck.multiplier}× 中立位)</span></span>
        </div>
        <div class="bar-track"><div class="bar-fill ${neckStatus}" style="width:${Math.min(100, Math.round((e.neck.loadKg / 27.5) * 100))}%"></div></div>
        <div class="metric-note"><span>0° 中立位约 5 kg，低头 30° 升至 18.1 kg，低头 60° 达 27.2 kg。</span></div>
      </div>

      <div class="section-label">耳机声压安全剂量（${n.levelDba} dBA × ${hrs} h/天 × ${days} 天/周）</div>
      <div class="kpi-grid cols-2">
        <div class="kpi">
          <div class="kpi-label">NIOSH 单日剂量占比</div>
          <div class="kpi-val ${n.nioshDailyPct >= 100 ? 'alert' : (n.nioshDailyPct >= 70 ? 'warn' : 'ok')}">${n.nioshDailyPct}%</div>
          <div class="kpi-sub">该音量每日上限 ${esc(n.nioshSafeHuman)}</div>
        </div>
        <div class="kpi">
          <div class="kpi-label">WHO-ITU 每周剂量占比</div>
          <div class="kpi-val ${n.whoWeeklyPct >= 100 ? 'alert' : (n.whoWeeklyPct >= 70 ? 'warn' : 'ok')}">${n.whoWeeklyPct}%</div>
          <div class="kpi-sub">该音量每周上限 ${esc(n.whoSafeWeekHuman)}</div>
        </div>
      </div>
    `;
  }
  $$('#panel-ergo input').forEach(el => el.addEventListener('input', renderErgo));

  // ── 05 Cardio ─────────────────────────────────────────────────────────
  function renderCardio() {
    const res = C.calcCardio(numVal('cd-age') || 30, numVal('cd-rhr') || 62, numVal('cd-w') || 75, numVal('cd-kcal') || 300);
    const zoneRows = res.zones.map((z, idx) => {
      const cls = idx === 1 ? 'ok' : (idx >= 3 ? 'warn' : '');
      const w = 48 + idx * 13;
      return `
        <div class="metric-row">
          <div class="metric-head">
            <span class="metric-name">${esc(z.name)} <span class="mono" style="color:var(--ink-3);font-size:0.76rem;">(${z.pct} HRR)</span></span>
            <span class="metric-num"><span class="pill ${cls}">${z.bpm[0]} - ${z.bpm[1]} bpm</span></span>
          </div>
          <div class="bar-track"><div class="bar-fill ${cls}" style="width:${w}%"></div></div>
        </div>
      `;
    }).join('');

    const actRows = res.activities.map(a => `
      <tr>
        <td>${esc(a.name)}</td>
        <td class="num">${a.met}</td>
        <td>${esc(a.category)}</td>
        <td class="num">${a.grossMin} min</td>
        <td class="num">${a.netMin} min</td>
      </tr>
    `).join('');

    $('#cardio-output').innerHTML = `
      <div class="kpi-grid cols-3">
        <div class="kpi"><div class="kpi-label">Tanaka 最大心率</div><div class="kpi-val">${res.hrmaxTanaka} bpm</div><div class="kpi-sub">208 - 0.7 × 年龄</div></div>
        <div class="kpi"><div class="kpi-label">Zone 2 有氧区间</div><div class="kpi-val ok">${res.zones[1].bpm[0]}-${res.zones[1].bpm[1]}</div><div class="kpi-sub">能说完整句、唱不了歌</div></div>
        <div class="kpi"><div class="kpi-label">挪威 4×4 靶心率</div><div class="kpi-val warn">${res.norwegian4x4[0]}-${res.norwegian4x4[1]}</div><div class="kpi-sub">85%-95% HRmax (8 周基础后)</div></div>
      </div>
      <div class="metric-list">${zoneRows}</div>
      <div class="section-label">消耗 ${numVal('cd-kcal') || 300} kcal 所需时长（计入 Pontzer 28% 补偿后净增约 ${res.effectiveTeeKcal} kcal）</div>
      <div class="tbl-wrap">
        <table class="data-tbl">
          <thead><tr><th>运动方式</th><th>MET</th><th>强度</th><th>总消耗用时</th><th>净消耗用时</th></tr></thead>
          <tbody>${actRows}</tbody>
        </table>
      </div>
    `;
  }
  $$('#panel-cardio input').forEach(el => el.addEventListener('input', renderCardio));

  // ── 06 HRV & PHQ-9 / GAD-7 ────────────────────────────────────────────
  function renderHrv() {
    const mu = numVal('hrv-mu') || 55;
    const sd = Math.max(1, numVal('hrv-sd') || 8);
    const td = numVal('hrv-td') || 44;
    const drhr = Number($('#hrv-rhr').value || 0);
    const res = C.calcHrv(mu, sd, td, 60, 60 + drhr);

    $('#hrv-output').innerHTML = `
      <div class="banner ${res.status}">
        <p class="banner-title">Z = ${res.zScore}（较均值 ${res.deltaPct > 0 ? '+' : ''}${res.deltaPct}%）</p>
        <p class="banner-body">${esc(res.label)}</p>
      </div>
      <div class="kpi-grid cols-3">
        <div class="kpi"><div class="kpi-label">正常带 SWC</div><div class="kpi-val ok">${res.swc[0]}-${res.swc[1]}</div><div class="kpi-sub">μ ± 0.5 SD (ms)</div></div>
        <div class="kpi"><div class="kpi-label">黄灯警戒</div><div class="kpi-val warn">${res.yellowCut} ms</div><div class="kpi-sub">μ - 1.0 SD</div></div>
        <div class="kpi"><div class="kpi-label">红灯减载</div><div class="kpi-val alert">${res.redCut} ms</div><div class="kpi-sub">μ - 1.5 SD</div></div>
      </div>
    `;
  }
  $$('#panel-mental input').forEach(el => el.addEventListener('input', renderHrv));

  const phq9Ans = new Array(9).fill(0);
  const gad7Ans = new Array(7).fill(0);

  function renderQuestions(containerId, questions, stateArr, prefix) {
    const el = document.getElementById(containerId);
    el.innerHTML = questions.map((q, idx) => `
      <div class="q-row ${prefix === 'p' && idx === 8 ? 'is-q9' : ''}">
        <span><span class="mono" style="color:var(--ink-3);margin-right:6px;">${idx + 1}.</span>${esc(q)}</span>
        <div class="q-opts">
          ${[0, 1, 2, 3].map(v => `<button class="q-opt ${stateArr[idx] === v ? 'is-picked' : ''}" type="button" data-q="${prefix}-${idx}-${v}">${v}</button>`).join('')}
        </div>
      </div>
    `).join('');

    el.querySelectorAll('.q-opt').forEach(btn => {
      btn.addEventListener('click', () => {
        const [, idxStr, valStr] = btn.dataset.q.split('-');
        stateArr[Number(idxStr)] = Number(valStr);
        renderQuestions(containerId, questions, stateArr, prefix);
        renderMentalSummary();
      });
    });
  }

  function renderMentalSummary() {
    const s = C.calcMentalScreen(phq9Ans, gad7Ans);
    $('#screen-summary').innerHTML = `
      <div class="banner ${s.status}">
        <p class="banner-title">${esc(s.level)} · PHQ-9 = ${s.phq9Total}/27 (${esc(s.phq9Tier)}) · GAD-7 = ${s.gad7Total}/21 (${esc(s.gad7Tier)})</p>
        <p class="banner-body">${esc(s.action)}</p>
      </div>
    `;
  }

  $('#screen-reset').addEventListener('click', () => {
    phq9Ans.fill(0);
    gad7Ans.fill(0);
    renderQuestions('phq9-list', C.PHQ9_QUESTIONS, phq9Ans, 'p');
    renderQuestions('gad7-list', C.GAD7_QUESTIONS, gad7Ans, 'g');
    renderMentalSummary();
  });

  // Initial render
  renderCheckup();
  renderDoseInputs();
  renderSleep();
  renderDiet();
  renderErgo();
  renderCardio();
  renderHrv();
  renderQuestions('phq9-list', C.PHQ9_QUESTIONS, phq9Ans, 'p');
  renderQuestions('gad7-list', C.GAD7_QUESTIONS, gad7Ans, 'g');
  renderMentalSummary();
})();

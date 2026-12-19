/* SAT Practice: local app (Digital SAT format). Progress is saved in this browser (localStorage). */
"use strict";
function setExam(on) { try { document.body.classList.toggle("exam", !!on); } catch (e) {} }
const D = window.SAT;
const KEY = "sat_practice_app_v1";
const BY = {}; D.rw.concat(D.math).forEach(q => (BY[q.id] = q));
const LET = "ABCD";
const SEC = { rw: { name: "Reading and Writing", n: 27, min: 32 }, math: { name: "Math", n: 22, min: 35 } };
const DIFF = { 1: "Easy", 2: "Medium", 3: "Hard" };
const DOMAINS = { rw: ["Craft and Structure", "Information and Ideas", "Standard English Conventions", "Expression of Ideas"],
                  math: ["Algebra", "Advanced Math", "Problem-Solving and Data Analysis", "Geometry and Trigonometry"] };
const SHARE = { rw: [0.28, 0.26, 0.26, 0.20], math: [0.35, 0.35, 0.15, 0.15] };

function blank() { return { practice: {}, history: [], current: null, seen: { rw: [], math: [] } }; }
let S;
try { S = Object.assign(blank(), JSON.parse(localStorage.getItem(KEY) || "{}")); } catch (e) { S = blank(); }
function save() { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) { alert("Could not save progress: " + e.message); } }
const $ = s => document.querySelector(s);
const esc = s => String(s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const fmt = t => { t = Math.max(0, Math.round(t)); return String(Math.floor(t / 60)).padStart(2, "0") + ":" + String(t % 60).padStart(2, "0"); };
function stamp(d) { d = d || new Date(); const p = n => String(n).padStart(2, "0"); return `${d.getFullYear()}-${p(d.getMonth() + 1)}-${p(d.getDate())} ${p(d.getHours())}:${p(d.getMinutes())}`; }

/* ---------- speech ---------- */
function speak(text) {
  try { speechSynthesis.cancel(); const u = new SpeechSynthesisUtterance(text); u.lang = "en-US"; u.rate = 0.9;
    const v = speechSynthesis.getVoices().find(x => /^en(-|_)US/i.test(x.lang)); if (v) u.voice = v; speechSynthesis.speak(u); }
  catch (e) { alert("This browser cannot speak. Try Chrome or Edge."); }
}
const plain = h => String(h).replace(/<sup>2<\/sup>/g, " squared").replace(/<[^>]+>/g, " ").replace(/&lt;/g, " less than ").replace(/&gt;/g, " greater than ").replace(/&amp;/g, " and ").replace(/_{2,}/g, " blank ").replace(/\s+/g, " ").trim();

/* ---------- grading ---------- */
function parseAns(s) {
  s = String(s == null ? "" : s).replace(/\s+/g, "").replace(/,/g, "");
  if (!s) return NaN;
  if (/^-?\d+\/\d+$/.test(s)) { const [a, b] = s.split("/").map(Number); return b ? a / b : NaN; }
  if (/^-?(\d+\.?\d*|\.\d+)$/.test(s)) return parseFloat(s);
  return NaN;
}
const answered = (q, a) => q.kind === "spr" ? !isNaN(parseAns(a)) : Array.isArray(a) && a.length === 1;
function correct(q, a) {
  if (!answered(q, a)) return false;
  if (q.kind === "spr") { const v = parseAns(a); return q.vals.some(x => Math.abs(v - x) <= 1e-3 * Math.max(1, Math.abs(x)) + 1e-9); }
  return a[0] === q.ans[0];
}
const ansText = q => q.kind === "spr" ? q.accept.join(" or ") : `${LET[q.ans[0]]}. ${plain(q.opts[q.ans[0]])}`;
const yourText = (q, a) => !answered(q, a) ? "(no answer)" : q.kind === "spr" ? esc(a) : LET[a[0]];

/* ---------- question + learning layer ---------- */
let CTX = null;
function questionHTML(q, a, reveal) {
  const lock = reveal || (CTX && CTX.locked);
  const say = `<button class="say" title="Listen" onclick="speak(${esc(JSON.stringify(plain((q.passage || "") + " " + q.q)))})">🔊</button>`;
  let right = `<div class="qtext">${say} ${q.q}</div>`;
  if (q.kind === "spr") {
    right += `<p class="small">Enter your answer. Fractions (3/2) and decimals (1.5) are both accepted. Do not use mixed numbers.</p>
      <input class="neinput" ${lock ? "disabled" : ""} value="${esc(a || "")}" oninput="CTX.set(this.value, true)" autocomplete="off" spellcheck="false">
      ${a && !isNaN(parseAns(a)) ? `<span class="small"> Answer preview: ${esc(a)}</span>` : ""}`;
  } else {
    right += `<ul class="opts">` + q.opts.map((o, i) => {
      let cls = "opt" + (answered(q, a) && a[0] === i ? " sel" : "");
      if (reveal) { if (q.ans[0] === i) cls += " right"; else if (answered(q, a) && a[0] === i) cls += " wrong"; }
      return `<li class="${cls}" ${lock ? "" : `onclick="CTX.set([${i}])"`}><span class="mark oval"></span><span class="lt">${LET[i]}</span><span>${o}</span></li>`;
    }).join("") + `</ul>`;
  }
  if (q.kind === "rw") return `<div class="split"><div class="pane passage">${q.passage}</div><div class="pane">${right}</div></div>`;
  return right;
}
function feedbackHTML(q, a) {
  const ok = correct(q, a);
  let h = `<div class="fb"><div class="verdict ${ok ? "ok" : "no"}">${ok ? "Correct" : answered(q, a) ? "Incorrect" : "Not answered"}</div>
    <div class="ans"><b>Correct answer:</b> ${esc(ansText(q))} &nbsp;<span class="small">(your answer: ${yourText(q, a)})</span></div>
    <p class="topicline">📚 <b>${esc(q.domain)}</b> › ${esc(q.skill)} · ${DIFF[q.diff]}</p>
    <h4>Solve</h4><div>${q.solve}</div><h4>Explanation and tip</h4><div>${q.expl}</div>`;
  if (q.concept) h += `<h4>Key concept</h4><div class="concept">${q.concept}</div>`;
  if (q.why) h += `<h4>Why each option is right or wrong</h4><table class="om why"><tr><th>Option</th><th>Choice</th><th>Why</th></tr>` +
    q.why.map((w, i) => `<tr class="${q.ans[0] === i ? "okrow" : ""}"><td><b>${LET[i]}</b>${q.ans[0] === i ? " ✓" : ""}</td><td>${q.opts[i]}</td><td>${w}</td></tr>`).join("") + `</table>`;
  if (q.traps) h += `<h4>Common traps</h4><div class="trap">${q.traps}</div>`;
  if (q.om) h += `<h4>Meaning of every option</h4>` + q.om.map(col => `<table class="om"><tr><th>Option</th><th>Pronunciation</th><th>Meaning (easy English)</th><th>বাংলা অর্থ</th></tr>` +
    col.map((r, i) => `<tr class="${q.ans[0] === i ? "okrow" : ""}"><td><b>${esc(r[0])}</b>${q.ans[0] === i ? " ✓" : ""}</td><td class="pron"><button class="say" onclick="speak('${esc(r[0])}')">🔊</button> <span class="bn">${esc(r[3])}</span></td><td>${esc(r[1])}</td><td class="bn">${esc(r[2])}</td></tr>`).join("") + `</table>`).join("");
  if (q.words && q.words.length) h += `<h4>Math words in this question</h4><table class="om"><tr><th>Word</th><th>Pronunciation</th><th>Meaning (easy English)</th><th>বাংলা অর্থ</th></tr>` +
    q.words.map(r => `<tr><td><b>${esc(r[0])}</b></td><td class="pron"><button class="say" onclick="speak('${esc(r[0])}')">🔊</button> <span class="bn">${esc(r[3])}</span></td><td>${esc(r[1])}</td><td class="bn">${esc(r[2])}</td></tr>`).join("") + `</table>`;
  return h + `<h4>বাংলা অর্থ</h4><div class="bn">${q.bn}</div><p class="small">${q.id}</p></div>`;
}

/* ---------- module builder (adaptive) ---------- */
function buildModule(sec, level, exclude) {
  const n = SEC[sec].n, seen = new Set(S.seen[sec]);
  const pool = D[sec].filter(q => !exclude.has(q.id));
  const target = level === "hard" ? 2.8 : level === "easy" ? 1.3 : null;
  const score = q => (seen.has(q.id) ? 4 : 0) + (target == null ? Math.abs(q.diff - [1, 2, 2, 3][Math.floor(Math.random() * 4)]) : Math.abs(q.diff - target)) + Math.random() * 0.9;
  const out = [];
  DOMAINS[sec].forEach((dm, k) => {
    const quota = k === 3 ? n - out.length : Math.round(n * SHARE[sec][k]);
    pool.filter(q => q.domain === dm).map(q => ({ q, s: score(q) })).sort((x, y) => x.s - y.s).slice(0, quota).forEach(x => out.push(x.q));
  });
  if (out.length < n) pool.filter(q => !out.includes(q)).map(q => ({ q, s: score(q) })).sort((x, y) => x.s - y.s).slice(0, n - out.length).forEach(x => out.push(x.q));
  if (sec === "math") out.sort((x, y) => x.diff - y.diff);
  return out.slice(0, n).map(q => q.id);
}

/* ---------- test runner ---------- */
let TIMER = null, hideTime = false;
/* official-style directions (paraphrased from the Digital SAT test screens) */
const DIR = {
  rw: `<p>The questions in this section address a number of important reading and writing skills. Each question includes one or more passages, which may include a table or graph. Read each passage and question carefully, and then choose the best answer to the question based on the passage(s).</p><p>All questions in this section are multiple-choice with four answer choices. Each question has a single best answer.</p>`,
  math: `<p>The questions in this section address a number of important math skills.</p><p>Use of a calculator is permitted for all questions. A reference sheet, calculator, and these directions can be accessed throughout the test.</p>
   <p><b>Unless otherwise indicated:</b></p><ul><li>All variables and expressions represent real numbers.</li><li>Figures provided are not necessarily drawn to scale.</li><li>All figures lie in a plane.</li><li>The domain of a given function f is the set of all real numbers x for which f(x) is a real number.</li></ul>
   <p>For <b>multiple-choice questions</b>, solve each problem and choose the correct answer from the choices provided. Each multiple-choice question has a single correct answer.</p>
   <p>For <b>student-produced response questions</b>, solve each problem and enter your answer as described below.</p><ul><li>If you find more than one correct answer, enter only one answer.</li><li>You can enter up to 5 characters for a positive answer and up to 6 characters (including the negative sign) for a negative answer.</li><li>If your answer is a fraction that doesn't fit in the provided space, enter the decimal equivalent.</li><li>If your answer is a decimal that doesn't fit in the provided space, enter it by truncating or rounding at the fourth digit.</li><li>If your answer is a mixed number (such as 3½), enter it as an improper fraction (7/2) or its decimal equivalent (3.5).</li><li>Don't enter symbols such as a percent sign, comma, or dollar sign.</li></ul>
   <table class="om"><tr><th>Answer</th><th>Acceptable ways to enter</th><th>Unacceptable</th></tr><tr><td>3.5</td><td>3.5, 3.50, 7/2</td><td>31/2, 3 1/2</td></tr><tr><td>2/3</td><td>2/3, .6666, .6667, 0.666, 0.667</td><td>0.66, .66, 0.67, .67</td></tr><tr><td>−1/3</td><td>−1/3, −.3333, −0.333</td><td>−.33, −0.33</td></tr></table>`
};
function announce(text) { if (S.voice === false) return; try { speechSynthesis.cancel(); const u = new SpeechSynthesisUtterance(text); u.lang = "en-US"; u.rate = 0.95; speechSynthesis.speak(u); } catch (e) {} }
function showDirections(auto) {
  const M = curMod(); const m = document.createElement("div"); m.className = "modal-bg"; m.id = "dirModal";
  m.innerHTML = `<div class="modal wide dirs"><h2>Directions</h2>${DIR[M.sec]}<p style="text-align:right"><button class="btn" onclick="document.getElementById('dirModal').remove()">Close</button></p></div>`;
  document.body.appendChild(m);
}
function startTest(which, form) {
  if (S.current && !confirm("A test is already in progress. Discard it and start a new one?")) return;
  const secs = which === "full" ? ["rw", "math"] : [which];
  S.current = { secs, si: 0, mods: [], started: stamp(), view: "q", brk: false, form: form == null ? null : form };
  save(); preTest();
}
function resumeTest() { if (!S.current.mods.length) return preTest(); if (S.current.brk) return showBreak(); showTest(); }
function preTest() {
  setExam(true); const T = S.current, f = T.form;
  const title = f != null ? `SAT Model Test ${f + 1}` : T.secs.length === 2 ? "SAT Practice Test" : `${SEC[T.secs[0]].name} Section Test`;
  $("#app").innerHTML = `<div class="topbar"><div class="brand">${title}</div></div><div class="content">
   <h2>Before you begin</h2>
   <table class="om"><tr><th>Section</th><th>Modules</th><th>Questions</th><th>Time</th></tr>
   ${T.secs.map((s, i) => `<tr><td>Section ${i + 1}: ${SEC[s].name}</td><td>2</td><td>${SEC[s].n} + ${SEC[s].n}</td><td>${SEC[s].min} + ${SEC[s].min} minutes</td></tr>`).join("")}
   ${T.secs.length === 2 ? `<tr><td colspan="3">Break between sections</td><td>10 minutes</td></tr>` : ""}</table>
   <h3>How this test works</h3><ul>
   <li><b>Timing:</b> each module has its own timer. When time runs out, your answers are submitted automatically. You can hide the timer; it reappears when 5 minutes remain.</li>
   <li><b>Moving around:</b> inside a module you can go back and change answers. Once a module ends, you cannot return to it.</li>
   <li><b>Adaptive:</b> Module 1 has a mix of easy, medium and hard questions. Your Module 1 result decides whether Module 2 is harder or easier. Only the harder Module 2 can lead to the top scores.</li>
   <li><b>Tools:</b> Mark for Review, the question navigator at the bottom, Directions, and in Math a calculator and a reference sheet.</li>
   <li><b>No penalty for guessing:</b> answer every question.</li>
   <li><b>Announcements</b> are read aloud (module start, 5 minutes left, time up, break). <label><input type="checkbox" ${S.voice === false ? "" : "checked"} onchange="S.voice=this.checked;save()"> Voice announcements</label></li></ul>
   <p><button class="btn" onclick="newModule();save();moduleIntro()">Next</button> <button class="btn alt" onclick="S.current=null;save();home()">Cancel</button></p></div>`;
}
function moduleIntro() {
  const T = S.current, M = curMod(); setExam(true); calc.hide();
  const msg = `Section ${T.si + 1}, Module ${M.num}: ${SEC[M.sec].name}. ${SEC[M.sec].n} questions. You have ${SEC[M.sec].min} minutes. The timer starts when you begin.`;
  $("#app").innerHTML = `<div class="topbar"><div class="brand">Section ${T.si + 1}, Module ${M.num}: ${SEC[M.sec].name}</div></div><div class="content">
   <h2>Section ${T.si + 1}, Module ${M.num}: ${SEC[M.sec].name}</h2><p class="note">${SEC[M.sec].n} questions · ${SEC[M.sec].min} minutes</p><h3>Directions</h3>${DIR[M.sec]}
   <p><button class="btn" onclick="S.current.started_mod=1;save();showTest()">Begin module</button></p></div>`;
  announce(msg);
}
function curSecKey() { return S.current.secs[S.current.si]; }
function curMod() { return S.current.mods[S.current.mods.length - 1]; }
function newModule(level) {
  const sec = curSecKey(), prev = S.current.mods.filter(m => m.sec === sec);
  const ex = new Set(prev.flatMap(m => m.ids)), f = S.current.form;
  const ids = f != null && D.forms && D.forms[f] ? D.forms[f][sec][prev.length ? level : "m1"] : buildModule(sec, level || null, ex);
  S.current.mods.push({ sec, num: prev.length + 1, level: level || "standard", ids, ans: {}, mark: {}, cur: 0, left: SEC[sec].min * 60 });
  S.current.view = "q";
}
function showTest() {
  setExam(true);
  const T = S.current, M = curMod(), q = BY[M.ids[M.cur]];
  if (T.brk) return showBreak();
  CTX = { q, locked: false, set: (a, noRender) => { M.ans[q.id] = a; save(); if (!noRender) showTest(); } };
  const nav = M.ids.map((id, i) => { const a = M.ans[id]; return `<button class="qnav ${i === M.cur ? "cur" : ""} ${answered(BY[id], a) ? "done" : ""} ${M.mark[id] ? "mk" : ""}" onclick="S.current.view='q';curMod().cur=${i};save();showTest()">${i + 1}</button>`; }).join("");
  const tools = M.sec === "math" ? `<button class="tb" onclick="calc.toggle()">Calculator</button><a class="tb" href="https://www.desmos.com/calculator" target="_blank" rel="noopener">Desmos ↗</a><button class="tb" onclick="refSheet()">Reference</button>` : "";
  const main = T.view === "review" ? reviewHTML() : questionHTML(q, M.ans[q.id], false);
  $("#app").innerHTML = `<div class="topbar"><div class="brand">Section ${T.si + 1}, Module ${M.num}: ${SEC[M.sec].name}</div>
     <div class="tbtns"><button class="tb ghost" onclick="showDirections()">Directions</button><span class="timer ${M.left < 300 ? "low" : ""} ${hideTime && M.left >= 300 ? "hidden" : ""}" id="tm">${fmt(M.left)}</span><button class="tb ghost" onclick="hideTime=!hideTime;showTest()">${hideTime ? "Show" : "Hide"}</button>${tools}<button class="tb ghost" onclick="quitTest()">Quit</button></div></div>
   <div class="subbar"><span><button class="tb ${M.mark[q.id] ? "on" : ""}" onclick="curMod().mark['${q.id}']=!curMod().mark['${q.id}'];save();showTest()">${M.mark[q.id] ? "★ Marked" : "☆ Mark for Review"}</button></span><span>Question ${M.cur + 1} of ${M.ids.length}</span>
     <span><button class="tb" ${M.cur === 0 && T.view === "q" ? "disabled" : ""} onclick="go(-1)">Back</button> <button class="tb" onclick="go(1)">${M.cur === M.ids.length - 1 && T.view === "q" ? "Review" : T.view === "review" ? "Return" : "Next"}</button></span></div>
   <div class="content wide">${main}</div><div class="navbar">${nav}</div>`;
  calc.allowXfer(q.kind === "spr" && T.view !== "review");
  clearInterval(TIMER);
  TIMER = setInterval(() => {
    if (!S.current || S.current.brk) return clearInterval(TIMER);
    const m = curMod(); m.left -= 1; const el = $("#tm"); if (el) { el.textContent = fmt(m.left); el.classList.toggle("low", m.left < 300); if (m.left < 300) el.classList.remove("hidden"); }
    if (m.left === 300) { announce("Five minutes remaining in this module."); toast("5 minutes remaining"); }
    if (m.left === 60) toast("1 minute remaining");
    if (m.left % 5 === 0) save();
    if (m.left <= 0) { clearInterval(TIMER); announce("Time is up. Your answers for this module have been submitted."); endModule(true); }
  }, 1000);
}
function go(d) {
  const T = S.current, M = curMod();
  if (T.view === "review") T.view = "q";
  else if (d > 0 && M.cur === M.ids.length - 1) T.view = "review";
  else M.cur = Math.max(0, Math.min(M.ids.length - 1, M.cur + d));
  save(); showTest(); scrollTo(0, 0);
}
function reviewHTML() {
  const M = curMod(); const na = M.ids.filter(id => !answered(BY[id], M.ans[id])).length;
  return `<h2>Check your work</h2><p class="note">Click a number to go back to that question. ${na ? `<b>${na}</b> unanswered. Wrong answers lose nothing, so answer every question.` : "All questions answered."}</p>
    <div class="navgrid">${M.ids.map((id, i) => `<button class="qnav big ${answered(BY[id], M.ans[id]) ? "done" : ""} ${M.mark[id] ? "mk" : ""}" onclick="S.current.view='q';curMod().cur=${i};save();showTest()">${i + 1}${M.mark[id] ? " ★" : ""}</button>`).join("")}</div>
    <p><button class="btn warn" onclick="if(confirm('Submit this module? You cannot return to it.'))endModule()">Submit module</button></p>`;
}
function toast(msg) { const d = document.createElement("div"); d.className = "toast"; d.textContent = msg; document.body.appendChild(d); setTimeout(() => d.remove(), 6000); }
function endModule(timeUp) {
  clearInterval(TIMER);
  const T = S.current, M = curMod();
  M.right = M.ids.filter(id => correct(BY[id], M.ans[id])).length;
  if (M.num === 1) { const lvl = M.right / M.ids.length >= 0.6 ? "hard" : "easy"; newModule(lvl); save(); return interstitial(timeUp ? "Time is up" : "Module 1 complete", `Your answers for Module 1 have been saved. Module 2 of ${SEC[M.sec].name} is next. It adapts to how you did in Module 1.`, "moduleIntro()"); }
  if (T.si < T.secs.length - 1) { T.si += 1; T.brk = true; T.brkLeft = 600; save(); announce("You have completed the Reading and Writing section. Your 10-minute break starts now."); return showBreak(); }
  finish();
}
function interstitial(title, text, next) {
  setExam(true); calc.hide();
  $("#app").innerHTML = `<div class="topbar"><div class="brand">SAT Practice</div></div><div class="content center"><h2>${title}</h2><p>${text}</p><button class="btn" onclick="${next}">Continue</button></div>`;
}
function showBreak() {
  setExam(true); calc.hide(); clearInterval(TIMER);
  const T = S.current;
  $("#app").innerHTML = `<div class="topbar"><div class="brand">Break</div></div><div class="content center"><p class="small">Remaining Break Time:</p><p class="timer big" id="bt">${fmt(T.brkLeft)}</p><h2>Practice Test Break</h2>
    <p>You can resume this practice test as soon as the break ends. On test day, you may not leave the room or use your phone, and the testing device must stay open.</p>
    <p><b>Take a break:</b> stretch, drink water, and rest your eyes. Next: Section 2, ${SEC[T.secs[T.si]].name}.</p>
    <button class="btn" onclick="S.current.brk=false;newModule();save();moduleIntro()">Resume testing</button></div>`;
  TIMER = setInterval(() => { T.brkLeft -= 1; const el = $("#bt"); if (el) el.textContent = fmt(T.brkLeft); if (T.brkLeft === 60) announce("One minute of break time remains."); if (T.brkLeft <= 0) { clearInterval(TIMER); T.brk = false; newModule(); save(); announce("Your break is over."); moduleIntro(); } }, 1000);
}
function finish() {
  const T = S.current;
  const res = { date: stamp(), secs: T.secs, mods: T.mods.map(m => ({ sec: m.sec, num: m.num, level: m.level, ids: m.ids, ans: m.ans, right: m.right != null ? m.right : m.ids.filter(id => correct(BY[id], m.ans[id])).length })) };
  res.form = T.form; S.history.unshift(res); announce("You're all finished. Your answers have been submitted.");
  T.mods.forEach(m => { S.seen[m.sec] = [...new Set(S.seen[m.sec].concat(m.ids))]; });
  S.current = null; save(); calc.hide(); showResult(0);
}
function quitTest() { if (confirm("Quit this test? Answers in this test will be lost.")) { clearInterval(TIMER); S.current = null; save(); calc.hide(); home(); } }
function showResult(h) {
  setExam(false);
  const r = S.history[h];
  const secRows = r.secs.map(sec => { const ms = r.mods.filter(m => m.sec === sec), right = ms.reduce((s, m) => s + m.right, 0), n = ms.reduce((s, m) => s + m.ids.length, 0);
    const lvl = (ms[1] || {}).level; return `<tr><td><b>${SEC[sec].name}</b></td><td>${right}/${n} (${Math.round(100 * right / n)}%)</td><td>${lvl === "hard" ? "Harder Module 2" : lvl === "easy" ? "Easier Module 2" : "-"}</td></tr>`; }).join("");
  const dom = {}; r.mods.forEach(m => m.ids.forEach(id => { const q = BY[id], k = q.domain; dom[k] = dom[k] || [0, 0]; dom[k][1]++; if (correct(q, m.ans[id])) dom[k][0]++; }));
  const rows = r.mods.map((m, mi) => m.ids.map((id, i) => { const q = BY[id], a = m.ans[id], ok = correct(q, a);
    return `<tr class="row" onclick="reviewItem(${h},${mi},${i})"><td>${SEC[m.sec].name.split(" ")[0]} M${m.num}-${i + 1}</td><td>${esc(q.domain)}<br><span class="small">${esc(q.skill)}</span></td><td><span class="tag d${q.diff}">${DIFF[q.diff]}</span></td><td>${yourText(q, a)}</td><td>${ok ? `<span class="tag ok">Correct</span>` : `<span class="tag no">${answered(q, a) ? "Incorrect" : "Blank"}</span>`}</td></tr>`; }).join("")).join("");
  $("#app").innerHTML = `<div class="topbar"><div class="brand">Result · ${r.date}</div><div class="tbtns"><button class="tb" onclick="home()">Home</button></div></div>
   <div class="content"><h2>Your result</h2><table class="hist"><tr><th>Section</th><th>Correct</th><th>Module 2</th></tr>${secRows}</table>
   <p class="note">Reaching the harder Module 2 is needed for top scores (about 700+ per section). Official scores (200 to 800 per section) use College Board's scoring; use the official Bluebook practice tests for a score estimate.</p>
   <h3>By domain</h3><table class="hist"><tr><th>Domain</th><th>Correct</th></tr>${Object.entries(dom).map(([k, [a, b]]) => `<tr><td>${esc(k)}</td><td>${a}/${b}</td></tr>`).join("")}</table>
   <p class="note">Click any row for the full explanation, why each option is right or wrong, and বাংলা অর্থ.</p>
   <table class="review"><tr><th>#</th><th>Topic</th><th>Level</th><th>Your answer</th><th>Result</th></tr>${rows}</table></div>`;
  scrollTo(0, 0);
}
function reviewItem(h, mi, i) {
  setExam(false);
  const m = S.history[h].mods[mi], q = BY[m.ids[i]], a = m.ans[q.id];
  CTX = { q, locked: true, set() {} };
  $("#app").innerHTML = `<div class="topbar"><div class="brand">Review · ${SEC[m.sec].name} Module ${m.num}, Question ${i + 1}</div><div class="tbtns">
    <button class="tb" onclick="showResult(${h})">Result</button><button class="tb" ${i === 0 ? "disabled" : ""} onclick="reviewItem(${h},${mi},${i - 1})">Back</button><button class="tb" ${i === m.ids.length - 1 ? "disabled" : ""} onclick="reviewItem(${h},${mi},${i + 1})">Next</button></div></div>
    <div class="content wide">${questionHTML(q, a, true)}${feedbackHTML(q, a)}</div>`;
  scrollTo(0, 0);
}

/* ---------- practice ---------- */
let P = { sec: "math", dom: "all", skill: "all", diff: "all", stat: "all", i: 0 };
function practice(sec, dom, skill) { P = Object.assign(P, { sec, dom: dom || "all", skill: skill || "all", i: 0 }); showPractice(); }
function pList() {
  return D[P.sec].filter(q => { const st = S.practice[q.id];
    if (P.dom !== "all" && q.domain !== P.dom) return false;
    if (P.skill !== "all" && q.skill !== P.skill) return false;
    if (P.diff !== "all" && String(q.diff) !== P.diff) return false;
    if (P.stat === "new" && st && st.checked) return false;
    if (P.stat === "wrong" && !(st && st.checked && !st.ok)) return false;
    if (P.stat === "right" && !(st && st.checked && st.ok)) return false;
    return true; });
}
function showPractice() {
  setExam(false);
  const list = pList(); if (P.i >= list.length) P.i = Math.max(0, list.length - 1);
  const q = list[P.i], st = q ? (S.practice[q.id] = S.practice[q.id] || { a: null, checked: false, ok: false }) : null;
  const opt = (arr, v) => arr.map(([k, t]) => `<option value="${esc(k)}" ${k === v ? "selected" : ""}>${esc(t)}</option>`).join("");
  const skills = [...new Set(D[P.sec].filter(x => P.dom === "all" || x.domain === P.dom).map(x => x.skill))];
  const nums = list.map((x, j) => { const s = S.practice[x.id]; const c = s && s.checked ? (s.ok ? "ok" : "no") : (s && s.a != null ? "att" : ""); return `<button class="num ${c} ${j === P.i ? "cur" : ""}" onclick="P.i=${j};showPractice()">${parseInt(x.id.replace(/\D/g, ""))}</button>`; }).join("");
  const done = D[P.sec].filter(x => S.practice[x.id] && S.practice[x.id].checked), ok = done.filter(x => S.practice[x.id].ok).length;
  let main = `<div class="content"><p>No questions match these filters.</p></div>`;
  if (q) {
    CTX = { q, locked: st.checked, set: (a, noRender) => { st.a = a; save(); if (!noRender) showPractice(); } };
    main = `<div class="content wide"><div class="subbar" style="position:static;margin:-22px -20px 16px"><span>${SEC[P.sec].name} · ${P.i + 1} of ${list.length}</span><span><span class="tag d${q.diff}">${DIFF[q.diff]}</span> ${esc(q.domain)} › ${esc(q.skill)}</span></div>
      ${questionHTML(q, st.a, st.checked)}
      <div class="pbtns"><button class="btn alt" ${P.i === 0 ? "disabled" : ""} onclick="P.i--;showPractice();scrollTo(0,0)">Previous</button>
      ${st.checked ? `<button class="btn alt" onclick="S.practice['${q.id}']={a:null,checked:false,ok:false};save();showPractice()">Try Again</button>` : `<button class="btn" onclick="pCheck()">Check Answer</button>`}
      <button class="btn alt" ${P.i >= list.length - 1 ? "disabled" : ""} onclick="P.i++;showPractice();scrollTo(0,0)">Next</button>
      ${P.sec === "math" ? `<button class="btn alt" onclick="calc.toggle()">Calculator</button><button class="btn alt" onclick="refSheet()">Reference</button>` : ""}</div>
      ${st.checked ? feedbackHTML(q, st.a) : ""}</div>`;
  }
  $("#app").innerHTML = `<div class="topbar"><div class="brand">Practice · ${SEC[P.sec].name}</div><div class="tbtns"><button class="tb" onclick="calc.hide();home()">Home</button></div></div>
   <div class="plain"><div class="side"><div class="stat"><b>${done.length}</b>/${D[P.sec].length} checked · <b>${ok}</b> correct</div><div class="barwrap"><div style="width:${100 * done.length / D[P.sec].length}%"></div></div>
   <label class="small">Domain</label><select onchange="P.dom=this.value;P.skill='all';P.i=0;showPractice()">${opt([["all", "All domains"]].concat(DOMAINS[P.sec].map(d => [d, d])), P.dom)}</select>
   <label class="small">Skill</label><select onchange="P.skill=this.value;P.i=0;showPractice()">${opt([["all", "All skills"]].concat(skills.map(s => [s, s])), P.skill)}</select>
   <label class="small">Level</label><select onchange="P.diff=this.value;P.i=0;showPractice()">${opt([["all", "All levels"], ["1", "Easy"], ["2", "Medium"], ["3", "Hard"]], P.diff)}</select>
   <label class="small">Status</label><select onchange="P.stat=this.value;P.i=0;showPractice()">${opt([["all", "All"], ["new", "Not checked yet"], ["wrong", "Wrong answers"], ["right", "Correct answers"]], P.stat)}</select>
   <div class="nums">${nums}</div><p class="small">Green = correct, red = wrong, gray = answered but not checked.</p></div><div class="main">${main}</div></div>`;
  calc.allowXfer(q && q.kind === "spr" && !st.checked);
}
function pCheck() {
  const q = pList()[P.i], st = S.practice[q.id];
  if (!answered(q, st.a) && !confirm("You have not answered. Show the solution anyway?")) return;
  st.checked = true; st.ok = correct(q, st.a); save(); showPractice();
}

/* ---------- reference sheet (formulas given on the real test) ---------- */
function refSheet() {
  const m = document.createElement("div"); m.className = "modal-bg"; m.id = "refModal"; m.onclick = e => { if (e.target === m) m.remove(); };
  m.innerHTML = `<div class="modal wide"><button class="modal-x" onclick="this.closest('.modal-bg').remove()">✕</button><h2>Reference</h2>
   <table class="om"><tr><th>Shape</th><th>Formula</th></tr>
   <tr><td>Circle</td><td>A = πr², C = 2πr</td></tr><tr><td>Rectangle</td><td>A = ℓw</td></tr><tr><td>Triangle</td><td>A = ½bh</td></tr>
   <tr><td>Pythagorean theorem</td><td>c² = a² + b²</td></tr><tr><td>Special right triangles</td><td>30°-60°-90°: x, x√3, 2x · 45°-45°-90°: s, s, s√2</td></tr>
   <tr><td>Rectangular box</td><td>V = ℓwh</td></tr><tr><td>Cylinder</td><td>V = πr²h</td></tr><tr><td>Sphere</td><td>V = (4/3)πr³</td></tr>
   <tr><td>Cone</td><td>V = (1/3)πr²h</td></tr><tr><td>Pyramid</td><td>V = (1/3)ℓwh</td></tr></table>
   <p class="small">A circle has 360°, or 2π radians. The angles of a triangle add up to 180°.</p></div>`;
  document.body.appendChild(m);
}

/* ---------- calculator (basic; Desmos link available online) ---------- */
const calc = (() => {
  const el = document.createElement("div"); el.id = "calc"; el.className = "calc hidden"; document.body.appendChild(el);
  let expr = "", just = false, xfer = false;
  el.innerHTML = `<div class="ch"><span>Calculator</span><span style="cursor:pointer" onclick="calc.hide()">✕</span></div><div class="disp"><span id="cd">0</span></div>
   <div class="keys">${["7", "8", "9", "÷", "4", "5", "6", "×", "1", "2", "3", "−", "0", ".", "^", "+", "(", ")", "√", "=", "C", "π", "±", "⌫"].map(k => `<button class="${/[0-9.]/.test(k) ? "" : "op"}" data-k="${k}">${k}</button>`).join("")}</div><button class="xfer" id="cx">Transfer to answer</button>`;
  const disp = () => { el.querySelector("#cd").textContent = expr || "0"; };
  const ev = () => { const s = expr.replace(/×/g, "*").replace(/÷/g, "/").replace(/−/g, "-").replace(/π/g, "(" + Math.PI + ")").replace(/\^/g, "**").replace(/√\(/g, "Math.sqrt(");
    if (!/^[-+*/().\d\se]*$/.test(s.replace(/Math\.sqrt/g, "")) ) return NaN; try { return Function("return (" + s + ")")(); } catch (e) { return NaN; } };
  const tidy = v => isFinite(v) ? String(parseFloat(v.toPrecision(10))) : "Error";
  el.querySelector(".keys").addEventListener("click", e => { const k = e.target.dataset.k; if (!k) return;
    if (/[0-9.π(]/.test(k)) { if (just) expr = ""; expr += k; just = false; }
    else if (k === "√") { if (just) expr = ""; expr += "√("; just = false; }
    else if ("+−×÷^)".includes(k)) { expr += k; just = false; }
    else if (k === "C") expr = ""; else if (k === "⌫") expr = expr.slice(0, -1);
    else if (k === "=") { expr = tidy(ev()); just = true; }
    else if (k === "±") { expr = expr.startsWith("−") ? expr.slice(1) : "−" + expr; }
    disp(); });
  el.querySelector("#cx").addEventListener("click", () => { if (!xfer || !CTX) return; const v = tidy(ev()); if (v !== "Error") CTX.set(v); });
  let dx = 0, dy = 0, drag = false;
  el.querySelector(".ch").addEventListener("mousedown", e => { drag = true; dx = e.clientX - el.offsetLeft; dy = e.clientY - el.offsetTop; });
  document.addEventListener("mousemove", e => { if (drag) { el.style.left = (e.clientX - dx) + "px"; el.style.top = (e.clientY - dy) + "px"; el.style.right = "auto"; } });
  document.addEventListener("mouseup", () => (drag = false));
  return { toggle() { el.classList.toggle("hidden"); }, hide() { el.classList.add("hidden"); }, allowXfer(b) { xfer = !!b; const x = el.querySelector("#cx"); x.disabled = !xfer; x.style.opacity = xfer ? 1 : .4; } };
})();

/* ---------- home ---------- */
function modelTests() {
  if (!D.forms || !D.forms.length) return "";
  return `<div class="card"><h2>🏁 Full-length model tests</h2><div class="stat">${D.forms.length} fixed tests, each in the real test order and timing (2 h 14 min plus break). Take them in order, one per week.</div><div class="mtgrid">${D.forms.map((f, i) => {
    const h = S.history.filter(x => x.form === i); const last = h[0];
    const res = last ? last.secs.map(s => { const ms = last.mods.filter(m => m.sec === s); return s.toUpperCase() + " " + ms.reduce((a, m) => a + m.right, 0) + "/" + ms.reduce((a, m) => a + m.ids.length, 0); }).join(" · ") : "not taken";
    return `<button class="mt ${last ? "done" : ""}" onclick="startTest('full', ${i})"><b>Model Test ${i + 1}</b><span class="small">${res}</span></button>`; }).join("")}</div></div>`;
}
function home() {
  setExam(false); clearInterval(TIMER); CTX = null;
  const card = sec => { const done = D[sec].filter(x => S.practice[x.id] && S.practice[x.id].checked), ok = done.filter(x => S.practice[x.id].ok).length;
    return `<div class="card"><h2>${sec === "rw" ? "📖" : "📐"} ${SEC[sec].name}</h2><div class="stat">${D[sec].length} questions · test: 2 modules × ${SEC[sec].n} questions, ${SEC[sec].min} min each</div>
     <div class="stat">Practice: <b>${done.length}</b>/${D[sec].length} checked, <b>${ok}</b> correct</div><div class="barwrap"><div style="width:${100 * done.length / D[sec].length}%"></div></div>
     <button class="btn" onclick="startTest('${sec}')">Section test</button><button class="btn alt" onclick="practice('${sec}')">Practice all</button></div>`; };
  const topics = sec => DOMAINS[sec].map(dm => { const its = D[sec].filter(x => x.domain === dm); if (!its.length) return "";
    const skills = [...new Set(its.map(x => x.skill))];
    return `<div class="dom"><b>${esc(dm)}</b> <span class="small">${its.length} questions</span><div>${skills.map(sk => { const n = its.filter(x => x.skill === sk), dn = n.filter(x => S.practice[x.id] && S.practice[x.id].checked), ok = dn.filter(x => S.practice[x.id].ok).length;
      return `<button class="topicbtn" onclick="practice('${sec}', ${esc(JSON.stringify(dm))}, ${esc(JSON.stringify(sk))})"><span>${esc(sk)} <span class="small">(${n.length})</span></span><span class="small">${dn.length ? ok + "/" + dn.length + " correct" : "not started"}</span></button>`; }).join("")}</div></div>`; }).join("");
  const resume = S.current ? `<div class="card" style="border-color:#C98A1B;background:#FFFBEA"><b>Test in progress</b>, started ${S.current.started}. <button class="btn" onclick="resumeTest()">Resume</button> <button class="btn alt" onclick="quitTest()">Discard</button></div>` : "";
  const hist = S.history.length ? `<table class="hist"><tr><th>Date</th><th>Sections</th><th>Result</th><th></th></tr>` + S.history.map((h, k) => `<tr><td>${h.date}</td><td>${h.secs.map(s => SEC[s].name).join(" + ")}</td><td>${h.secs.map(s => { const ms = h.mods.filter(m => m.sec === s); return SEC[s].name.split(" ")[0] + " " + ms.reduce((a, m) => a + m.right, 0) + "/" + ms.reduce((a, m) => a + m.ids.length, 0); }).join(" · ")}</td><td><button class="btn alt" onclick="showResult(${k})">Review</button></td></tr>`).join("") + `</table>` : `<p class="note">No tests yet.</p>`;
  $("#app").innerHTML = `<div class="topbar"><div class="brand">SAT Practice</div><div class="tbtns"><button class="tb ghost" onclick="checkUpdate(true)">Check for updates</button><button class="tb ghost" onclick="exportData()">Save backup</button><label class="tb ghost" style="cursor:pointer">Load backup<input type="file" accept=".json" class="hidden" onchange="importData(this)"></label></div></div>
   <div class="home"><h1>SAT Practice</h1><div id="updBox"></div>
   <p class="note">Practice for the Digital SAT: Reading and Writing (2 modules × 27 questions, 32 min each) and Math (2 modules × 22 questions, 35 min each). Module 2 adapts to your Module 1 result. Every question has a full solution, why each option is right or wrong, and বাংলা অর্থ. Questions are original practice items, not official College Board questions.</p>
   ${resume}${modelTests()}<div class="card"><h2>📝 Random full test</h2><div class="stat">A new mix from the whole question bank: Reading and Writing, a 10-minute break, then Math · about 2 hours 14 minutes</div><button class="btn" onclick="startTest('full')">Start random full test</button></div>
   <div class="cards">${card("rw")}${card("math")}</div>
   <h3>Practice by topic</h3><p class="note">Pick a skill to practice only that question type.</p>
   <div class="cards"><div class="card"><h2>📖 Reading and Writing</h2>${topics("rw")}</div><div class="card"><h2>📐 Math</h2>${topics("math")}</div></div>
   <h3>History</h3>${hist}
   <p class="note" style="margin-top:24px">Tip: use <b>Save backup</b> now and then. Progress lives in this browser only. <button class="linkbtn" onclick="if(confirm('Delete ALL saved progress?')&&confirm('Are you sure?')){S=blank();save();home()}">Reset all progress</button></p>
   ${coffeeFooter()}</div>`;
}
function exportData() {
  const d = new Date(), p = n => String(n).padStart(2, "0");
  const name = `sat_progress_${d.getFullYear()}${p(d.getMonth() + 1)}${p(d.getDate())}_${p(d.getHours())}${p(d.getMinutes())}${p(d.getSeconds())}.json`;
  const url = URL.createObjectURL(new Blob([JSON.stringify(S, null, 1)], { type: "application/json" }));
  const a = document.createElement("a"); a.href = url; a.download = name; a.click(); setTimeout(() => URL.revokeObjectURL(url), 2000);
}
function importData(inp) {
  const f = inp.files[0]; if (!f) return; const r = new FileReader();
  r.onload = () => { try { const x = JSON.parse(r.result); if (!x.practice || !x.history) throw new Error("not a progress file"); if (confirm("Replace current progress with this backup?")) { S = Object.assign(blank(), x); save(); home(); } } catch (e) { alert("Could not load: " + e.message); } };
  r.readAsText(f);
}

/* ---------- support (buy me a coffee) ---------- */
const SUPPORT = { url: "https://app.airtm.com/send-or-request/send", to: "debapriyoguha@gmail.com" };
function coffeeFooter() { return `<div class="coffee-foot"><button class="coffee-btn" onclick="openCoffee()">☕ Buy me a coffee</button><div class="small">Found this app useful? A small coffee keeps it growing.</div></div>`; }
function openCoffee() {
  closeCoffee(); const m = document.createElement("div"); m.id = "coffeeModal"; m.className = "modal-bg"; m.onclick = e => { if (e.target === m) closeCoffee(); };
  m.innerHTML = `<div class="modal" role="dialog" aria-label="Buy me a coffee"><button class="modal-x" onclick="closeCoffee()" title="Close">✕</button>
    <h2>☕ Buy me a coffee</h2><p>If this app helped your preparation, you can send any amount in one of two ways.</p><h3 class="opt1">From anywhere: Airtm</h3>
    <ol><li>Open Airtm Send: <a class="btn" href="${SUPPORT.url}" target="_blank" rel="noopener">Open Airtm ↗</a></li>
    <li>Send to this email:<div class="copyrow"><code>${SUPPORT.to}</code> <button class="btn alt" onclick="copyCoffee(this)">Copy</button></div></li><li>Choose any amount and confirm.</li></ol>
    <h3 class="opt2">From Bangladesh: Bangla QR</h3><p class="small">Scan with bKash, any bank app, Nagad, Rocket or any other app that supports Bangla QR, then choose Send Money.</p><img class="qrimg" src="assets/bangla-qr.png" alt="Bangla QR code for bKash Send Money">
    <p class="small verify">To check: the receiver is <b>Deba Priyo Guha</b> (bKash <b>01820886459</b>). Please make sure these match before you send.</p>
    <p class="small">Thank you for your support!</p></div>`;
  document.body.appendChild(m);
}
function closeCoffee() { const m = document.getElementById("coffeeModal"); if (m) m.remove(); }
function copyCoffee(b) {
  const done = () => { b.textContent = "Copied ✓"; setTimeout(() => (b.textContent = "Copy"), 1500); };
  const fallback = () => { const t = document.createElement("textarea"); t.value = SUPPORT.to; document.body.appendChild(t); t.select(); try { document.execCommand("copy"); done(); } catch (e) { alert("Copy this email: " + SUPPORT.to); } t.remove(); };
  try { if (navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(SUPPORT.to).then(done, fallback); else fallback(); } catch (e) { fallback(); }
}
document.addEventListener("keydown", e => { if (e.key === "Escape") { closeCoffee(); const r = document.getElementById("refModal"); if (r) r.remove(); } });

/* ---------- update checker ---------- */
const APP_VERSION = "2026.12.20.4";
const ONLINE_URL = "https://debapriyoguha.github.io/sat/practice/";
const ZIP_URL = "https://github.com/DebaPriyoGuha/sat/releases/latest/download/sat-practice.zip";
function isOnlineCopy() { return location.protocol === "https:" && location.hostname.endsWith("github.io"); }
async function checkUpdate(manual) {
  const box = document.getElementById("updBox");
  if (isOnlineCopy()) { if (manual && box) box.innerHTML = `<div class="upd ok">You are using the online version, which is always the latest (version ${APP_VERSION}).</div>`; return; }
  if (manual && box) box.innerHTML = `<div class="upd">Checking for updates…</div>`;
  try {
    const r = await fetch(ONLINE_URL + "version.json?t=" + Date.now(), { cache: "no-store" }); const v = await r.json(); if (!box) return;
    if (v.version > APP_VERSION) box.innerHTML = `<div class="upd new"><b>A new version is available</b> (${v.version}; you have ${APP_VERSION}). ${v.notes || ""}<br><a class="btn" href="${ZIP_URL}">⬇ Download latest (ZIP)</a> <a class="btn alt" href="${ONLINE_URL}" target="_blank" rel="noopener">Open online version</a><div class="small">Before replacing your folder, click <b>Save backup</b>.</div></div>`;
    else if (manual) box.innerHTML = `<div class="upd ok">You have the latest version (${APP_VERSION}).</div>`;
  } catch (e) { if (manual && box) box.innerHTML = `<div class="upd">Could not check for updates (no internet?). Latest version: <a href="${ZIP_URL}">ZIP</a>.</div>`; }
}
window.addEventListener("beforeunload", save);
home();
setTimeout(() => checkUpdate(false), 800);

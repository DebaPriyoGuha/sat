// Smoke test: run the SAT app in a fake DOM, take Model Test 1 end to end, and practice.
const fs = require("fs"), vm = require("vm"), path = require("path");
const APP = [path.join(__dirname, "../SAT Practice App"), path.join(__dirname, "../../practice")].find(p => fs.existsSync(path.join(p, "index.html")));
const el = () => ({ innerHTML: "", textContent: "", style: {}, classList: { toggle() {}, add() {}, remove() {} }, dataset: {}, addEventListener() {}, querySelector: () => el(), appendChild() {}, remove() {}, closest: () => el(), set onclick(f) {} });
const store = {};
const ctx = { console, setTimeout: () => 0, setInterval: () => 0, clearInterval() {}, alert() {}, confirm: () => true, scrollTo() {}, Blob: function () {}, URL: { createObjectURL() {}, revokeObjectURL() {} },
  localStorage: { getItem: k => store[k] || null, setItem: (k, v) => (store[k] = v) }, location: { protocol: "file:", hostname: "" }, fetch: () => Promise.reject(new Error("offline")),
  speechSynthesis: { cancel() {}, speak() {}, getVoices: () => [] }, SpeechSynthesisUtterance: function () {}, navigator: {}, addEventListener() {},
  document: { querySelector: () => app, getElementById: () => null, createElement: el, body: { appendChild() {}, classList: { toggle() {} } }, addEventListener() {} } };
const app = el(); ctx.window = ctx;
vm.createContext(ctx);
vm.runInContext(fs.readFileSync(path.join(APP, "data.js"), "utf8"), ctx);
vm.runInContext(fs.readFileSync(path.join(APP, "sat.js"), "utf8") + "\n;this.__ = {S: () => S, curMod, endModule, startTest, practice, pCheck, showResult, P: () => P, BY};", ctx);
const T = ctx.__, D = ctx.SAT; let fails = 0; const ok = (c, m) => { if (!c) { fails++; console.log("FAIL", m); } };
ok(D.forms.length === 10, "10 forms");
D.forms.forEach((f, i) => ["rw", "math"].forEach(s => ["m1", "easy", "hard"].forEach(l => { const ids = f[s][l]; ok(ids.length === (s === "rw" ? 27 : 22), `form ${i + 1} ${s} ${l} size ${ids.length}`); ok(new Set(ids).size === ids.length, "unique"); ids.forEach(id => ok(T.BY[id], "id " + id)); })));
T.startTest("full", 0); ok(/Before you begin/.test(app.innerHTML), "pre-test screen");
vm.runInContext("newModule();moduleIntro()", ctx); ok(/Directions/.test(app.innerHTML), "module intro directions");
let S = T.S(); // answer all correctly in module 1 -> hard module 2
const answerAll = good => { const M = T.curMod(); M.ids.forEach(id => { const q = T.BY[id]; M.ans[id] = q.kind === "spr" ? (good ? q.accept[0] : "999") : [good ? q.ans[0] : (q.ans[0] + 1) % 4]; }); };
answerAll(true); T.endModule(); ok(T.curMod().level === "hard", "hard module 2 after good M1"); ok(JSON.stringify(T.curMod().ids) === JSON.stringify(D.forms[0].rw.hard), "form hard ids");
answerAll(true); T.endModule(); S = T.S(); ok(S.current.brk, "break after R&W");
vm.runInContext("S.current.brk=false;newModule();", ctx); ok(T.curMod().sec === "math", "math next");
answerAll(false); T.endModule(); ok(T.curMod().level === "easy", "easy module 2 after weak M1");
answerAll(true); T.endModule(); S = T.S(); ok(!S.current && S.history[0].form === 0, "finished, saved form 0");
ok(/Your result/.test(app.innerHTML), "result page");
T.practice("math", "Algebra"); const P = T.P(); ok(/Practice/.test(app.innerHTML), "practice opens");
vm.runInContext("home()", ctx); ok(/Model Test 10/.test(app.innerHTML) && /Practice by topic/.test(app.innerHTML), "home lists model tests + topics");
console.log(fails ? `${fails} FAILURES` : "ALL TESTS PASSED");

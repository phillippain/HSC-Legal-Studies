/* Saves each writing tool's progress to the signed-in student's own OneDrive app folder.
   Off unless signin/config.js holds both IDs. See signin/README.md. */
(function () {
  "use strict";
  var C = window.LS_SIGNIN || {}, GUID = /^[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$/i;
  if (!GUID.test(C.clientId || "") || !GUID.test(C.tenantId || "")) return;

  var me = document.currentScript, BASE = new URL("../", me.src).href;
  var SCOPES = ["Files.ReadWrite.AppFolder"], ROOT = "https://graph.microsoft.com/v1.0/me/drive/special/approot:/";
  var META = "lsync-v1";

  // For each tool: its storage key, its file, and a count of the real work in it (0 = nothing worth keeping).
  var TOOLS = {
    "paragraph-lab": { key: "plab-v1", name: "Paragraph Lab", work: function (s) { return ((s.text || "").trim() ? 1 : 0) + Object.keys(s.up || {}).length; }, unit: "paragraph" },
    "question-lab": { key: "qlab-v1", name: "Question Lab", work: function (s) { var own = Object.keys(s.own || {}).filter(function (k) { var o = s.own[k]; return o.text || o.r1 || o.r2 || o.ext !== null; }).length; return own + ["un", "vdone", "trDone", "tfText", "tfDone"].reduce(function (a, k) { return a + Object.keys(s[k] || {}).length; }, 0); }, unit: "activity", units: "activities" },
    "be-the-marker": { key: "marker-v1", name: "Be the Marker", work: function (s) { return Object.keys(s.m || {}).filter(function (k) { var m = s.m[k]; return m.done || m.range !== null || m.why || (m.lv || []).some(function (x) { return x !== null; }); }).length; }, unit: "response" },
    "response-builder": { key: "rb-shelter-v1", name: "Response Builder", work: function (s) { return (s.hist || []).length + Object.keys(s.plans || {}).filter(function (k) { var p = s.plans[k]; return p.thesis || p.typed || p.ext !== null || p.timer || (p.paras || []).some(function (x) { return x.point || x.area || x.crit || x.counter || x.link || (x.ev || []).length; }); }).length; }, unit: "plan or timed response", units: "plans and timed responses" },
    "evidence-recall": { key: "recall-v1", name: "Evidence Recall", work: function (s) { return Object.keys(s.box || {}).length + Object.keys(s.use || {}).length + Object.keys(s.fix || {}).length; }, unit: "answer" },
    "rewrite-lab": { key: "rewrite-v1", name: "Rewrite Lab", work: function (s) { return (s.done || []).length + Object.keys(s.tried || {}).length + ((s.before || s.after || "").trim() ? 1 : 0); }, unit: "rewrite" },
    "counterpoint": { key: "counter-v1", name: "Counterpoint Trainer", work: function (s) { return Object.keys(s.r || {}).filter(function (k) { return s.r[k].found || s.r[k].text; }).length + Object.keys(s.sp || {}).length; }, unit: "round" },
    "intro-lab": { key: "ends-v1", name: "Introduction and Conclusion Lab", work: function (s) { return Object.keys(s.cut || {}).filter(function (k) { return s.cut[k].ok; }).length + Object.keys(s.pr || {}).length + (s.saved || []).length + Object.keys(s.d || {}).filter(function (k) { return (s.d[k].i + s.d[k].c).trim(); }).length; }, unit: "piece of work", units: "pieces of work" }
  };
  var HERE = me.getAttribute("data-tool");
  if (!TOOLS[HERE]) return;

  /* ---------- this device ---------- */
  var get = function (k) { try { return localStorage.getItem(k); } catch (e) { return null; } };
  var set = function (k, v) { if (v === null) localStorage.removeItem(k); else localStorage.setItem(k, v); };
  var meta = function () { var m = {}; try { m = JSON.parse(get(META) || "{}"); } catch (e) {} m.tools = m.tools || {}; return m; };
  var setTool = function (id, v) { var m = meta(); m.tools[id] = Object.assign(m.tools[id] || {}, v); set(META, JSON.stringify(m)); };
  var stashKey = function (owner, id) { return "lsync-stash:" + owner + ":" + id; };
  var work = function (id, raw) { try { return raw ? TOOLS[id].work(JSON.parse(raw)) : 0; } catch (e) { return 0; } };
  var describe = function (id, raw) { var n = work(id, raw), t = TOOLS[id]; return n === 1 ? "1 " + t.unit : n + " " + (t.units || t.unit + "s"); };
  var hash = function (s) { var a = 0xdeadbeef, b = 0x41c6ce57; for (var i = 0; i < s.length; i++) { var c = s.charCodeAt(i); a = Math.imul(a ^ c, 2654435761); b = Math.imul(b ^ c, 1597334677); } return (a >>> 0).toString(36) + (b >>> 0).toString(36) + s.length.toString(36); };

  /* ---------- the strip under the heading ---------- */
  var css = document.createElement("style");
  css.textContent = ".lsy{background:#fff;color:#1a1d2b;border-bottom:1px solid #d9dfe2;font-size:14px}.lsy-in{max-width:1120px;margin:0 auto;padding:8px 20px;display:flex;gap:10px;align-items:center;flex-wrap:wrap}.lsy-dot{width:10px;height:10px;border-radius:50%;background:#8b93a5;flex:none}.lsy[data-s=ok] .lsy-dot{background:#17693a}.lsy[data-s=busy] .lsy-dot{background:#e0a100}.lsy[data-s=bad] .lsy-dot{background:#a3212b}.lsy-msg{flex:1 1 220px}.lsy button,.lsd button{font:inherit;font-weight:600;border:1.5px solid #1B5E63;border-radius:10px;padding:6px 13px;background:#fff;color:#1B5E63;cursor:pointer}.lsy button.p,.lsd button.p{background:#1B5E63;color:#fff}.lsy button:focus-visible,.lsd button:focus-visible{outline:3px solid #ffd24a;outline-offset:2px}.lsd{border:0;border-radius:16px;padding:22px;max-width:520px;width:calc(100% - 32px);color:#1a1d2b;background:#fff;box-shadow:0 20px 60px rgba(0,0,0,.35)}.lsd::backdrop{background:rgba(10,14,40,.55)}.lsd h2{font-size:20px;margin:0 0 8px}.lsd p{margin:0 0 14px}.lsd div{display:grid;gap:8px}.lsd button{text-align:left;padding:10px 14px}.lsd small{display:block;font-weight:400}@media (prefers-color-scheme:dark){.lsy,.lsd{background:#1a2026;color:#eceff4;border-color:#33404a}.lsy button:not(.p),.lsd button:not(.p){background:#1a2026;color:#7fd0d6;border-color:#7fd0d6}}@media print{.lsy,.lsd{display:none!important}}";
  document.head.appendChild(css);
  var bar = document.createElement("div"); bar.className = "lsy"; bar.setAttribute("role", "status");
  bar.innerHTML = '<div class="lsy-in"><span class="lsy-dot"></span><span class="lsy-msg"></span></div>';
  var mast = document.querySelector("header.mast"); mast.parentNode.insertBefore(bar, mast.nextSibling);
  function show(state, msg, label, fn, primary) {
    bar.dataset.s = state; bar.querySelector(".lsy-msg").textContent = msg;
    var b = bar.querySelector("button"); if (b) b.remove();
    if (label) { b = document.createElement("button"); b.type = "button"; b.textContent = label; if (primary) b.className = "p"; b.onclick = fn; bar.firstChild.appendChild(b); }
  }
  function ask(title, text, options) { // resolves with the value of the button pressed; it has to be answered
    return new Promise(function (res) {
      var d = document.createElement("dialog"); d.className = "lsd"; d.innerHTML = "<h2></h2><p></p><div></div>";
      d.querySelector("h2").textContent = title; d.querySelector("p").textContent = text;
      options.forEach(function (o, i) { var b = document.createElement("button"); b.type = "button"; if (!i) b.className = "p"; b.textContent = o[1]; if (o[2]) { var s = document.createElement("small"); s.textContent = o[2]; b.appendChild(s); } b.onclick = function () { d.close(); d.remove(); res(o[0]); }; d.querySelector("div").appendChild(b); });
      d.addEventListener("cancel", function (e) { e.preventDefault(); });
      document.body.appendChild(d); d.showModal();
    });
  }

  /* ---------- Microsoft ---------- */
  var app, account = null, ready = false, busy = false, failed = 0, last = null, lastPush = 0;
  var uid = function () { return account.homeAccountId; };
  function err(code) { var e = new Error(code); e.code = code; return e; }
  function token() {
    return app.acquireTokenSilent({ scopes: SCOPES, account: account }).then(function (r) { return r.accessToken; }, function (e) {
      if (e instanceof window.msal.InteractionRequiredAuthError) throw err("signin"); throw e; });
  }
  function graph(path, opt) {
    return token().then(function (t) { opt = opt || {}; opt.headers = Object.assign({ Authorization: "Bearer " + t }, opt.headers || {}); return fetch(ROOT + path, opt); });
  }
  function read(id) { // null when nothing has been saved yet
    return graph(id + ".json").then(function (r) {
      if (r.status === 404) return null; if (!r.ok) throw err("http" + r.status);
      return r.json().then(function (item) { return fetch(item["@microsoft.graph.downloadUrl"], { cache: "no-store" }).then(function (f) { if (!f.ok) throw err("http" + f.status); return f.json(); }).then(function (f) {
        if (f.format !== 1 || f.tool !== id || typeof f.data !== "string") throw err("format"); JSON.parse(f.data);
        return { etag: item.eTag, data: f.data, at: f.savedAt }; }); });
    });
  }
  function write(id, raw, etag, name) {
    var h = { "Content-Type": "application/json" }; if (etag) h["If-Match"] = etag;
    var q = etag || name ? "" : "?@microsoft.graph.conflictBehavior=fail"; // first save must not replace a file made elsewhere
    return graph((name || id) + ".json:/content" + q, { method: "PUT", headers: h, body: JSON.stringify({ format: 1, tool: id, savedAt: new Date().toISOString(), data: raw }) }).then(function (r) {
      if (r.status === 412 || r.status === 409) throw err("changed"); if (!r.ok) throw err("http" + r.status); return r.json(); });
  }
  function push(id, raw, etag) { return write(id, raw, etag).then(function (item) { setTool(id, { owner: uid(), etag: item.eTag, synced: hash(raw) }); lastPush = Date.now(); }); }
  function adopt(id, remote) { set(TOOLS[id].key, remote.data); setTool(id, { owner: uid(), etag: remote.etag, synced: hash(remote.data) }); }
  var when = function (iso) { var d = new Date(iso); return isNaN(d) ? "earlier" : d.toLocaleString("en-AU", { day: "numeric", month: "short", hour: "numeric", minute: "2-digit" }); };

  // Brings this device and the account together. Resolves true if the page must reload to show different work.
  async function reconcile(id) {
    var key = TOOLS[id].key, start = get(key), m = meta().tools[id] || {}, mine = uid(), raw = start;
    if (m.owner && m.owner !== mine) { // another student's work: set it aside, never send it to this account
      if (raw && hash(raw) !== m.synced) set(stashKey(m.owner, id), JSON.stringify({ raw: raw, synced: m.synced || null }));
      set(key, null); raw = null; m = {}; var mm = meta(); delete mm.tools[id]; set(META, JSON.stringify(mm));
    }
    var kept = get(stashKey(mine, id));
    if (kept && m.owner !== mine && !work(id, raw)) { kept = JSON.parse(kept); raw = kept.raw; m = { owner: mine, synced: kept.synced }; set(key, raw); setTool(id, m); set(stashKey(mine, id), null); }
    var owned = m.owner === mine, local = raw && ((owned && m.synced) || work(id, raw)) ? raw : null;
    var remote = await read(id);
    if (get(key) !== raw && (get(key) || raw)) raw = local = get(key); // typed while we were asking

    if (!remote) {
      if (local && !owned && await ask("Add this work to your account?", "This device has " + describe(id, local) + " in " + TOOLS[id].name + " that is not linked to anyone. Is it yours?", [["yes", "Yes, it is mine. Add it"], ["no", "No, it belongs to someone else", "It stays on this device and is not sent to your account."]]) === "no") { set(stashKey("device", id), local); set(key, null); local = null; }
      if (local) await push(id, local, null); else setTool(id, { owner: mine, etag: null, synced: null });
    } else if (!local || (owned && hash(local) === m.synced) || local === remote.data) adopt(id, remote);
    else if (owned && hash(remote.data) === m.synced) await push(id, local, remote.etag);
    else {
      var pick = await ask("Which work do you want to keep?", TOOLS[id].name + " has different work on this device and in your account.", [["account", "Use the work in my account", describe(id, remote.data) + ", saved " + when(remote.at)], ["device", "Use the work on this device", describe(id, local)]]);
      if (pick === "account") { if (owned) await write(id, local, null, id + "-replaced"); else set(stashKey("device", id), local); adopt(id, remote); }
      else { await write(id, remote.data, null, id + "-replaced"); await push(id, local, remote.etag); }
    }
    return get(key) !== start;
  }

  /* ---------- running ---------- */
  function problem(e) {
    failed++; ready = e.code !== "signin" && ready;
    if (e.code === "signin") show("bad", "Your sign-in has expired. Your work is still on this device.", "Sign in again", signIn, true);
    else if (e.code === "format") { ready = false; show("bad", "The saved file in your account can't be read, so it has been left alone. Your work is still on this device.", "Sign out", signOut); }
    else show("bad", "Not saved to your account yet. Your work is still on this device" + (navigator.onLine === false ? ", and will save when you are back online." : ". Trying again soon."), "Try again", sync);
  }
  function saved() { failed = 0; show("ok", (account.name || account.username) + ": progress saved to your account", "Sign out", signOut); }
  async function sync() {
    if (busy || !account) return; busy = true; show("busy", "Checking your saved progress\u2026");
    try { var reload = await reconcile(HERE); ready = true; if (reload) { location.reload(); return; } saved(); }
    catch (e) { if (e.code === "changed") { busy = false; return sync(); } problem(e); }
    finally { busy = false; }
  }
  async function tick(force) {
    if (busy || !account) return;
    if (!ready) { if (failed && Date.now() - lastPush > Math.min(300, 15 * failed) * 1000) { lastPush = Date.now(); if (bar.dataset.s === "bad" && !/Sign/.test((bar.querySelector("button") || {}).textContent)) sync(); } return; }
    var m = meta().tools[HERE] || {}, raw = get(TOOLS[HERE].key);
    if (!raw || m.owner !== uid() || hash(raw) === m.synced || (!m.synced && !work(HERE, raw))) { last = raw; return; }
    var settled = raw === last, wait = failed ? Math.min(300, 10 * failed) * 1000 : 20000; last = raw;
    if (!force && (failed ? Date.now() - lastPush < wait : !settled && Date.now() - lastPush < wait)) return;
    busy = true; lastPush = Date.now(); if (!failed) show("busy", "Saving\u2026");
    try { await push(HERE, raw, m.etag); saved(); }
    catch (e) { if (e.code === "changed") { busy = false; return sync(); } problem(e); }
    finally { busy = false; }
  }
  async function signIn() {
    show("busy", "Finish signing in using the Microsoft window\u2026");
    try { var r = await app.loginPopup({ scopes: SCOPES, prompt: "select_account" }); app.setActiveAccount(r.account); account = r.account; var m = meta(); m.user = uid(); set(META, JSON.stringify(m)); await sync(); }
    catch (e) { offer(/popup_window|empty_window/.test(e.errorCode || "") ? "The sign-in window was blocked. Allow pop-ups for this site, then try again." : e.errorCode === "user_cancelled" ? "" : "Sign-in did not finish. Your work is still saved on this device."); }
  }
  async function signOut() {
    if (busy) return; busy = true; show("busy", "Saving before you sign out\u2026"); var mine = uid(), left = [];
    for (var id in TOOLS) { var m = meta().tools[id] || {}, raw = get(TOOLS[id].key); if (!raw || m.owner !== mine || hash(raw) === m.synced || (!m.synced && !work(id, raw))) continue; try { await push(id, raw, m.etag); } catch (e) { left.push(id); } }
    if (left.length && await ask("Some work has not been saved", "The latest changes in " + left.map(function (i) { return TOOLS[i].name; }).join(" and ") + " could not be sent to your account.", [["stay", "Stay signed in"], ["go", "Sign out anyway", "The changes are kept on this device for the next time you sign in here."]]) === "stay") { busy = false; return sync(); }
    for (id in TOOLS) { // leave nothing of this student's on screen for the next person
      if ((meta().tools[id] || {}).owner !== mine) continue; var key = TOOLS[id].key;
      if (left.indexOf(id) >= 0) set(stashKey(mine, id), JSON.stringify({ raw: get(key), synced: meta().tools[id].synced || null }));
      var dev = get(stashKey("device", id)); set(key, dev); set(stashKey("device", id), null);
    }
    try { await app.clearCache({ account: account }); } catch (e) {}
    set(META, null); location.reload();
  }
  function offer(msg) { show(msg ? "bad" : "off", msg || "Sign in to save your progress and open it on any device.", "Sign in with your school account", signIn, true); }

  window.addEventListener("storage", function (e) { // signed out, or someone else signed in, in another tab
    if (e.key !== META || !account) return; var u = null; try { u = JSON.parse(e.newValue || "{}").user; } catch (x) {} if (u !== uid()) location.reload(); });
  document.addEventListener("visibilitychange", function () { if (document.visibilityState === "hidden") tick(true); });
  window.addEventListener("online", function () { if (failed) { if (ready) tick(true); else sync(); } });

  var s = document.createElement("script"); s.src = BASE + "signin/msal-browser.min.js";
  s.onerror = function () { bar.remove(); };
  s.onload = async function () {
    try {
      app = new window.msal.PublicClientApplication({ auth: { clientId: C.clientId, authority: "https://login.microsoftonline.com/" + C.tenantId, redirectUri: BASE + "auth.html" }, cache: { cacheLocation: "localStorage" } });
      await app.initialize();
      var who = meta().user; account = app.getAllAccounts().filter(function (a) { return a.homeAccountId === who; })[0] || null;
      if (account) await sync(); else offer();
      setInterval(tick, 4000);
    } catch (e) { bar.remove(); }
  };
  document.head.appendChild(s);
})();

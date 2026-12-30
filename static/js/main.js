/* mini-booking 前端交互：即時搜索/篩選/排序、預約彈窗、toast、localStorage 我的預約、undo */
"use strict";
const $ = (s) => document.querySelector(s);
const page = document.body.dataset.page;
const LS_KEY = "mbBookings";
let SERVICES = [];
const state = { q: "", cat: "全部", sort: "date" };

const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
const remaining = (s) => s.cap - s.reg;
const BADGE = { full: ["已滿", "full"], almost_full: ["即將滿額", "almost"], open: ["報名中", "open"] };

async function loadServices() {
  const r = await fetch("/api/services");
  SERVICES = await r.json();
}

/* ---------- localStorage ---------- */
const readLocal = () => JSON.parse(localStorage.getItem(LS_KEY) || "[]");
function saveLocal(rec) {
  const list = readLocal();
  list.push(rec);
  localStorage.setItem(LS_KEY, JSON.stringify(list));
}

/* ---------- toast ---------- */
function toast(msg, type = "info", action = null, ttl = 5000) {
  const el = document.createElement("div");
  el.className = "toast " + type;
  el.innerHTML = `<span>${esc(msg)}</span>`;
  if (action) {
    const b = document.createElement("button");
    b.textContent = action.label;
    b.onclick = () => { action.fn(); el.remove(); };
    el.appendChild(b);
  }
  $("#toasts").appendChild(el);
  setTimeout(() => el.remove(), ttl);
}

/* ---------- 列表：即時搜索/篩選/排序 ---------- */
function filtered() {
  let list = SERVICES.filter((s) => state.cat === "全部" || s.cat === state.cat);
  if (state.q) {
    const q = state.q.toLowerCase();
    list = list.filter((s) => (s.title + " " + s.org + " " + s.desc.join(" ")).toLowerCase().includes(q));
  }
  if (state.sort === "date") list.sort((a, b) => a.date.localeCompare(b.date));
  if (state.sort === "remaining") list.sort((a, b) => remaining(a) - remaining(b));
  if (state.sort === "name") list.sort((a, b) => a.title.localeCompare(b.title, "zh-Hant"));
  return list;
}

function cardHTML(s) {
  const pct = Math.round((s.reg / s.cap) * 100);
  return `<article class="card">
    <div class="ph"><img src="/static/${esc(s.img)}" alt="${esc(s.title)}"><span class="badge-cat">${esc(s.cat)}</span><span class="badge-state ${BADGE[s.badge][1]}">${BADGE[s.badge][0]}</span></div>
    <div class="card-b">
      <h3>${esc(s.title)}</h3>
      <p class="org">${esc(s.org)}</p>
      <p class="date">${esc(s.date)}</p>
      <div class="cap"><div class="bar"><i class="${pct >= 90 ? "hot" : ""}" style="width:${pct}%"></i></div><span>剩餘 ${remaining(s)}</span></div>
      <div class="card-f"><span class="fee">${esc(s.fee)}</span><a class="detail-link" href="/services/${s.id}">詳情</a><button class="btn-book book-btn" data-id="${s.id}">預約</button></div>
    </div>
  </article>`;
}

function renderList() {
  const list = filtered();
  $("#grid").innerHTML = list.map(cardHTML).join("");
  $("#empty").hidden = list.length > 0;
}

function renderPills() {
  const cats = ["全部", ...new Set(SERVICES.map((s) => s.cat))];
  $("#pills").innerHTML = cats.map((c) =>
    `<button class="chip ${c === state.cat ? "on" : ""}" data-cat="${esc(c)}">${esc(c)}</button>`).join("");
}

function initList() {
  renderPills();
  renderList();
  $("#stTotal").textContent = SERVICES.length;
  $("#q").addEventListener("input", (e) => { state.q = e.target.value.trim(); renderList(); });
  $("#qBtn").addEventListener("click", () => { state.q = $("#q").value.trim(); renderList(); });
  $("#pills").addEventListener("click", (e) => {
    const b = e.target.closest(".chip");
    if (!b) return;
    state.cat = b.dataset.cat;
    renderPills(); renderList();
  });
  $("#sort").addEventListener("change", (e) => { state.sort = e.target.value; renderList(); });
  $("#grid").addEventListener("click", (e) => {
    const b = e.target.closest(".book-btn");
    if (b) openModal(+b.dataset.id);
  });
}

/* ---------- 預約彈窗 ---------- */
let modalId = null;
function openModal(id) {
  const s = SERVICES.find((x) => x.id === id);
  if (!s) return;
  modalId = id;
  $("#mTitle").textContent = "預約：" + s.title;
  $("#mSub").textContent = `${s.org} · ${s.date} · ${s.fee} · 剩餘 ${remaining(s)}`;
  $("#fErr").hidden = true;
  $("#bkForm").reset();
  $("#scrim").classList.add("show");
  $("#modal").classList.add("show");
  $("#modal").setAttribute("aria-hidden", "false");
  setTimeout(() => $("#fName").focus(), 120);
}
function closeModal() {
  $("#scrim").classList.remove("show");
  $("#modal").classList.remove("show");
  $("#modal").setAttribute("aria-hidden", "true");
  modalId = null;
}

async function submitBooking(e) {
  e.preventDefault();
  const body = {
    service_id: modalId,
    name: $("#fName").value.trim(),
    contact: $("#fContact").value.trim(),
  };
  const r = await fetch("/api/bookings", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  const data = await r.json();
  if (!r.ok) {
    $("#fErr").textContent = data.error || "預約失敗";
    $("#fErr").hidden = false;
    toast(data.error || "預約失敗", "error");
    return;
  }
  const b = data.booking;
  const s = SERVICES.find((x) => x.id === b.service_id);
  saveLocal({ id: b.id, service_id: b.service_id, title: s.title, img: s.img, date: s.date });
  closeModal();
  toast("預約成功：" + s.title, "success");
  await refresh();
}

/* ---------- 我的預約：取消 / undo ---------- */
async function renderBookings() {
  const recs = readLocal();
  const list = $("#bkList");
  if (!recs.length) {
    list.innerHTML = "";
    $("#bkEmpty").hidden = false;
    return;
  }
  $("#bkEmpty").hidden = true;
  const items = await Promise.all(readLocal().map(async (rec) => {
    const id = Number(rec.id);  // localStorage 來源強制數值化，防止屬性注入
    const r = await fetch(`/api/bookings/${id}`);
    const status = r.ok ? (await r.json()).status : "unknown";
    return { ...rec, id, status };
  }));
  list.innerHTML = items.map((it) => `
    <div class="bk-item">
      <img src="/static/${esc(it.img)}" alt="">
      <div><h3>${esc(it.title)}</h3><p class="meta">${esc(it.date)} · 預約 #${it.id}</p></div>
      <span class="bk-status ${esc(it.status)}">${it.status === "active" ? "有效" : it.status === "cancelled" ? "已取消" : "未知"}</span>
      <div class="bk-actions">
        ${it.status === "active" ? `<button class="btn-ghost" data-cancel="${it.id}">取消</button>` : ""}
        ${it.status === "cancelled" ? `<button class="btn-ghost restore" data-restore="${it.id}">復原</button>` : ""}
      </div>
    </div>`).join("");
}

async function cancelBooking(id) {
  const r = await fetch(`/api/bookings/${id}/cancel`, { method: "POST" });
  const d = await r.json();
  if (!r.ok) { toast(d.error || "取消失敗", "error"); return; }
  toast("已取消預約，名額回退", "info", { label: "undo", fn: () => restoreBooking(id) }, 6000);
  await refresh();
}

async function restoreBooking(id) {
  const r = await fetch(`/api/bookings/${id}/restore`, { method: "POST" });
  const d = await r.json();
  if (!r.ok) { toast(d.error || "復原失敗", "error"); return; }
  toast("已復原預約", "success");
  await refresh();
}

async function refresh() {
  await loadServices();
  if (page === "list") renderList();
  if (page === "bookings") renderBookings();
  if (page === "detail") {
    // 詳情頁側欄名額與伺服器同步（預約/取消/undo 後）
    const btn = document.querySelector(".book-btn");
    const s = btn && SERVICES.find((x) => x.id === +btn.dataset.id);
    const el = $("#dCap");
    if (s && el) el.textContent = `${s.reg} / ${s.cap}（剩餘 ${remaining(s)}）`;
  }
}

/* ---------- 初始化 ---------- */
(async function init() {
  await loadServices();
  const burger = $("#navBurger");
  if (burger) burger.addEventListener("click", () => {
    const open = $("#navLinks").classList.toggle("open");
    burger.setAttribute("aria-expanded", String(open));
  });
  $("#mClose").addEventListener("click", closeModal);
  $("#scrim").addEventListener("click", closeModal);
  document.addEventListener("keydown", (e) => { if (e.key === "Escape") closeModal(); });
  $("#bkForm").addEventListener("submit", submitBooking);
  $("#navCta").addEventListener("click", () => {
    const s = SERVICES.find((x) => remaining(x) > 0);
    if (s) openModal(s.id);
    else toast("暫無可預約服務", "error");
  });
  if (page === "list") initList();
  if (page === "detail") {
    document.querySelectorAll(".book-btn").forEach((b) =>
      b.addEventListener("click", () => openModal(+b.dataset.id)));
  }
  if (page === "bookings") {
    renderBookings();
    $("#bkList").addEventListener("click", (e) => {
      const c = e.target.closest("[data-cancel]");
      const r = e.target.closest("[data-restore]");
      if (c) cancelBooking(+c.dataset.cancel);
      if (r) restoreBooking(+r.dataset.restore);
    });
  }
})();
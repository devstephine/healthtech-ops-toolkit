const $ = id => document.getElementById(id);
const show = (el, obj) => { el.textContent = JSON.stringify(obj, null, 2); };

async function call(url, opts) {
  const r = await fetch(url, opts);
  const text = await r.text();
  let body; try { body = JSON.parse(text); } catch { body = text; }
  if (!r.ok) throw new Error(`HTTP ${r.status}: ${JSON.stringify(body)}`);
  return body;
}

async function health() {
  try {
    const d = await call("/api/health");
    $("status").textContent = `ok (${d.service} v${d.version}, source=${d.source})`;
  } catch { $("status").textContent = "unreachable"; }
}

document.body.addEventListener("click", async e => {
  const act = e.target.dataset?.act;
  if (!act) return;
  try {
    if (act === "system")  show($("sys-out"), await call("/api/diagnostics/system"));
    if (act === "dns")     show($("dns-out"), await call(`/api/diagnostics/dns?host=${encodeURIComponent($("dns-host").value)}`));
    if (act === "tcp") {
      const body = { host: $("tcp-host").value, port: Number($("tcp-port").value) };
      show($("tcp-out"), await call("/api/diagnostics/tcp", {
        method: "POST", headers: {"Content-Type": "application/json"}, body: JSON.stringify(body)
      }));
    }
    if (act === "service") show($("svc-out"), await call(`/api/diagnostics/service?name=${encodeURIComponent($("svc-name").value)}`));
    if (act === "automate") show($("auto-out"), await call("/api/automation/run", { method: "POST" }));
        if (act === "security") show($("sec-out"), await call("/api/security"));
    } catch (err) { alert(err.message); }
});

async function loadIncidents() {
  const rows = await call("/api/incidents");
  const tb = $("inc-table").querySelector("tbody");
  tb.innerHTML = "";
  for (const i of rows) {
    const tr = document.createElement("tr");
    tr.innerHTML = `<td>${i.id}</td><td>${i.title}</td><td>${i.severity}</td>
      <td>${i.status}</td><td>${i.created_at}</td>
      <td><button data-del="${i.id}">Delete</button></td>`;
    tb.appendChild(tr);
  }
}

document.body.addEventListener("click", async e => {
  const id = e.target.dataset?.del;
  if (!id) return;
  if (!confirm(`Delete incident #${id}?`)) return;
  try {
    await call(`/api/incidents/${id}`, { method: "DELETE" });
    await loadIncidents();
  } catch (err) { alert(err.message); }
});

$("inc-form").addEventListener("submit", async e => {
  e.preventDefault();
  const payload = {
    title: $("inc-title").value.trim(),
    severity: $("inc-sev").value,
    description: $("inc-desc").value.trim() || null,
  };
  try {
    await call("/api/incidents", {
      method: "POST", headers: {"Content-Type": "application/json"},
      body: JSON.stringify(payload)
    });
    e.target.reset();
    await loadIncidents();
  } catch (err) { alert(err.message); }
});

health();
loadIncidents();
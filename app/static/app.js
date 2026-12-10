async function checkHealth() {
  const el = document.getElementById("status");
  try {
    const r = await fetch("/api/health");
    const d = await r.json();
    el.textContent = `${d.status} (${d.service} v${d.version}, source=${d.source})`;
  } catch { el.textContent = "unreachable"; }
}
checkHealth();
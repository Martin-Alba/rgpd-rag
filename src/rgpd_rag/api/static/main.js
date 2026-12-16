// The web UI: asks the streaming API (/api/ask/stream), shows the progress and the answer with
// its citations, and opens the cited articles. Loaded as a module (deferred, strict mode).

const $ = (id) => document.getElementById(id);
const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const seconds = (ms) => `${(ms / 1000).toFixed(1).replace(".", ",")} s`;
// Only official BOE links: a javascript: URL in the data would otherwise run on click.
const BOE_URL = /^https:\/\/www\.boe\.es\//;
// "RGPD-art-6" → "RGPD art. 6"; with a paragraph index → "RGPD art. 6.3"
const ref = (id, block) => {
  const m = /^(RGPD|LOPDGDD)-(art|cons|da|df|dt|dd)-?([\w-]*)$/.exec(id);
  if (!m) return id;
  const kind = { art: "art.", cons: "cons.", da: "DA", df: "DF", dt: "DT", dd: "DD" }[m[2]];
  return `${m[1]} ${kind} ${m[3]}${block !== undefined ? "." + (block + 1) : ""}`.trim();
};
const tagRef = (tag) => { const i = tag.lastIndexOf("."); return i < 0 ? tag : ref(tag.slice(0, i), +tag.slice(i + 1) - 1); };

// ------------------------------------------------------------------ theme switch
const themeBtn = $("theme");
themeBtn.setAttribute("aria-checked", String(document.documentElement.classList.contains("dark")));
themeBtn.onclick = () => {
  const dark = themeBtn.getAttribute("aria-checked") !== "true";
  document.documentElement.classList.toggle("dark", dark);
  themeBtn.setAttribute("aria-checked", String(dark));
  try { localStorage.setItem("theme", dark ? "dark" : "light"); } catch (e) {}
};

// ------------------------------------------------------------------ examples
const EXAMPLES = [
  "Nos han hackeado la base de datos de clientes, ¿a quién hay que avisar?",
  "¿Mi jefe puede leer los correos de mi cuenta del trabajo?",
  "¿Con qué edad puede un menor dar su consentimiento en España?",
];
$("examples").innerHTML = "Por ejemplo: " + EXAMPLES.map((q, i) => `<button type="button" data-i="${i}">${esc(q)}</button>`).join(" · ");
$("examples").querySelectorAll("button").forEach((b) => b.onclick = () => { $("q").value = EXAMPLES[+b.dataset.i]; fitQuestion(); ask(); });

// The field's height follows its text, animated (CSS transition on height). To animate it the
// new height has to be an explicit number: measure the text at height auto, put the old height
// back, then set the new one. The CSS max-height (14 lines) still caps it.
function fitQuestion() {
  const q = $("q"), cs = getComputedStyle(q);
  const from = q.offsetHeight;
  q.style.transition = "none"; q.style.height = "auto";
  const border = parseFloat(cs.borderTopWidth) + parseFloat(cs.borderBottomWidth);
  const to = Math.min(q.scrollHeight + border, parseFloat(cs.maxHeight) || Infinity);
  q.style.height = from + "px";
  void q.offsetHeight;  // apply the old height before re-enabling the transition
  q.style.transition = ""; q.style.height = to + "px";
}
$("q").addEventListener("input", fitQuestion);
window.addEventListener("resize", fitQuestion);  // a narrower field wraps into more lines

// The field starts empty; its placeholder suggests a different question every few seconds.
// It holds still while the field has focus, so it doesn't move while the user is about to type.
const SUGGESTIONS = [
  "¿Puedo poner cámaras de vigilancia en mi tienda?",
  "¿Cuánto tiempo tiene una empresa para responder si pido mis datos?",
  "¿Puedo pedir que una web borre mis datos?",
  "¿Mi empresa necesita un delegado de protección de datos?",
  "¿Pueden publicar mi foto en la web de la empresa sin preguntarme?",
];
let suggestion = 0;
setInterval(() => {
  const q = $("q");
  if (q.value || document.activeElement === q || document.hidden) return;
  q.classList.add("swap");
  setTimeout(() => {
    suggestion = (suggestion + 1) % SUGGESTIONS.length;
    q.placeholder = SUGGESTIONS[suggestion];
    q.classList.remove("swap");
  }, 300);
}, 4000);

// ------------------------------------------------------------------ progress
// The pipeline's stages, as the user sees them: three phases, a sentence each.
const PHASES = 3;
const STAGE = {
  search: { phase: 0, text: "Buscando en el RGPD y la LOPDGDD" },
  check: { phase: 1, text: "Comprobando que los artículos contienen la respuesta" },
  agent: { phase: 1, text: "Ampliando la búsqueda a otros artículos" },
  answer: { phase: 2, text: "Redactando la respuesta con sus citas" },
};
const SLOW_MS = 20000;  // only then a notice; no clock on screen

function progress() {
  $("progress").innerHTML = `
    <div class="pg" role="status" aria-live="polite">
      <div class="pg-bar"><span></span><span></span><span></span></div>
      <div class="pg-line"><span class="pg-step"></span><span class="pg-text">Enviando la pregunta…</span>
        <button type="button" class="pg-cancel" id="cancel">Cancelar</button></div>
      <p class="pg-slow" id="slow" hidden>Está tardando más de lo habitual. Puede esperar o cancelar la consulta.</p>
    </div>`;
  const log = [];   // finished stages: { text, sub }
  let actions = []; // agent steps, attached to its stage when it ends
  let total = 0, stageStart = performance.now();
  const timer = setInterval(() => { const s = $("slow"); if (s) s.hidden = performance.now() - stageStart < SLOW_MS; }, 1000);
  return {
    stage(e) {
      if (e.state === "running") {
        const { phase, text } = STAGE[e.stage];
        stageStart = performance.now(); $("slow").hidden = true;
        document.querySelectorAll(".pg-bar span").forEach((b, i) => b.className = i < phase ? "done" : i === phase ? "now" : "");
        document.querySelector(".pg-step").textContent = `Paso ${phase + 1} de ${PHASES}`;
        document.querySelector(".pg-text").textContent = text + "…";
        return;
      }
      total += e.ms;
      const t = seconds(e.ms);
      if (e.stage === "search") log.push({ text: `Búsqueda: ${e.found} artículos encontrados (${t})` });
      if (e.stage === "check") log.push({ text: `Comprobación: ${e.sufficient ? "los artículos parecen suficientes" : "no contienen la regla que responde"} (${t})` });
      if (e.stage === "answer") log.push({ text: e.state === "discarded" ? `Respuesta: descartada, solo citaba considerandos (${t})` : `Respuesta: redactada con sus citas (${t})` });
      if (e.stage === "agent") { log.push({ text: `Investigación: ${e.rule ? "regla encontrada en " + tagRef(e.rule) : "no encontró la regla"} (${t})`, sub: actions }); actions = []; }
    },
    step(s) {
      const a = s.args || {};
      if (s.tool === "buscar") actions.push(`Búsqueda «${a.consulta || ""}»`);
      else if (s.tool === "leer") actions.push(`Lectura de ${(Array.isArray(a.ids) ? a.ids : [a.ids]).map((i) => ref(String(i))).join(", ")}`);
      else if (s.tool === "terminar") actions.push(s.result.startsWith("sin terminar") ? s.result.charAt(0).toUpperCase() + s.result.slice(1) : a.regla ? `Regla en ${tagRef(String(a.regla))}` : "Sin regla");
    },
    done(data) {
      clearInterval(timer);
      const cited = new Set(data.answer.segments.flatMap((s) => s.citations.map((c) => c.article_id))).size;
      const dropped = data.answer.invalid_citations.length;
      const head = cited ? `${cited} ${cited === 1 ? "artículo citado" : "artículos citados"} · ` : "";
      $("progress").innerHTML = `<details class="pg-done"><summary>${head}Ver cómo se ha obtenido</summary>
        <ol>${log.map((l) => `<li>${esc(l.text)}${l.sub && l.sub.length ? `<ul>${l.sub.map((x) => `<li>${esc(x)}</li>`).join("")}</ul>` : ""}</li>`).join("")}</ol>
        ${dropped ? `<p class="pg-total">${dropped} ${dropped === 1 ? "cita descartada" : "citas descartadas"}: no correspondían a ningún apartado consultado.</p>` : ""}
        <p class="pg-total">Tiempo total: ${seconds(total)}</p></details>`;
    },
    fail(message) {
      clearInterval(timer);
      $("progress").innerHTML = `<div class="pg-error" role="alert"><strong>No ha sido posible responder.</strong> ${esc(message)}</div>`;
    },
    note(text) { clearInterval(timer); $("progress").innerHTML = `<p class="pg-note" role="status">${esc(text)}</p>`; },
  };
}

// ------------------------------------------------------------------ asking (streamed)
let controller = null;

async function ask() {
  const question = $("q").value.trim();
  if (question.length < 3 || controller) return;
  controller = new AbortController();
  const mine = controller;
  $("go").disabled = true; $("examples").hidden = true;
  $("answer").innerHTML = ""; $("aside").classList.remove("open"); asideHint();
  const p = progress();
  $("cancel").onclick = () => mine.abort();
  let finished = false;
  try {
    const res = await fetch("/api/ask/stream", {
      method: "POST", headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ question }), signal: mine.signal,
    });
    if (!res.ok || !res.body) {
      const data = await res.json().catch(() => null);
      p.fail(typeof data?.detail === "string" ? data.detail : `Error ${res.status}. Inténtelo de nuevo.`);
      finished = true;
      return;
    }
    const reader = res.body.getReader(), decoder = new TextDecoder();
    let buffer = "";
    for (;;) {
      const { value, done } = await reader.read();
      if (done) break;
      buffer += decoder.decode(value, { stream: true });
      let cut;
      while ((cut = buffer.indexOf("\n\n")) >= 0) {
        const block = buffer.slice(0, cut); buffer = buffer.slice(cut + 2);
        const data = block.split("\n").filter((l) => l.startsWith("data: ")).map((l) => l.slice(6)).join("\n");
        if (!data) continue;
        const e = JSON.parse(data);
        if (e.event === "stage") p.stage(e);
        else if (e.event === "agent_step") p.step(e);
        else if (e.event === "error") { p.fail(e.detail); finished = true; }
        else if (e.event === "result") { p.done(e.data); show(e.data); finished = true; }
      }
    }
    if (!finished) p.fail("La conexión se ha interrumpido. Inténtelo de nuevo.");
  } catch (err) {
    if (mine.signal.aborted) p.note("Consulta cancelada.");
    else p.fail("No se ha podido conectar con el servidor.");
  } finally {
    controller = null; $("go").disabled = false;
  }
}

// ------------------------------------------------------------------ answer and sources
let current = null;

function show(d) {
  const a = d.answer;
  if (a.refused) { $("answer").innerHTML = `<p class="notice">El modelo no ha respondido a esta pregunta.</p>`; return; }
  if (a.insufficient) {
    $("answer").innerHTML = `<p class="notice">${esc(a.segments.map((s) => s.text).join(""))}</p>`;
    return;
  }
  const order = [], blocks = {};
  let html = "<p>";
  for (const seg of a.segments) {
    html += esc(seg.text).replace(/\n\n/g, "</p><p>");
    const seen = new Set();
    for (const c of seg.citations) {
      if (!order.includes(c.article_id)) order.push(c.article_id);
      (blocks[c.article_id] ??= new Set());
      for (let i = c.start_block; i < c.end_block; i++) blocks[c.article_id].add(i);
      if (seen.has(c.article_id)) continue;  // one number per article and sentence
      seen.add(c.article_id);
      const here = seg.citations.filter((x) => x.article_id === c.article_id).map((x) => x.start_block);
      html += `<a href="#" class="cite" data-id="${esc(c.article_id)}" data-b="${here.join(",")}">${order.indexOf(c.article_id) + 1}</a>`;
    }
  }
  $("answer").innerHTML = html + "</p>";
  current = { src: Object.fromEntries(d.sources.map((s) => [s.id, s])), order, blocks };
  list();
  document.querySelectorAll("a.cite").forEach((el) => el.onclick = (ev) => {
    ev.preventDefault();
    document.querySelectorAll("a.cite.on").forEach((x) => x.classList.remove("on")); el.classList.add("on");
    article(el.dataset.id, el.dataset.b.split(",").map(Number));
    $("aside").classList.add("open");
  });
}

function asideHint() { current = null; $("asideBody").innerHTML = `<h2>Artículos citados</h2><p class="hint">Aparecerán aquí cuando termine la respuesta.</p>`; }
const closeBtn = () => `<button class="link close-narrow" type="button" data-close>Cerrar</button>`;
function bindClose() {
  document.querySelectorAll("[data-close]").forEach((b) => b.onclick = () => { $("aside").classList.remove("open"); document.querySelector("a.cite.on")?.focus(); });
}

function list() {
  const { src, order, blocks } = current;
  $("asideBody").innerHTML = closeBtn() + `<h2>Artículos citados</h2><ol class="cited">${order.map((id, i) => {
    const [law, heading] = src[id].title.split(" · ");
    const n = blocks[id].size;
    return `<li><button type="button" data-id="${esc(id)}"><span class="n">${i + 1}</span><span><span class="t">${esc(heading || src[id].title)}</span>
      <span class="c">${esc(law)} · ${n} ${n === 1 ? "apartado citado" : "apartados citados"}</span></span></button></li>`;
  }).join("")}</ol>`;
  bindClose();
  document.querySelectorAll(".cited button").forEach((b) => b.onclick = () => article(b.dataset.id, [...current.blocks[b.dataset.id]]));
}

function article(id, on) {
  const s = current.src[id];
  if (!s) return;
  $("asideBody").innerHTML = `<div class="article"><div class="article-head">${closeBtn()}<button class="link" type="button" id="back">← Artículos citados</button>
    <h3>${esc(s.title)}</h3><div class="ctx">${esc(s.context)}</div></div>
    ${s.paragraphs.map((p, i) => `<p class="${on.includes(i) ? "on" : ""}" id="ap${i}">${esc(p)}</p>`).join("")}
    ${BOE_URL.test(s.url) ? `<a class="boe" href="${esc(s.url)}" target="_blank" rel="noopener">Ver en el BOE</a>` : ""}</div>`;
  bindClose();
  $("back").onclick = list;
  // Scroll only the sources column (the sticky box on wide screens, the drawer on narrow ones).
  const el = $("ap" + on[0]), body = $("asideBody"), box = body.scrollHeight > body.clientHeight ? body : $("aside");
  if (el) box.scrollTo({ top: el.offsetTop - box.clientHeight / 3, behavior: "smooth" });
}

document.addEventListener("keydown", (e) => { if (e.key === "Escape") $("aside").classList.remove("open"); });
$("form").onsubmit = (e) => { e.preventDefault(); ask(); };
asideHint();

// ------------------------------------------------------------------ privacy note
// Says where the question goes, depending on the model this server uses (from /api/health).
fetch("/api/health").then((r) => r.json()).then((h) => {
  const where = h.llm_provider === "anthropic"
    ? "a la API de Claude (Anthropic)"
    : `al modelo que usa este servicio (${h.llm_model})`;
  $("privacy").textContent = ` Su pregunta se envía ${where} para redactar la respuesta. ` +
    "Esta aplicación no guarda las preguntas; el servidor registra la dirección IP y la hora de cada petición.";
}).catch(() => {});

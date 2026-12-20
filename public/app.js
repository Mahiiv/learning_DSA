const $ = (s) => document.querySelector(s),
  $$ = (s) => [...document.querySelectorAll(s)];
const esc = (s) =>
  String(s)
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;")
    .replaceAll('"', "&quot;");
const read = (k, d) => {
  try {
    return JSON.parse(localStorage.getItem("trace-" + k)) ?? d;
  } catch {
    return d;
  }
};
const save = (k, v) => {
  try {
    localStorage.setItem("trace-" + k, JSON.stringify(v));
  } catch {}
};
const refs = [
  "https://algs4.cs.princeton.edu/home/",
  "https://opendatastructures.org/",
  "https://cp-algorithms.com/",
  "https://www.deeplearningbook.org/",
  "https://www.d2l.ai/",
  "https://arxiv.org/abs/1706.03762",
  "https://arxiv.org/abs/2005.11401",
  "https://arxiv.org/abs/2106.09685",
  "https://huggingface.co/learn/llm-course/chapter1/1",
  "https://developers.google.com/machine-learning/crash-course",
  "https://arxiv.org/abs/2305.18290",
  "https://arxiv.org/abs/2309.15217",
];
const paths = {
  dsa: "M4 5h6v6H4zM15 5h5v6h-5zM4 15h6v5H4zM15 15h5v5h-5z",
  ai: "M10 2Q10 11 1 12Q10 12 10 22Q11 12 20 12Q11 11 10 2ZM19 2v6m-3-3h6",
  practice: "M4 4h16v17H4zM8 9h8M8 14l3 3 5-5",
  dictionary: "M12 6Q7 3 2 5v14Q7 17 12 20Q17 17 22 19V5Q17 3 12 6v14",
  search: "M21 21l-5-5M18 10a8 8 0 1 1-16 0 8 8 0 1 1 16 0",
  moon: "M21 14A10 10 0 0 1 10 3a9.5 9.5 0 1 0 11 11Z",
  sun: "M17 12a5 5 0 1 1-10 0 5 5 0 1 1 10 0M12 1v2m0 18v2M1 12h2m18 0h2M4 4l2 2m12 12 2 2M4 20l2-2M18 6l2-2",
  fold: "M2 7V4h8l3 3h9v13H2ZM2 10h20",
  play: "M6 3v18l14-9Z",
  pause: "M8 5v14m8-14v14",
  replay: "M4 10a9 9 0 1 1 1 7M4 4v6h6",
  right: "M8 5l7 7-7 7",
  left: "M16 5l-7 7 7 7",
  zoom: "M4 10V4h6m4 0h6v6m0 4v6h-6M4 14v6h6",
  copy: "M8 8h12v13H8zM4 16H3V3h12v1",
  code: "M7 6l-6 6 6 6M17 6l6 6-6 6M14 3l-4 18",
};
function icon(name, fill = "none") {
  return `<svg width="19" height="19" aria-hidden="true" viewBox="0 0 24 24" fill="${fill}" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="${paths[name]}"/></svg>`;
}
for (let k of ["dsa", "ai", "practice", "dictionary", "search"])
  $("#" + k).insertAdjacentHTML("afterbegin", icon(k));
const dialog = $("dialog"),
  side = $("aside"),
  main = $("main");
const tracks = { dsa, ai },
  done = read("done", {}),
  historyMap = read("last", { dsa: 0, ai: 0 });
let lang = read("lang", "Java"),
  dark = read("dark", false),
  track,
  index,
  topic,
  pos,
  ex,
  page,
  timer,
  speed = 1,
  wide = false;
const url = (t, i) => "#/" + t + "/" + (i + 1),
  isAI = () => track === "ai",
  all = () => tracks[track],
  current = () => (isAI() ? topic : topic.cases[ex]);
const frame = () => current().frames[pos],
  total = () => (isAI() ? topic.steps.length : current().frames.length);
const source = () =>
  lang === "Python" || isAI() ? current().py : current().code;
const key = () => url(track, index);
const count = (t) => tracks[t].filter((_, i) => done[url(t, i)]).length;
const pad = (n) => String(n).padStart(2, "0");
function theme() {
  document.documentElement.classList.toggle("dark", dark);
  $("#theme").innerHTML = icon(dark ? "sun" : "moon");
}
theme();
$("#theme").onclick = () => {
  dark = !dark;
  save("dark", dark);
  theme();
};
function sidebar() {
  const list = all(),
    groups = [...new Set(list.map((t) => t.group))];
  side.innerHTML = `<div class="between"><b>${isAI() ? "AI" : "DSA"} course</b><small>${list.length} lessons</small><button id="dismiss">Close ×</button></div>
 <div class="groups">${groups.map((g, j) => `<details ${g === topic.group ? "open" : ""}><summary>${icon("fold", color[j % 4])}<span>${pad(j + 1)}. ${esc(g)}</span></summary>${list.map((t, i) => (t.group === g ? `<a class="${i === index ? "selected" : ""}" href="${url(track, i)}"><span>${done[url(track, i)] ? "✓" : "○"}</span>${esc(t.title)}</a>` : "")).join("")}</details>`).join("")}</div>
 <footer><button id="progress" class="between">Progress <progress max="${list.length}" value="${count(track)}"></progress>${count(track)}/${list.length}</button><a href="https://github.com/Mahiiv/learning_DSA" target="_blank" rel="noopener">Mohit Kumar Singh · @Mahiiv ↗</a></footer>`;
  $("#progress").onclick = practice;
  $("#dismiss").onclick = () => side.classList.remove("open");
  const active = $(".selected"),
    sc = $(".groups");
  if (active.offsetTop > sc.clientHeight - 50)
    sc.scrollTop = active.offsetTop - sc.clientHeight / 2;
}
$("#menu").onclick = () => {
  side.classList.toggle("open");
  if (side.classList.contains("open"))
    $(".selected").scrollIntoView({ block: "nearest" });
};
function init() {
  stop();
  const [, t, n] = location.hash.split("/");
  track = t === "ai" ? "ai" : "dsa";
  index = Number.isInteger(+n) && +n > 0 && +n <= all().length ? +n - 1 : 0;
  topic = all()[index];
  ex = pos = page = 0;
  wide = false;
  historyMap[track] = index;
  save("last", historyMap);
  for (let name of ["dsa", "ai"]) {
    $("#" + name).href = url(name, historyMap[name]);
    $("#" + name).classList.toggle("active", name === track);
  }
  document.title = topic.title + " · Tracebook";
  sidebar();
  main.innerHTML = `<article>
 <div class="crumb">${track.toUpperCase()} <span>/</span> ${esc(topic.group)} <span>/</span> Lesson ${index + 1} of ${all().length}</div>
 <h1>${esc(topic.title)}</h1>
 <div class="board"><div class="between toolbar"><div id="samples"></div><button aria-label="Expand visual" id="expand">${icon("zoom")}</button></div>
 <div id="picture"></div>
 <div class="message" aria-live="polite"></div>
 <div class="player"><button id="restart" aria-label="Replay">${icon("replay")}</button><button id="prev" aria-label="Previous frame">${icon("left")}</button><button id="play" aria-label="Play"></button><button id="next" aria-label="Next frame">${icon("right")}</button><input id="scrub" aria-label="Animation position" type="range" min="0"><small id="position"></small><button id="speed">${speed}×</button></div>
 </div>
 <div class="route"><div class="between"><b>In this lesson</b><small>Choose a section</small></div><div class="road">${["Concept", "Walkthrough", "Reasoning", "Pitfalls", "Recall"].map((s, j) => `<button data-page="${j}"><strong>${j + 1}</strong>${s}</button>`).join("")}</div></div>
 </article>
 <div class="rail"><section id="guide"></section>
 <section class="codebox"><div class="between"><b>${icon("code")} ${isAI() ? "Sketch" : "Code"}</b>${isAI() ? "<small>Python-style</small>" : '<div class="switch"><button data-lang="Java">Java</button><button data-lang="Python">Python</button></div>'}<button id="full" aria-label="Open full program">${icon("zoom")}</button></div>
 <div class="source"></div><div class="between codebottom"><button id="copy">${icon("copy")} Copy</button>${isAI() ? "" : '<button id="explain">Trace lines</button>'}<button id="see">Full ${isAI() ? "sketch" : "program"} ↗</button></div></section></div>`;
  $("#samples").innerHTML = isAI()
    ? "Worked example"
    : topic.cases
        .map(
          (c, j) =>
            `<button data-ex="${j}">${topic.kind === "growth" ? "n = " + c.input : "Case " + (j + 1)}</button>`,
        )
        .join("");
  $("#prev").onclick = () => move(-1);
  $("#next").onclick = () => move(1);
  $("#scrub").oninput = (e) => {
    stop();
    pos = +e.target.value;
    draw();
  };
  $("#speed").onclick = () => {
    speed = speed === 1 ? 2 : speed === 2 ? 0.5 : 1;
    $("#speed").textContent = speed + "×";
    if (timer) play();
  };
  $("#play").onclick = () => (timer ? stop() : play());
  $("#restart").onclick = () => {
    pos = 0;
    play();
  };
  $("#expand").onclick = () => {
    wide = !wide;
    $(".board").classList.toggle("wide", wide);
    $("#expand").ariaLabel = wide ? "Close expanded visual" : "Expand visual";
  };
  if ($("#explain")) $("#explain").onclick = explainProgram;
  $("#full").onclick = $("#see").onclick = showCode;
  $("#copy").onclick = copy;
  $$(".road button").forEach(
    (b) =>
      (b.onclick = () => {
        page = +b.dataset.page;
        guide();
        focusGuide();
      }),
  );
  $$("[data-ex]").forEach(
    (b) =>
      (b.onclick = () => {
        stop();
        ex = +b.dataset.ex;
        pos = 0;
        draw();
        guide();
      }),
  );
  guide();
  draw();
  window.scrollTo(0, 0);
}
function focusGuide() {
  if (innerWidth <= 850) $("#guide").scrollIntoView({ block: "start" });
}
function stop() {
  clearInterval(timer);
  timer = null;
  if ($("#play")) {
    $("#play").innerHTML = icon("play", "currentColor");
    $("#play").ariaLabel = "Play";
  }
}
function move(d) {
  stop();
  pos = Math.min(total() - 1, Math.max(0, pos + d));
  draw();
}
function play() {
  stop();
  if (pos >= total() - 1) pos = 0;
  timer = setInterval(
    () => {
      pos++;
      if (pos >= total() - 1) stop();
      draw();
    },
    (isAI() ? 5400 : 1350) / speed,
  );
  draw();
}
function messageForFrame() {
  const msg = frame()[3];
  return lang === "Python"
    ? msg.replace(/\b(true|false)\b/g, (x) => x[0].toUpperCase() + x.slice(1))
    : msg;
}
function draw() {
  $("#picture").innerHTML = diagram();
  $(".message").innerHTML = isAI()
    ? `<b>${esc(topic.steps[pos][0])}</b> · ${esc(topic.steps[pos][1])}`
    : esc(
        topic.kind === "growth" && !pos
          ? `Compare the work for ${current().input} items. Press play to count each pair.`
          : messageForFrame(),
      );
  $("#position").textContent = pos + 1 + "/" + total();
  $("#scrub").max = total() - 1;
  $("#scrub").value = pos;
  $("#play").innerHTML = icon(
    timer ? "pause" : "play",
    timer ? "none" : "currentColor",
  );
  $("#play").ariaLabel = timer ? "Pause" : "Play";
  $("#prev").disabled = pos === 0;
  $("#next").disabled = pos === total() - 1;
  $$("[data-ex]").forEach((b, j) => b.classList.toggle("on", j === ex));
  renderCode();
  if (page === 1) guide();
}
function markup() {
  const highlight = isAI() ? -1 : frame()[lang === "Java" ? 0 : 4];
  return source()
    .split("\n")
    .map(
      (s, k) =>
        `<div class="line ${highlight === k ? "lit" : ""}"><i>${k + 1}</i>${esc(s).replace(/\b(int|long|for|public|class|boolean|char|def|while|return|void|new|if|else|import|static|from|in|break|continue|true|false|True|False|None)\b/g, "<b>$1</b>")}</div>`,
    )
    .join("");
}
function renderCode() {
  $$("[data-lang]").forEach((b) =>
    b.classList.toggle("on", b.dataset.lang === lang),
  );
  $$(".source").forEach((div) => {
    div.innerHTML = markup();
    let line = div.querySelector(".lit");
    if (line) div.scrollTop = line.offsetTop - div.clientHeight / 2;
  });
}
function showCode() {
  show(
    `<h2>${esc(topic.title)}</h2><div class="between"><span>${isAI() ? "Illustrative Python-style sketch" : "Complete program"}</span>${isAI() ? "" : '<div class="switch"><button data-lang="Java">Java</button><button data-lang="Python">Python</button></div>'}<button id="clip">Copy</button></div><div class="source"></div><p id="runner"></p>`,
  );
  renderCode();
  runner();
  $("#clip").onclick = copy;
}
function runner() {
  if (!$("#runner")) return;
  $("#runner").textContent = isAI()
    ? "This sketch shows the idea. Some functions and inputs are placeholders."
    : (lang === "Java"
        ? "Save as Main.java and run java Main.java with JDK 21."
        : "Save as main.py and run python main.py with Python 3.") +
      " Expected output → " +
      current().frames.at(-1)[3].slice(9);
}
async function copy(e) {
  let b = e.currentTarget;
  try {
    await navigator.clipboard.writeText(source());
  } catch {
    let field = document.createElement("textarea");
    field.value = source();
    b.parentNode.append(field);
    field.select();
    if (!document.execCommand("copy")) {
      b.textContent = "Select text below";
      return;
    }
    field.remove();
  }
  b.textContent = "Copied ✓";
  setTimeout(() => (b.textContent = "Copy"), 1600);
}
function guide() {
  const t = topic,
    parts = [
      "The idea",
      "Step by step",
      "Why it works",
      "Watch out",
      "Explain it",
    ],
    last = index === all().length - 1;
  const other = isAI()
    ? t.steps
        .map(
          ([a, b], j) =>
            `<button class="jump ${pos === j ? "on" : ""}" data-jump="${j}">${j + 1}. ${esc(a)}</button>`,
        )
        .join("")
    : `<div class="hint">Input · ${esc(current().input)}</div>`;
  const body = [
    `<p>${esc(t.how)}</p><h3>Where you’ll use it</h3><p>${esc(t.use)}</p>`,
    `${other}<h3>Frame ${pos + 1} of ${total()}</h3><p>${esc(isAI() ? t.steps[pos][1] : messageForFrame())}</p><div class="between"><button data-move="-1" ${!pos ? "disabled" : ""}>← Back</button><button data-move="1" ${pos === total() - 1 ? "disabled" : ""}>Step →</button></div>`,
    `<p>${esc(t.proof)}</p>${t.cost ? `<h3>Time & memory</h3><p>${esc(t.cost)}</p>` : ""}<a class="ref" href="${refs[isAI() ? (index === 25 ? 10 : index === 24 ? 7 : index === 32 ? 11 : t.src) : 2]}" target="_blank" rel="noopener">Further reading ↗</a>`,
    `<p>${esc(t.trap)}</p><h3>Try it yourself</h3><p>${esc(t.task)}</p>`,
    `<p><b>${esc(t.q)}</b></p>${(index % 3 === 1 ? [1, 0] : [0, 1]).map((k) => `<button class="answer" data-ok="${1 - k}">${esc(k ? t.wrong : t.answer)}</button>`).join("")}<div id="feedback" role="status"></div><button class="answer" id="drill">${isAI() ? "Rebuild the example" : "Predict the output"} ↗</button><button id="speak">Practise explaining aloud ↗</button>`,
  ];
  $("#guide").innerHTML =
    `<div class="between"><small>SECTION ${page + 1} / 5</small><span class="tag">${["Learn", "Trace", "Understand", "Apply", "Review"][page]}</span></div><h2>${parts[page]}</h2>${body[page]}<div class="nav"><button id="backpage" ${page === 0 ? "disabled" : ""}>${icon("left")}Back</button><button id="forward">${page < 4 ? parts[page + 1] : last ? "Review course" : "Next lesson"} ${icon("right")}</button></div>`;
  $$(".road button").forEach((b, j) => b.classList.toggle("here", j === page));
  $("#backpage").onclick = () => {
    page--;
    guide();
    focusGuide();
  };
  $("#forward").onclick = () => {
    stop();
    if (page === 4) {
      if (last) practice();
      else location.hash = url(track, index + 1);
      return;
    }
    page++;
    guide();
    if (page === 1) {
      draw();
      $(".board").scrollIntoView({ block: "nearest" });
    } else focusGuide();
  };
  if ($("#speak")) {
    $("#speak").onclick = speak;
    $("#drill").onclick = drill;
  }
}
function speak() {
  show(
    `<h2>${esc(topic.title)}</h2><p>Give a 60-second explanation in your own words. What problem does this solve? Walk through one example and name a limitation.</p><blockquote>${esc(topic.task)}</blockquote><textarea placeholder="Optional notes, saved on this device" aria-label="Speaking notes"></textarea><details><summary>Compare with key points</summary><p>${esc(topic.how)}</p><p>${esc(topic.proof)}</p><p>${esc(topic.trap)}</p></details>`,
  );
  let n = $("textarea");
  n.value = read(key(), "");
  n.oninput = () => save(key(), n.value);
}
function show(html) {
  stop();
  $("#modal").innerHTML = html;
  dialog.showModal();
  dialog.scrollTop = 0;
}
$(".x").onclick = () => dialog.close();
dialog.onclose = () => {
  if (!dialog.open) $("#modal").replaceChildren();
};
function practice() {
  const pending = all()
    .map((t, i) => i)
    .filter((i) => !done[url(track, i)]);
  show(
    `<h2>${track.toUpperCase()} practice</h2><p>${count(track)} of ${all().length} quick checks passed. Saved on this device.</p><button id="random">Random recall ↗</button><button class="answer" id="currentDrill">${isAI() ? "Rebuild" : "Predict"} · ${esc(topic.title)}</button><h3>Up next</h3>${pending.map((i) => `<a href="${url(track, i)}">${pad(i + 1)} · ${esc(all()[i].title)}</a>`).join("") || "<p>All checks passed. Try speaking through a random topic.</p>"}`,
  );
  $("#currentDrill").onclick = drill;
  $("#random").onclick = () => {
    dialog.close();
    history.replaceState(
      null,
      "",
      url(track, Math.floor(Math.random() * all().length)),
    );
    init();
    page = 4;
    guide();
    focusGuide();
  };
}
$("#practice").onclick = practice;
function lookup(glossary = false) {
  show(
    `<h2>${glossary ? "Glossary" : "Find a topic"}</h2><input type="search" placeholder="Try a term like heap, RAG or gradient" autofocus><div id="hits"></div>`,
  );
  const input = $("dialog input");
  input.oninput = () => {
    const term = input.value.trim().toLowerCase();
    const list = glossary
      ? Object.entries(words)
          .sort()
          .map(([a, b]) => [a + " " + b, `<p><b>${a}</b> · ${b}</p>`])
      : ["dsa", "ai"].flatMap((t) =>
          tracks[t].map((l, j) => [
            l.title + " " + l.group + " " + l.how + " " + l.use,
            `<a href="${url(t, j)}"><small>${t.toUpperCase()}</small> ${esc(l.title)}</a>`,
          ]),
        );
    $("#hits").innerHTML =
      list
        .filter(([s]) => s.toLowerCase().includes(term))
        .sort(
          (a, b) =>
            +b[0].toLowerCase().startsWith(term) -
            +a[0].toLowerCase().startsWith(term),
        )
        .map((r) => r[1])
        .join("") || "<p>Try another word.</p>";
  };
  input.oninput();
  input.focus();
}
$("#dictionary").onclick = () => lookup(true);
$("#search").onclick = () => lookup();
document.addEventListener("click", (e) => {
  const b = e.target.closest("button,a");
  if (!b) return;
  const d = b.dataset;
  if (b.tagName === "A") {
    dialog.close();
    side.classList.remove("open");
  }
  if (d.lang) {
    stop();
    lang = d.lang;
    save("lang", lang);
    draw();
    runner();
  }
  if (d.move) move(+d.move);
  if (d.jump) move(+d.jump - pos);
  if (d.ok) {
    const pass = d.ok === "1";
    b.classList.add(pass ? "pass" : "fail");
    $("#feedback").textContent = pass
      ? "Correct. " + topic.proof
      : "Try again. " + topic.trap;
    if (pass) {
      done[key()] = true;
      save("done", done);
      sidebar();
    }
  }
});
onkeydown = (e) => {
  if (dialog.open) return;
  if (e.key === "Escape") {
    side.classList.remove("open");
    if (wide) $("#expand").click();
  }
  if ((e.ctrlKey || e.metaKey) && e.key.toLowerCase() === "k") {
    e.preventDefault();
    lookup();
    return;
  }
  if (e.altKey || e.ctrlKey || e.metaKey || e.target.closest("input,textarea"))
    return;
  if (e.key === "ArrowRight") move(1);
  if (e.key === "ArrowLeft") move(-1);
  if (e.key === " " && !e.target.closest("a,button,summary")) {
    e.preventDefault();
    $("#play").click();
  }
};
onhashchange = init;
init();

function explainProgram() {
  let stepMap = new Map();
  current().frames.forEach((f, j) => {
    let line = f[lang === "Java" ? 0 : 4];
    if (!stepMap.has(line)) stepMap.set(line, []);
    stepMap.get(line).push(j);
  });
  let pieces = [...stepMap.entries()].map(([k, steps]) => {
    const f = steps[0];
    return `<section class="snippet"><b>Line ${k + 1} · ${steps.length} checkpoint${steps.length === 1 ? "" : "s"}</b><pre>${esc(source().split("\n")[k].trim())}</pre><p>${esc(current().frames[f][3])}</p><div class="between"><button data-frame="${f}">Show first visit</button>${steps.length > 1 ? `<button data-frame="${steps.at(-1)}">Show last visit</button>` : ""}</div></section>`;
  });
  show(
    `<h2>Reading the ${lang} program</h2><p>Follow these checkpoints in the order the program first reaches them. A loop can bring you back to the same line with new values. Choose a visit to see the full state.</p>${pieces.join("")}`,
  );
  $$("[data-frame]").forEach(
    (b) =>
      (b.onclick = () => {
        dialog.close();
        pos = +b.dataset.frame;
        page = 1;
        draw();
        $(".board").scrollIntoView({ block: "center" });
      }),
  );
}

function drill() {
  const aiMode = isAI();
  const t = topic;
  const expected = aiMode ? "" : current().frames.at(-1)[3].slice(9);
  const question = aiMode
    ? "Put the four stages in order. Tap each stage as you would explain it."
    : "Read this program without running it. Predict exactly what it prints. Spaces and capitalization are ignored.";
  show(
    `<h2>${aiMode ? "Rebuild the example" : "Predict the output"}</h2><h3>${esc(t.title)}</h3><p>${question}</p>${aiMode ? '<div id="sorter"></div><ol id="order"></ol><button id="clear">Try again</button>' : `<div class="source">${markup().replaceAll("line lit", "line")}</div><textarea id="guess" aria-label="Your prediction" placeholder="Enter your prediction"></textarea><div class="between"><button id="check">Check answer</button><button id="reveal">Show answer</button></div>`}<p id="result" role="status"></p><button id="goTrace">Walk through the answer ↗</button>`,
  );
  const result = $("#result");
  if (aiMode) {
    const selected = [];
    const order = [2, 0, 3, 1].map((i) => (i + index) % 4);
    function reset() {
      selected.length = 0;
      result.textContent = "";
      $("#order").innerHTML = "";
      $("#sorter").innerHTML = order
        .map(
          (j) =>
            `<button class="answer" data-index="${j}">${esc(t.steps[j][0])}</button>`,
        )
        .join("");
      $$("#sorter button").forEach(
        (b) =>
          (b.onclick = () => {
            let k = +b.dataset.index;
            selected.push(k);
            b.disabled = true;
            $("#order").insertAdjacentHTML(
              "beforeend",
              `<li>${esc(t.steps[k][0])}</li>`,
            );
            if (selected.length === 4) {
              const first = selected.findIndex((x, j) => x !== j);
              result.textContent =
                first < 0
                  ? "Correct. Now explain each stage without looking."
                  : `Check step ${first + 1}. Hint → ${t.steps[first][1]}`;
            }
          }),
      );
    }
    reset();
    $("#clear").onclick = reset;
  } else {
    const norm = (x) => x.toLowerCase().replace(/\s+/g, "");
    $("#check").onclick = () => {
      result.textContent =
        norm($("#guess").value) === norm(expected)
          ? "Correct. Explain which line decides the result."
          : "Try again. Track the changing variables and check the print statements.";
    };
    $("#reveal").onclick = () => (result.textContent = "Output → " + expected);
  }
  $("#goTrace").onclick = () => {
    dialog.close();
    pos = 0;
    page = 1;
    draw();
    $(".board").scrollIntoView({ block: "center" });
  };
}

const ink = "#233433",
  color = ["#8bdfc6", "#c0b4fa", "#ffce72", "#ff9272"],
  shade = ["#399c85", "#8574cc", "#cf9034", "#d46043"];
const svg = (body, w = 660, h = 370) =>
  `<svg viewBox="0 0 ${w} ${h}" class="figure" role="img" aria-label="${esc(topic.title)} illustration">${body}</svg>`;
const label = (x, y, str, size = 17, fill = "var(--ink)", weight = 650) =>
  `<text x="${x}" y="${y}" fill="${fill}" text-anchor="middle" font-weight="${weight}" font-size="${size}">${esc(str)}</text>`;
const path = (d, fill = "none", stroke = ink, width = 2) =>
  `<path d="${d}" fill="${fill}" stroke="${stroke}" stroke-width="${width}" stroke-linejoin="round"/>`;
function box(x, y, w, h, c, depth = 9) {
  return `<g transform="translate(${x} ${y})">${path(`M0 0l${depth} -${depth}h${w}l-${depth} ${depth}Z`, color[c])}${path(`M${w} 0l${depth} -${depth}v${h}l-${depth} ${depth}Z`, shade[c])}${path(`M0 0h${w}v${h}H0Z`, color[c])}</g>`;
}
function growth(n, visits) {
  const vals = [1, Math.log2(n), n, n * n],
    names = ["O(1)", "O(log n)", "O(n)", "O(n²)"];
  let body = "";
  vals.forEach((v, j) => {
    const x = 28 + j * 155,
      h = 38 + Math.sqrt(v) * 21,
      y = 290 - h;
    body += `<g>${path(`M${x - 9} 296h132l31-23H${x + 22}Z`, "var(--line)", "none")}
 ${box(x, y, 110, h, j, 22)}
 ${label(x + 55, y + h - 18, names[j], 19, ink)}
 ${label(x + 56, 322, v + (v === 1 ? " step" : " steps"), 17)}
 </g>`;
    // Each stack carries a row or square of unit tiles.
    let cols = j === 3 ? n : Math.min(4, v),
      rows = Math.ceil(v / cols),
      d = 84 / cols,
      b = 17 / rows;
    for (let r = rows - 1; r >= 0; r--)
      for (let p = 0; p < cols && r * cols + p < v; p++) {
        let a = x + 12 + p * d + r * b,
          q = y - r * b - 3;
        let fill = j === 3 && r * cols + p < visits ? "#293e38" : "#fffbec";
        body += `<g transform="translate(${a} ${q})">${path(`M0 0v-10l${b * 0.8} -${b * 0.8}h${d - 2}v10L${d - 2} 0Z`, fill, ink, 1.3)}${path(`M0 -10h${d - 2}V0M${d - 2} -10l${b * 0.8} -${b * 0.8}`, "none", ink, 1.1)}</g>`;
      }
    body += label(
      x + 65,
      y - 53,
      ["Constant", "Logarithmic", "Linear", "Quadratic"][j],
      16,
    );
  });
  return svg(body, 660, 350);
}
function nodes(values, k, kind) {
  const tree = kind === "tree";
  const coords = tree
    ? [
        [330, 55],
        [175, 165],
        [485, 165],
        [95, 282],
        [253, 282],
        [408, 282],
        [562, 282],
      ]
    : [
        [78, 180],
        [287, 70],
        [287, 284],
        [502, 70],
        [560, 264],
      ];
  const edges = tree
    ? values.slice(1).map((_, i) => [Math.floor(i / 2), i + 1])
    : [
        [0, 1, 4],
        [0, 2, 1],
        [1, 3, 2],
        [2, 3, 1],
        [2, 4, 7],
        [3, 4, 2],
      ];
  let body = "";
  for (let [u, v, w] of edges) {
    let [x, y] = coords[u],
      [X, Y] = coords[v],
      a = Math.atan2(Y - y, X - x),
      c = Math.cos(a),
      s = Math.sin(a),
      xx = X - c * 38,
      yy = Y - s * 38;
    let line = v === k ? "var(--main)" : "var(--sub)";
    body += path(`M${x} ${y} L${xx} ${yy}`, "none", line, 3);
    if (!tree && kind !== "mst")
      body += path(
        `M${xx} ${yy}l${-13 * c + 6 * s} ${-13 * s - 6 * c}l${-12 * s} ${12 * c}Z`,
        line,
        line,
      );
    if (kind === "weighted" || kind === "mst")
      body +=
        `<circle cx="${(x + X) / 2}" cy="${(y + Y) / 2}" r="16" fill="var(--paper)"/>` +
        label((x + X) / 2, (y + Y) / 2 + 6, w, 19);
  }
  if (kind === "cycle")
    body += path(
      "M555 230 Q510 44 324 65 M337 54L324 65 339 72",
      "none",
      "var(--main)",
      3,
    );
  values.forEach((v, j) => {
    let [x, y] = coords[j],
      hot = k === j;
    const seen = current()
      .frames.slice(0, pos)
      .some((f) => f[2] === j);
    body += `<circle cx="${x}" cy="${y + 5}" r="33" fill="${ink}"/><circle cx="${x}" cy="${y}" r="33" stroke="${ink}" stroke-width="2.6" fill="${hot ? color[2] : seen && !tree ? color[0] : "#fffbed"}"/>${label(x, y + 8, v, 25, ink)}`;
    if (hot)
      body += `<circle class="halo" cx="${x}" cy="${y}" r="41" fill="none" stroke="var(--main)" stroke-dasharray="5 5" stroke-width="2"/>`;
  });
  return svg(body);
}
function blocks(a, k, kind) {
  if (a.length === 0) return svg(label(330, 180, "Empty · no items left", 23));
  let body = "",
    bars = kind === "bars",
    linked = kind === "list",
    cols = Math.min(a.length, 8),
    w = Math.min(linked ? 117 : 90, 610 / cols),
    max = Math.max(1, ...a.map(Math.abs));
  if (kind === "stack" && pos > 0) {
    a.forEach((v, j) => {
      let y = 180 + (j - a.length / 2) * 55;
      body +=
        box(251, y, 150, 41, j === 0 ? 2 : 0) + label(326, y + 27, v, 22, ink);
      if (!j) body += label(199, y + 26, "Top →", 19);
    });
    return svg(body);
  }
  a.forEach((v, j) => {
    let row = Math.floor(j / cols),
      count = Math.min(cols, a.length - cols * row),
      x = 330 - (w * count) / 2 + (j % cols) * w + 3,
      bw = w - (linked ? 40 : 15),
      h = bars ? 38 + (Math.abs(v) / max) * 134 : 57,
      y =
        (bars ? 266 : 202 + row * 118 - (Math.ceil(a.length / cols) - 1) * 58) -
        h;
    let c = j === k ? 2 : bars && v < 0 ? 3 : 0;
    body +=
      box(x, y, bw, h, c, 8) +
      label(
        x + bw / 2,
        y + (bars ? 27 : 36),
        kind === "word" ? String.fromCharCode(v) : v,
        21,
        ink,
      );
    body += label(x + bw / 2, y + h + 34, j, 16, "var(--sub)");
    if (j === k) body += label(x + bw / 2, y - 25, "↓", 28, "var(--main)");
    if (linked && j < a.length - 1) body += label(x + bw + 23, y + 36, "→", 25);
  });
  if (!bars && a.length <= 8)
    body += label(
      330,
      303,
      kind === "queue" && pos
        ? "Front on the left · back on the right"
        : linked
          ? "Follow the links"
          : "Index starts at 0",
      17,
      "var(--sub)",
    );
  return svg(body);
}
function diagram() {
  const t = topic;
  if (isAI()) {
    if (special[index]) return special[index]();
    let body = "",
      four = [
        ["#c6efdf", "#469e82"],
        ["#d9cffb", "#8569c8"],
        ["#ffe1a2", "#bb8722"],
        ["#ffbca6", "#ce7355"],
      ];
    t.steps.forEach(([head], j) => {
      let x = 85 + j * 162,
        hi = j === pos;
      if (j < 3) body += label(x + 81, 180, "→", 28);
      body +=
        box(x - 50, 121, 94, 93, j, 9) +
        label(
          x - 2,
          176,
          concepts[index][j],
          concepts[index][j].length > 4 ? 17 : 24,
          ink,
        );
      if (hi)
        body += `<rect x="${x - 62}" y="100" rx="14" width="127" height="127" stroke="var(--main)" stroke-width="3" stroke-dasharray="6 4" fill="none"/>`;
      body += label(
        x,
        264,
        head,
        head.length > 10 ? 15 : 18,
        hi ? "var(--main)" : "var(--ink)",
      );
    });
    return svg(body, 660, 330);
  }
  let [, a, k] = frame();
  if (t.kind === "growth") return growth(...a);
  if (["graph", "tree", "weighted", "mst", "cycle"].includes(t.kind))
    return nodes(a, k, t.kind);
  return blocks(a, k, t.kind);
}
const concepts = [
  ["Mail", "Fit", "Test", "Audit"],
  ["4 km", "4,1", "25 min", "3,1"],
  ["₹", "A/B", "?", "Word"],
  ["4 km", "₹32", "₹52", "−₹4"],
  ["1.1", "0.75", "Flag", "Keep"],
  ["Jan", "Sep", "Lock", "Oct"],
  ["8 TP", "80%", "80%", "90%"],
  ["2,1", "6", "4", "A"],
  ["2,3", "−2", "−1", "0"],
  ["8×4", "8×6", "8×6", "8×3"],
  ["ln 2", "1,1,2", "50%", "0.693"],
  [],
  ["6", "1", "4", "2.6"],
  ["0.8", "0.4", "0.6", "0.4"],
  ["2×2", "Filter", "6", "Next"],
  ["2", "1.6", "1.9", "~0.67"],
  ["Text", "3 pcs", "IDs", "Table"],
  ["1,0", "3,4", "0.6", "1.0"],
  [],
  [],
  ["6×8", "2×4", "6×8", "6×8"],
  ["Text", "+1", "0.924", "Fit"],
  ["3", "0.6", "Top 2", "2/3"],
  ["100", "K,V", "+1", "101"],
  ["10k", "800", "ΔW", "W+Δ"],
  ["A/B", "A>B", "Fit", "Check"],
  ["0.37", "3.7", "4", "0.40"],
  ["Docs", "Hits", "Facts", "Cite"],
  ["260", "100", "IDs", "3 pcs"],
  ["Vec", "Graph", "Local", "Top 5"],
  ["BM25", "Vec", "Fuse", "Top 4"],
  ["4000", "1500", "2500", "Cite"],
  ["4", "3/4", "4/5", "Audit"],
  ["Goal", "Read", "Ask", "Write"],
];
function dot(x, y, r, fill) {
  return `<circle cx="${x}" cy="${y}" r="${r}" fill="${fill}" stroke="${ink}" stroke-width="2"/>`;
}
const special = {
  0: () =>
    svg(
      [
        ["AI", 0, 260, 140],
        ["Machine learning", 1, 207, 104],
        ["Deep learning", 2, 148, 67],
      ]
        .map(
          ([name, c, w, h]) =>
            `<ellipse cx="330" cy="${165 + c * 36}" rx="${w}" ry="${h}" fill="${color[c]}" stroke="${ink}" stroke-width="2"/>` +
            label(330, 60 + c * 69, name, 20, ink),
        )
        .join("") + label(330, 253, topic.steps[pos][0], 17, ink),
      660,
      330,
    ),
  11: () => {
    let d = "M",
      b = path("M74 28V286H600", "none", "var(--sub)");
    for (let x = 0; x <= 100; x++)
      d += (x ? "L" : "") + (90 + x * 4.8) + " " + (281 - 0.09 * (x - 50) ** 2);
    b +=
      path(d, "none", "var(--main)", 4) +
      label(330, 317, "weight w", 17) +
      label(105, 30, "loss", 17);
    let w = pos > 1 ? 1.4 : 1,
      x = 90 + 80 * w,
      y = 281 - 25 * (w - 3) ** 2;
    b +=
      dot(170, 181, 7, color[1]) +
      dot(x, y, 11, color[2]) +
      label(290, 96, "w = " + w + "   loss = " + (w === 1 ? "4" : "2.56"), 19);
    if (pos > 0)
      b += path(
        "M170 181L202 217M199 202L202 217L188 214",
        "none",
        shade[3],
        4,
      );
    return svg(b + label(330, 265, "Minimum", 16), 660, 340);
  },
  18: () => {
    let b = path(
      "M110 157L284 80M110 157L284 241M310 80L531 157M310 241L531 157",
      "none",
      "var(--sub)",
      3,
    );
    b += dot(99, 157, 46, color[0]) + label(99, 164, "Query", 20, ink);
    for (let j = 0; j < 2; j++) {
      let y = j ? 241 : 80;
      b +=
        dot(289, y, 46, color[1]) +
        label(
          289,
          y + 7,
          pos === 0
            ? "K" + (j + 1)
            : pos === 1
              ? ["ln 3", "0"][j]
              : ["75%", "25%"][j],
          23,
          ink,
        );
      if (pos >= 2)
        b += label(407, j ? 260 : 77, ["× 8 = 6", "× 4 = 1"][j], 18);
    }
    return svg(
      b +
        dot(549, 157, 46, color[2]) +
        label(549, 166, pos === 3 ? "7" : "?", 27, ink) +
        label(549, 232, "Output", 17),
      660,
      330,
    );
  },
  19: () => {
    let b = label(330, 35, "Keys visible to each query", 19);
    for (let i = 0; i < 3; i++) {
      b += label(177, 116 + i * 77, "ABC"[i] + " →", 20);
      for (let j = 0; j < 3; j++) {
        let on = j <= i;
        b +=
          box(
            221 + j * 79,
            74 + i * 77,
            65,
            61,
            on ? (pos === 2 && i === 1 ? 2 : 0) : 3,
            5,
          ) + label(254 + j * 79, 112, on ? "ABC"[j] : "×", 24, ink);
      }
    }
    return svg(b + label(537, 190, "× hidden", 16), 660, 330);
  },
  28: () =>
    svg(
      [0, 1, 2]
        .map(
          (i) =>
            box(61 + i * 160, 68 + i * 77, 200, 42, i) +
            label(
              161 + i * 160,
              96,
              1 + 80 * i + " – " + (100 + 80 * i),
              20,
              ink,
            ),
        )
        .join("") + label(330, 305, "Stride 80 · overlap 20 tokens", 18),
      660,
      340,
    ),
  31: () =>
    svg(
      label(330, 76, "4,000 available tokens", 23) +
        [800, 700, 2500]
          .map(
            (v, j) =>
              box([50, 162, 260][j], 140, v * 0.14 - 3, 64, j, 4) +
              label([106, 211, 435][j], 181, v, 22, ink) +
              label(
                [106, 211, 435][j],
                242,
                ["Reply", "History*", "Evidence"][j],
                16,
              ),
          )
          .join("") +
        label(330, 298, "*Includes instructions", 15),
      660,
      330,
    ),
};

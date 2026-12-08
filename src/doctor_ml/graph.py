"""An interactive graph of the knowledge base, in the style of a notes graph (Obsidian).

Owner: Joel (written by the AI tool at Alex's request, 2026-12-02).
Every fact and every rule is a node; a link goes from each fact a rule uses to the rule,
and from the rule to what it concludes. The graph is built only from facts.json and the
rules files, so a new rule appears in it by itself.

The points find their place by themselves (a force layout), and the three pitfall
families gather loosely in three areas; a small legend tells the kinds of point apart.
Small pulses travel along the links from the answers to the diagnoses. Clicking a node opens a card with what it is (for a rule: when it applies,
what it concludes, its certainty and its source).

On the landing page the whole knowledge base is shown. In a report, the facts, rules
and conclusions of the reasoning are highlighted and their links are animated.
The drawing uses D3 (static/js, ISC licence), included in the page so it works offline.
"""

import json
from pathlib import Path

from doctor_ml.words import certainty_in_words, condition_in_words, fact_label

D3 = Path(__file__).parent / "static" / "js" / "d3.v7.9.0.min.js"

# Colours of the team's design system (tokens.json).
COLOURS = {"input": "#8a9a97", "computed": "#8a9a97", "rule": "#122120",
           "intermediate": "#0b6b66", "diagnosis": "#0b6b66"}
LEVEL_COLOURS = {"low": "#2c68ae", "medium": "#965a06", "high": "#b23a0e"}
SIZES = {"input": 5.5, "computed": 5, "rule": 4, "intermediate": 7, "diagnosis": 9.5}
FAMILIES = ["overfitting", "misleading_metrics", "data_leakage"]
FAMILY_NAMES = {"overfitting": "Overfitting", "misleading_metrics": "Misleading metrics",
                "data_leakage": "Data leakage"}
KIND_NAMES = {"input": "Question", "computed": "Computed from your answers",
              "intermediate": "Finding", "diagnosis": "Diagnosis", "rule": "Rule"}


def fact_info(fact: dict, rules: list[dict]) -> dict:
    """The card shown when a fact is clicked."""
    rows = []
    if fact["kind"] == "input":
        rows.append(["Asks", fact["question"]])
    elif fact["kind"] == "computed":
        rows.append(["Formula", fact["formula"]])
    else:
        rows.append(["Means", fact["description"]])
    if fact["kind"] == "diagnosis":
        rows.append(["How to fix it", fact["fix"]])
    concluded_by = [rule["id"] for rule in rules if rule["then"] == fact["name"]]
    used_by = [rule["id"] for rule in rules
               if any(condition["fact"] == fact["name"] for condition in rule["if"])]
    if concluded_by:
        rows.append(["Concluded by", ", ".join(concluded_by)])
    if used_by:
        rows.append(["Used by", ", ".join(used_by)])
    return {"kind": KIND_NAMES[fact["kind"]], "title": fact_label(fact), "rows": rows}


def rule_info(rule: dict, facts_by_name: dict) -> dict:
    """The card shown when a rule is clicked."""
    source = rule["source"]
    return {"kind": f"Rule, {FAMILY_NAMES[rule['family']].lower()}",
            "title": rule["id"],
            "rows": [["Says", rule["description"]],
                     ["When", "; ".join(condition_in_words(c, facts_by_name)
                                        for c in rule["if"])],
                     ["Concludes", fact_label(facts_by_name[rule["then"]])],
                     ["Certainty", certainty_in_words(rule)],
                     ["Source", f"{source['citation']}, {source['location']}."],
                     ["Quote", f"“{source['quote']}”"]],
            "link": source["link"]}


def build_graph(facts: list[dict], rules: list[dict]) -> dict:
    """Nodes and links of the whole knowledge base, with the card of every node."""
    facts_by_name = {fact["name"]: fact for fact in facts}
    family_of = {}  # a conclusion belongs to the family of the rules that conclude it
    for rule in rules:
        family_of.setdefault(rule["then"], rule["family"])
    nodes = [{"id": fact["name"], "label": fact_label(fact), "group": fact["kind"],
              "family": family_of.get(fact["name"]), "info": fact_info(fact, rules)}
             for fact in facts]
    nodes += [{"id": rule["id"], "label": rule["id"], "group": "rule",
               "family": rule["family"], "info": rule_info(rule, facts_by_name)}
              for rule in rules]
    links = []
    for fact in facts:  # a computed fact is made from the inputs named in its formula
        if fact["kind"] == "computed":
            links += [{"source": other["name"], "target": fact["name"]}
                      for other in facts
                      if other["kind"] == "input" and other["name"] in fact["formula"]]
    for rule in rules:
        links += [{"source": condition["fact"], "target": rule["id"]}
                  for condition in rule["if"]]
        links.append({"source": rule["id"], "target": rule["then"]})
    return {"nodes": nodes, "links": links}


def active_parts(result: dict, facts: list[dict], levels: dict) -> dict:
    """The nodes and links used by the reasoning of one consultation.

    levels: diagnosis name -> "low", "medium" or "high", to colour the diagnoses.
    """
    computed = {fact["name"]: fact for fact in facts if fact["kind"] == "computed"}
    inputs = [fact["name"] for fact in facts if fact["kind"] == "input"]
    nodes, links = set(), set()
    for step in result["trace"]:
        nodes.add(step["rule"])
        for matched in step["matched"]:
            nodes.add(matched["fact"])
            links.add((matched["fact"], step["rule"]))
            if matched["fact"] in computed:  # also the inputs it was computed from
                for name in inputs:
                    if name in computed[matched["fact"]]["formula"]:
                        nodes.add(name)
                        links.add((name, matched["fact"]))
    for name, conclusion in result["conclusions"].items():
        nodes.add(name)
        for rule_id in conclusion["rules"]:
            links.add((rule_id, name))
    return {"nodes": sorted(nodes), "links": [list(link) for link in sorted(links)],
            "levels": levels}


def legend_html(active: dict | None) -> str:
    """A small key: what each kind of point is, and (in a report) the confidence colours."""
    def dot(size, fill, border=None):
        """One coloured point of the legend."""
        style = f"width:{size}px;height:{size}px;background:{fill}"
        if border:
            style += f";border:2px solid {border};box-sizing:border-box"
        return f'<i style="{style}"></i>'
    items = [(dot(9, COLOURS["input"]), "Your answers"),
             (dot(7, COLOURS["rule"]), "Rules"),
             (dot(14, COLOURS["diagnosis"]), "Diagnoses")]
    if active:
        items += [(dot(11, LEVEL_COLOURS[level]), f"{word} confidence")
                  for level, word in (("low", "Low"), ("medium", "Moderate"),
                                      ("high", "High"))]
    items.append(("", "Click a point to learn more"))
    return "".join(f"<span>{marker}{text}</span>" for marker, text in items)


def graph_html(graph: dict, active: dict | None = None, height: int = 420) -> str:
    """A self-contained HTML page that draws the graph with D3 (no internet needed)."""
    data = json.dumps({"graph": graph, "active": active, "colours": COLOURS,
                       "levels": LEVEL_COLOURS, "sizes": SIZES, "families": FAMILIES,
                       "familyNames": FAMILY_NAMES})
    return f"""<!doctype html><html><head><meta charset="utf-8"><style>
html, body {{ margin: 0; background: transparent; overflow: hidden;
  font-family: "IBM Plex Sans", system-ui, sans-serif; }}
svg {{ width: 100%; height: {height}px; cursor: grab; display: block; }}
.label {{ font-size: 12.5px; fill: #4d5f5c; pointer-events: none; paint-order: stroke;
  stroke: #f6f8f7; stroke-width: 3px; stroke-linejoin: round; transition: opacity .25s; }}
.label.big {{ font-size: 14px; fill: #122120; font-weight: 600; }}
.node {{ transition: opacity .25s; cursor: pointer; }}
.node:hover {{ stroke: #0b6b66; stroke-width: 2.5; }}
.link {{ fill: none; stroke: #b9c7c3; stroke-width: .8; transition: opacity .25s; }}
.link.on {{ stroke: #0b6b66; stroke-width: 2; stroke-dasharray: 5 4;
  animation: flow 1.2s linear infinite; }}
.pulse {{ fill: #0b6b66; pointer-events: none; }}
@keyframes flow {{ to {{ stroke-dashoffset: -18; }} }}
#card {{ position: absolute; top: 12px; right: 12px; width: 300px; max-height: {height - 40}px;
  overflow: auto; background: #fff; border: 1px solid #d5dedb; border-radius: 6px;
  padding: 14px 16px; font-size: 12.5px; line-height: 1.45; color: #122120;
  opacity: 0; transform: translateY(6px); pointer-events: none;
  transition: opacity .2s, transform .2s; }}
#card.open {{ opacity: 1; transform: none; pointer-events: auto; }}
#card .kind {{ color: #4d5f5c; font-size: 11.5px; }}
#card .title {{ font-size: 16px; font-weight: 600; color: #0b6b66; margin: 2px 0 8px; }}
#card .row {{ margin: 6px 0; }}
#card .row b {{ display: block; font-weight: 500; color: #4d5f5c; font-size: 11.5px; }}
#card a {{ color: #0b6b66; }}
#card .close {{ position: absolute; top: 8px; right: 10px; border: 0; background: none;
  font-size: 18px; color: #4d5f5c; cursor: pointer; }}
#zoom {{ position: absolute; top: 12px; left: 12px; display: flex; flex-direction: column;
  border: 1px solid #d5dedb; border-radius: 6px; background: #fff; overflow: hidden; }}
#zoom button {{ width: 30px; height: 30px; border: 0; background: #fff; color: #122120;
  font: 16px/1 "IBM Plex Sans", sans-serif; cursor: pointer; }}
#zoom button + button {{ border-top: 1px solid #d5dedb; }}
#zoom button:hover {{ background: #f6f8f7; }}
#zoom button:focus-visible {{ outline: 2px solid #0b6b66; outline-offset: -2px; }}
#legend {{ position: absolute; left: 10px; bottom: 10px; display: flex; flex-wrap: wrap;
  gap: 4px 14px; max-width: 70%; padding: 6px 10px; border-radius: 6px;
  background: rgba(246, 248, 247, .9); font-size: 11.5px; color: #4d5f5c; }}
#legend span {{ display: inline-flex; align-items: center; gap: 6px; }}
#legend i {{ display: inline-block; border-radius: 50%; }}
@media (prefers-reduced-motion: reduce) {{ .link.on {{ animation: none; }} #card {{ transition: none; }} }}
</style></head><body><svg></svg><div id="card"></div><div id="legend">{legend_html(active)}</div>
<div id="zoom"><button id="zoom-in" title="Zoom in" aria-label="Zoom in">+</button><button id="zoom-out" title="Zoom out" aria-label="Zoom out">−</button><button id="zoom-fit" title="Fit to view" aria-label="Fit to view">▢</button></div>
<script>{D3.read_text(encoding="utf-8")}</script>
<script>
const D = {data};
const svg = d3.select("svg"), width = svg.node().clientWidth, height = {height};
const still = window.matchMedia("(prefers-reduced-motion: reduce)").matches;
const nodes = D.graph.nodes.map(d => Object.assign({{}}, d));
const links = D.graph.links.map(d => Object.assign({{}}, d));
const on = D.active ? new Set(D.active.nodes) : null;
const onLink = D.active ? new Set(D.active.links.map(l => l[0] + ">" + l[1])) : null;
const big = d => d.group === "diagnosis" || d.group === "intermediate";
const colour = d => (D.active && D.active.levels[d.id]) ? D.levels[D.active.levels[d.id]]
                                                         : D.colours[d.group];
const isOn = d => !on || on.has(d.id);
const linkOn = l => !onLink || onLink.has(l.source.id + ">" + l.target.id);

// An organic layout: every point repels the others, links pull related points together,
// and each family gathers loosely around its own area. Points with long labels keep more
// room around them, so the labels can be read.
const anchors = {{overfitting: [0.27, 0.3], misleading_metrics: [0.73, 0.32], data_leakage: [0.5, 0.76]}};
// Long labels are split into short lines that sit centred under their point, so a circle
// of half the widest line keeps neighbouring labels apart.
function lines(text) {{
  const out = [""];
  text.split(" ").forEach(w => {{
    const last = out.length - 1;
    if (out[last] && (out[last] + " " + w).length > 16) out.push(w);
    else out[last] = out[last] ? out[last] + " " + w : w;
  }});
  return out;
}}
nodes.forEach(d => {{ d.lines = lines(d.label); d.wide = Math.max(...d.lines.map(l => l.length)); }});
const room = d => d.group === "rule" && !(on && on.has(d.id)) ? 9
  : 6 + (big(d) ? 3.8 : 3.3) * d.wide;
const sim = d3.forceSimulation(nodes)
  .force("link", d3.forceLink(links).id(d => d.id).distance(28).strength(0.6))
  .force("charge", d3.forceManyBody().strength(-60))
  .force("x", d3.forceX(d => (d.family ? anchors[d.family][0] : 0.5) * width).strength(d => d.family ? 0.1 : 0.04))
  .force("y", d3.forceY(d => (d.family ? anchors[d.family][1] : 0.5) * height).strength(d => d.family ? 0.1 : 0.04))
  .force("collide", d3.forceCollide(room).strength(0.8).iterations(3));

const g = svg.append("g");
// The wheel scrolls the page; it zooms the graph only with Ctrl or Cmd held down.
const zoom = d3.zoom().scaleExtent([0.3, 3])
  .filter(e => e.type !== "wheel" || e.ctrlKey || e.metaKey)
  .on("zoom", e => g.attr("transform", e.transform));
svg.call(zoom).on("dblclick.zoom", null);

const link = g.append("g").selectAll("path").data(links).join("path")
  .attr("class", l => "link" + (onLink && onLink.has(l.source.id + ">" + l.target.id) ? " on" : ""));
const pulses = g.append("g");
const node = g.append("g").selectAll("circle").data(nodes).join("circle")
  .attr("class", "node").attr("r", d => D.sizes[d.group] * (on && on.has(d.id) && big(d) ? 1.3 : 1))
  .attr("fill", d => d.group === "intermediate" ? "#f6f8f7" : colour(d))
  .attr("stroke", d => d.group === "intermediate" ? colour(d) : "#f6f8f7")
  .attr("stroke-width", d => d.group === "intermediate" ? 2 : 1.5)
  .call(d3.drag()
    .on("start", (e, d) => {{ if (!e.active) sim.alphaTarget(0.3).restart(); d.fx = d.x; d.fy = d.y; }})
    .on("drag", (e, d) => {{ d.fx = e.x; d.fy = e.y; }})
    .on("end", (e, d) => {{ if (!e.active) sim.alphaTarget(0); d.fx = null; d.fy = null; }}));
const label = g.append("g").selectAll("text").data(nodes).join("text")
  .attr("class", d => "label" + (big(d) ? " big" : ""))
  .attr("text-anchor", "middle");
label.selectAll("tspan").data(d => d.lines.map((text, i) => [text, i, d])).join("tspan")
  .attr("x", 0).attr("y", ([, i, d]) => D.sizes[d.group] + 12 + i * (big(d) ? 15 : 14))
  .text(([text]) => text);
const labelShown = d => on ? on.has(d.id) : d.group !== "rule";

// Neighbours of each node, for hover and selection.
const near = new Map(nodes.map(d => [d.id, new Set([d.id])]));
links.forEach(l => {{ near.get(l.source.id).add(l.target.id); near.get(l.target.id).add(l.source.id); }});
let selected = null;
function focusOn(d) {{
  const n = near.get(d.id);
  node.style("opacity", o => n.has(o.id) ? 1 : 0.12);
  label.style("opacity", o => n.has(o.id) ? 1 : 0);
  link.style("opacity", l => l.source.id === d.id || l.target.id === d.id ? 1 : 0.06);
}}
function rest() {{
  node.style("opacity", d => isOn(d) ? 1 : 0.18);
  label.style("opacity", d => labelShown(d) ? 1 : 0);
  link.style("opacity", l => linkOn(l) ? (on ? 1 : 0.55) : 0.12);
}}
rest();
node.on("mouseenter", (e, d) => focusOn(d)).on("mouseleave", () => selected ? focusOn(selected) : rest());

// Clicking a node opens its card; clicking the background or x closes it.
const card = document.getElementById("card");
function add(parent, tag, cls, text) {{
  const el = document.createElement(tag); if (cls) el.className = cls;
  if (text !== undefined) el.textContent = text; parent.appendChild(el); return el;
}}
function openCard(d) {{
  selected = d; focusOn(d); card.replaceChildren();
  add(card, "button", "close", "\\u00d7").onclick = e => {{ e.stopPropagation(); closeCard(); }};
  add(card, "div", "kind", d.info.kind);
  add(card, "div", "title", d.info.title);
  d.info.rows.forEach(([k, v]) => {{ const r = add(card, "div", "row"); add(r, "b", "", k); add(r, "span", "", v); }});
  if (d.info.link) {{ const a = add(add(card, "div", "row"), "a", "", "Read the source");
                     a.href = d.info.link; a.target = "_blank"; a.rel = "noopener"; }}
  card.classList.add("open");
}}
function closeCard() {{ selected = null; card.classList.remove("open"); rest(); }}
node.on("click", (e, d) => {{ e.stopPropagation(); openCard(d); }});
svg.on("click", closeCard);

sim.on("tick", () => {{
  // A gentle curve instead of a straight line: many crossings look calmer.
  link.attr("d", l => {{
    const dx = l.target.x - l.source.x, dy = l.target.y - l.source.y;
    const mx = (l.source.x + l.target.x) / 2 - dy * 0.12, my = (l.source.y + l.target.y) / 2 + dx * 0.12;
    return `M${{l.source.x}},${{l.source.y}} Q${{mx}},${{my}} ${{l.target.x}},${{l.target.y}}`;
  }});
  node.attr("cx", d => d.x).attr("cy", d => d.y);
  label.attr("transform", d => `translate(${{d.x}},${{d.y}})`);
}});

// Frame the graph (or, in a report, the reasoning) inside the box, smoothly.
function fit(duration) {{
  const xs = [], ys = [];
  nodes.filter(d => isOn(d)).forEach(d => {{
    const half = 3.6 * d.wide + 10;
    xs.push(d.x - half, d.x + half); ys.push(d.y - 14, d.y + 14 + 14 * d.lines.length); }});
  const x0 = Math.min(...xs), x1 = Math.max(...xs), y0 = Math.min(...ys), y1 = Math.max(...ys);
  // Keep the bottom strip free for the legend and the top-left corner for the zoom buttons.
  const free = height - document.getElementById("legend").offsetHeight - 24;
  const k = Math.min(on ? 2.2 : 1.4, 0.92 * Math.min((width - 60) / (x1 - x0), free / (y1 - y0)));
  const t = d3.zoomIdentity.translate(width / 2 + 20, free / 2).scale(k)
    .translate(-(x0 + x1) / 2, -(y0 + y1) / 2);
  svg.transition().duration(duration).call(zoom.transform, t);
}}

// Pulses: a small dot travels from an answer through a rule to its conclusion.
const ruleLinks = links.filter(l => l.target.group === "rule" && linkOn(l));
function pulse() {{
  if (!ruleLinks.length || document.hidden) return;
  const first = ruleLinks[Math.floor(Math.random() * ruleLinks.length)];
  const next = links.find(l => l.source.id === first.target.id);
  const path = [first.source, first.target, next.target];
  const dot = pulses.append("circle").attr("class", "pulse").attr("r", 2.6)
    .attr("cx", path[0].x).attr("cy", path[0].y).style("opacity", 0.9);
  dot.transition().duration(700).ease(d3.easeCubicInOut).attr("cx", path[1].x).attr("cy", path[1].y)
     .transition().duration(700).ease(d3.easeCubicInOut).attr("cx", path[2].x).attr("cy", path[2].y)
     .transition().duration(250).style("opacity", 0).remove();
}}

document.getElementById("zoom-in").onclick = () => svg.transition().duration(300).call(zoom.scaleBy, 1.35);
document.getElementById("zoom-out").onclick = () => svg.transition().duration(300).call(zoom.scaleBy, 1 / 1.35);
document.getElementById("zoom-fit").onclick = () => fit(400);

if (still) {{ sim.stop(); sim.tick(300); sim.on("tick")(); fit(0); }}
else {{
  setTimeout(() => fit(900), 700); sim.on("end", () => fit(600));
  setInterval(pulse, 450);
}}
</script></body></html>"""

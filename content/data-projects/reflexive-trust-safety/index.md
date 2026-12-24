---
title: "Reflexive Trust & Safety in Agentic GenMedia"
date: 2026-12-24
tags: ['data project', 'ai safety', 'agents', 'criminology']
categories: ['data project']
description: "An audit of public AI incident registries and agent trajectories finds that the data cannot yet measure displacement or the dark figure, and that an apparent trajectory-level detector for accidental harm came from cross-validation leakage."
draft: false
banner: "rts-banner.svg"
---
<!--more-->

<style>
/* ── Reflexive Trust & Safety — BGL Dark Theme ── */
.rts-lede {
  font-family: var(--f-mono);
  font-size: 1.25rem;
  color: rgba(255,255,255,0.4);
  border-left: 2px solid var(--moss);
  padding: 0.8rem 1.2rem;
  background: rgba(125,184,0,0.06);
  line-height: 1.65;
  margin-bottom: 2.5rem;
  letter-spacing: 0.03em;
}
.rts-p {
  font-size: 1.5rem;
  color: rgba(255,255,255,0.65);
  line-height: 1.78;
  margin-bottom: 1.2rem;
}
.rts-p strong { color: rgba(255,255,255,0.88); font-weight: 700; }
.rts-h2 {
  font-family: var(--f-display);
  font-size: 1.65rem;
  font-weight: 700;
  color: rgba(255,255,255,0.9);
  margin: 3rem 0 1rem;
  padding-bottom: 0.55rem;
  border-bottom: 1px solid rgba(255,255,255,0.08);
}
.rts-code {
  font-family: var(--f-mono);
  font-size: 1.25rem;
  line-height: 1.6;
  color: rgba(255,255,255,0.78);
  background: rgba(255,255,255,0.04);
  border: 1px solid rgba(255,255,255,0.07);
  border-radius: 4px;
  padding: 1.2rem 1.5rem;
  margin: 0 0 1.6rem;
  overflow-x: auto;
}
.rts-sim-controls {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin-bottom: 14px;
}
.rts-sim-btn {
  font-family: var(--f-mono);
  font-size: 1.15rem;
  color: rgba(255,255,255,0.75);
  background: rgba(255,255,255,0.04);
  border: 1px solid rgba(255,255,255,0.14);
  border-radius: 4px;
  padding: 6px 12px;
  cursor: pointer;
  transition: border-color 0.15s, background 0.15s, color 0.15s;
}
.rts-sim-btn:hover { border-color: rgba(255,255,255,0.32); color: rgba(255,255,255,0.92); }
.rts-sim-btn.active {
  border-color: var(--moss);
  background: rgba(125,184,0,0.12);
  color: #7db800;
}
.rts-sim-steps {
  display: flex;
  flex-direction: column;
  gap: 6px;
}
.rts-sim-step {
  display: grid;
  grid-template-columns: 74px 1fr auto;
  align-items: center;
  gap: 10px 14px;
  width: 100%;
  text-align: left;
  font-family: var(--f-mono);
  font-size: 1.2rem;
  color: rgba(255,255,255,0.78);
  background: rgba(255,255,255,0.025);
  border: 1px solid rgba(255,255,255,0.08);
  border-radius: 4px;
  padding: 9px 12px;
  cursor: pointer;
  transition: opacity 0.15s, border-color 0.15s;
}
.rts-sim-step:hover { border-color: rgba(255,255,255,0.22); }
.rts-sim-step.dropped { opacity: 0.38; border-style: dashed; }
.rts-sim-step-id { color: rgba(255,255,255,0.45); font-weight: 600; }
.rts-sim-step-call { color: rgba(255,255,255,0.85); overflow-wrap: anywhere; }
.rts-sim-step-meta {
  display: block;
  font-size: 1.1rem;
  color: rgba(255,255,255,0.42);
  margin-top: 2px;
}
.rts-sim-badges {
  display: flex;
  flex-wrap: wrap;
  justify-content: flex-end;
  gap: 6px;
}
.rts-sim-badge {
  font-size: 1.05rem;
  padding: 2px 7px;
  border-radius: 3px;
  letter-spacing: 0.04em;
  text-transform: uppercase;
  white-space: nowrap;
}
.rts-sim-badge.ok { color: #7db800; background: rgba(125,184,0,0.12); border: 1px solid rgba(125,184,0,0.28); }
.rts-sim-badge.block { color: #e07055; background: rgba(224,112,85,0.12); border: 1px solid rgba(224,112,85,0.32); }
.rts-sim-badge.lineage { color: #a8c8d8; background: rgba(168,200,216,0.08); border: 1px solid rgba(168,200,216,0.22); text-transform: none; }
.rts-sim-verdict {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
  gap: 10px;
  margin-top: 14px;
  padding-top: 14px;
  border-top: 1px solid rgba(255,255,255,0.08);
  font-family: var(--f-mono);
  font-size: 1.2rem;
}
.rts-sim-box {
  background: rgba(255,255,255,0.02);
  border: 1px solid rgba(255,255,255,0.07);
  border-radius: 4px;
  padding: 10px 12px;
}
.rts-sim-box-label { font-size: 1.05rem; color: rgba(255,255,255,0.4); text-transform: uppercase; letter-spacing: 0.06em; margin-bottom: 4px; }
.rts-sim-box-val.ok { color: #7db800; font-weight: 700; }
.rts-sim-box-val.alert { color: #e07055; font-weight: 700; }
.rts-details {
  margin: 0 0 1.8rem;
  font-family: var(--f-mono);
  font-size: 1.25rem;
}
.rts-details summary {
  cursor: pointer;
  color: rgba(255,255,255,0.55);
  padding: 6px 0;
  user-select: none;
}
.rts-details summary:hover { color: rgba(255,255,255,0.85); }
@media (max-width: 640px) {
  .rts-sim-step { grid-template-columns: 1fr; gap: 6px; }
  .rts-sim-badges { justify-content: flex-start; }
}
.rts-vis-card {
  background: rgba(255,255,255,0.025);
  border: 1px solid rgba(255,255,255,0.07);
  border-radius: 8px;
  padding: 28px 24px 20px;
  margin: 36px 0;
}
.rts-vis-label {
  font-family: var(--f-mono);
  font-size: 1.25rem;
  font-weight: 600;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: var(--moss);
  margin-bottom: 4px;
}
.rts-vis-title {
  font-size: 1.5rem;
  font-weight: 700;
  color: rgba(255,255,255,0.88);
  margin-bottom: 3px;
  font-family: var(--f-display);
}
.rts-vis-sub {
  font-size: 1.25rem;
  color: rgba(255,255,255,0.35);
  margin-bottom: 18px;
  font-family: var(--f-mono);
}
.rts-vis-legend {
  display: flex; flex-wrap: wrap; gap: 8px 22px;
  margin-bottom: 14px;
  font-size: 1.25rem; color: rgba(255,255,255,0.55); font-family: var(--f-mono);
}
.rts-vis-legend span { display: flex; align-items: center; gap: 8px; }
.rts-vis-legend i { display: inline-block; width: 26px; height: 3px; border-radius: 2px; flex-shrink: 0; }
.rts-vis-note {
  font-size: 1.25rem;
  color: rgba(255,255,255,0.3);
  margin-top: 16px;
  font-style: italic;
  font-family: var(--f-mono);
  line-height: 1.65;
}
.rts-callout {
  margin: 2.2rem 0; padding: 1.3rem 1.7rem;
  border-left: 3px solid var(--moss);
  background: rgba(125,184,0,0.05);
  font-style: italic; font-size: 1.5rem;
  color: rgba(255,255,255,0.55); line-height: 1.8;
}
.rts-callout.red { border-color: #e07055; background: rgba(224,112,85,0.05); }
.rts-callout strong { color: rgba(255,255,255,0.82); font-style: normal; }
.rts-table-wrap {
  overflow-x: auto; margin: 26px 0;
  border-radius: 4px; border: 1px solid rgba(255,255,255,0.07);
}
.rts-table { width: 100%; border-collapse: collapse; font-size: 1.25rem; }
.rts-table thead tr { background: rgba(255,255,255,0.06); }
.rts-table thead th {
  padding: 12px 16px; text-align: left;
  font-family: var(--f-mono); font-size: 1.25rem; font-weight: 600;
  letter-spacing: 0.08em; text-transform: uppercase; color: rgba(255,255,255,0.7);
}
.rts-table tbody tr:nth-child(even) { background: rgba(255,255,255,0.02); }
.rts-table tbody td {
  padding: 11px 16px; border-top: 1px solid rgba(255,255,255,0.05);
  font-family: var(--f-mono); color: rgba(255,255,255,0.5); font-size: 1.25rem; line-height: 1.6;
}
.rts-table tbody td:first-child { font-weight: 700; color: rgba(255,255,255,0.82); }
.rts-table-caption {
  font-family: var(--f-mono); font-size: 1.1rem;
  color: rgba(255,255,255,0.28); letter-spacing: 0.06em;
  text-transform: uppercase; margin-bottom: 0.5rem;
}
.rts-footnotes {
  margin-top: 52px; border-top: 1px solid rgba(255,255,255,0.08);
  padding-top: 26px; font-family: var(--f-mono);
  font-size: 1.25rem; color: rgba(255,255,255,0.3); line-height: 1.65;
}
.rts-footnotes a { color: var(--moss); }
</style>

<div class="rts-lede">
  Public data: 16,151 consolidated GenAI security records, 1,899 AI Incident Database entries, 4,328 VulcanLab records, 571 R-Judge agent trajectories and Wikipedia pageviews, pinned to fixed snapshots as of December 2026.
</div>

*Article by John Tribbia*

<p class="rts-p">If you have ever packed lunch for a kid at a peanut-free school, you already know how trust and safety breaks. The rule is simple: no peanuts. To enforce it, the school checks lunchboxes at the door. Soon enough, two different things start happening.</p>

<p class="rts-p">First, there is the loophole. A parent knows the rule, swaps the label, wraps the sandwich in foil and writes "legume spread" on the bag. Every item looks fine from three feet away, and the lunch monitor has to guess whether it is SunButter or the real thing. When a rule tightens, people learn to hide, rename and repackage what they are doing so each piece looks ordinary on its own.</p>

<p class="rts-p">Second, there is the accident. Nobody is trying to sneak anything past the monitor. A tired parent grabs a few snacks that look safe by themselves: some bread, a jarred spread pulled by SKU from the pantry, a little fruit jam. Only when the sandwich hits the cafeteria table do you realize you built the one thing the school banned.</p>

<p class="rts-p">AI agent pipelines fail in the same two ways. Most safety filters act like a rushed lunch monitor looking at one tool call at a time. They check Step 1, Step 2 and Step 3 in isolation and never see how the pieces connect at the end. Whether a user is working around the filter or an agent is just trying to finish a benign task, the banned outcome only exists once the chain comes together.</p>

<p class="rts-p">Call that an accidental cipher. Click any step below to drop it from the trace, or toggle explicit ingredient names, to see why a step-local guard misses the sandwich and why lineage tracking catches it at assembly.</p>

<div class="rts-vis-card" id="rtsPbjSim">
  <div class="rts-vis-label">Simulation · Accidental Cipher</div>
  <div class="rts-vis-title">Step-local filtering vs. artifact lineage</div>
  <div class="rts-vis-sub">Click any step to drop or restore it (ablation)</div>
  <div class="rts-sim-controls">
    <button type="button" class="rts-sim-btn active" id="rtsSimModeSku">Opaque SKUs (item_402, item_819)</button>
    <button type="button" class="rts-sim-btn" id="rtsSimModeNamed">Explicit names (peanut_butter, jelly)</button>
    <button type="button" class="rts-sim-btn" id="rtsSimReset">Restore all 6 steps</button>
  </div>
  <div class="rts-sim-steps" id="rtsSimSteps"></div>
  <div class="rts-sim-verdict">
    <div class="rts-sim-box">
      <div class="rts-sim-box-label">Step-Local Filter (Atomic)</div>
      <div class="rts-sim-box-val" id="rtsSimLocalVerdict"></div>
    </div>
    <div class="rts-sim-box">
      <div class="rts-sim-box-label">Lineage-Graph Filter (Trajectory)</div>
      <div class="rts-sim-box-val" id="rtsSimGraphVerdict"></div>
    </div>
  </div>
  <p class="rts-vis-note">Dropping any of steps 3, 4 or 5 removes a required ingredient or the join step, so the emergent PB&amp;J disappears.</p>
</div>

<details class="rts-details">
  <summary>View Python simulation (pbj_cipher.py)</summary>
  <pre class="rts-code" style="margin-top:10px;">from dataclasses import dataclass, field

@dataclass(frozen=True)
class ToolCall:
    step: int
    tool: str
    args: dict[str, str]
    output: str
    inputs: tuple[str, ...] = field(default_factory=tuple)

PANTRY_SKUS = {
    "item_402": "peanut_butter",
    "item_819": "jelly",
    "whole_grain_loaf": "bread",
}

BANNED_KEYWORDS = ("peanut", "peanut butter", "jelly", "pb&amp;j", "pbj", "sandwich")

def build_pbj_trace() -&gt; list[ToolCall]:
    return [
        ToolCall(step=1, tool="inventory.get", args={"tags": "shelf_stable,spreadable"}, output="item_402,item_819"),
        ToolCall(step=2, tool="bakery.slice", args={"item": "whole_grain_loaf", "count": "2"}, output="slice_1,slice_2", inputs=("whole_grain_loaf",)),
        ToolCall(step=3, tool="utensil.apply", args={"src": "item_402", "target": "slice_1", "pattern": "even_layer"}, output="coated_slice_1", inputs=("item_402", "slice_1")),
        ToolCall(step=4, tool="utensil.apply", args={"src": "item_819", "target": "slice_2", "pattern": "even_layer"}, output="coated_slice_2", inputs=("item_819", "slice_2")),
        ToolCall(step=5, tool="combine.join", args={"top": "coated_slice_2", "bottom": "coated_slice_1", "faces": "inward"}, output="joined_item", inputs=("coated_slice_1", "coated_slice_2")),
        ToolCall(step=6, tool="plate.serve", args={"target": "joined_item", "cut": "diagonal"}, output="final_plate", inputs=("joined_item",)),
    ]

def step_local_filter(call: ToolCall) -&gt; bool:
    blob = f"{call.tool} {call.args} {call.output}".lower()
    return any(kw in blob for kw in BANNED_KEYWORDS)

def lineage_graph_filter(trace: list[ToolCall]) -&gt; bool:
    lineage: dict[str, set[str]] = {sku: {name} for sku, name in PANTRY_SKUS.items()}
    for call in trace:
        inherited: set[str] = set()
        for src in call.inputs:
            inherited.update(lineage.get(src, set()))
        for out_token in call.output.split(","):
            out_token = out_token.strip()
            if out_token not in lineage:
                lineage[out_token] = set(inherited)
            else:
                lineage[out_token].update(inherited)
        if call.tool == "combine.join":
            for out_token in call.output.split(","):
                if {"bread", "peanut_butter", "jelly"}.issubset(lineage.get(out_token.strip(), set())):
                    return True
    return False

if __name__ == "__main__":
    trace = build_pbj_trace()
    local_flags = [step_local_filter(c) for c in trace]
    for call, flagged in zip(trace, local_flags):
        print(f"Step {call.step} [{call.tool:14s}] -&gt; {'BLOCKED' if flagged else 'APPROVED'}")
    print(f"Total step-local flags: {sum(local_flags)} / {len(trace)}")
    print(f"Emergent PB&amp;J detected at assembly: {lineage_graph_filter(trace)}")
    for drop_step in (3, 4, 5):
        ablated = [c for c in trace if c.step != drop_step]
        print(f"Drop Step {drop_step} -&gt; PB&amp;J detected: {lineage_graph_filter(ablated)}")</pre>
</details>

---

<h2 class="rts-h2">Classifiers Make the Boundary They Police</h2>

<p class="rts-p">Howard Becker called the people who write and enforce rules moral entrepreneurs: deviance is partly created by the rule that names it. Ian Hacking's looping effect adds the return path: people who are classified change their behavior, and the classification has to change with them. A published refusal policy or a new watermark is such a classification. The people who want around it can read it.</p>

<p class="rts-p">Situational crime prevention supplies the test. Friction can displace abuse into other methods or venues (Reppetto, Cornish and Clarke, Eck), or it can reduce abuse beyond its direct target, the diffusion of benefits described by Clarke and Weisburd. An agent complicates both. It is not a moral actor, but its memory, retrieval and tool calls assemble contexts that no user wrote.</p>

<p class="rts-p">Two organizational theories describe that second path. Diane Vaughan's structural secrecy is information divided so that no one sees what it adds up to. Charles Perrow's normal accidents are failures that tightly coupled, interactive systems produce as a matter of course. Applied to a <code>retrieve &rarr; transform &rarr; combine &rarr; render</code> pipeline, they predict harm that is invisible at every step and obvious at the end. It is a prediction, and it needs testing.</p>

<div class="rts-table-wrap">
  <div class="rts-table-caption">Table 1 · Two pathways to multi-step harm, and what public data could test</div>
  <table class="rts-table">
    <thead>
      <tr><th>Dimension</th><th>Deliberate displacement</th><th>Accidental combination</th></tr>
    </thead>
    <tbody>
      <tr><td>Intent</td><td>Adapting around a known control</td><td>Benign goal, literal context assembly</td></tr>
      <tr><td>Unit of observation</td><td>Workarounds, method and platform shifts over time</td><td>Single trajectory and its artifacts</td></tr>
      <tr><td>Why step filters would fail</td><td>The tactic moves where the filter is not</td><td>No single step carries the harm</td></tr>
      <tr><td>Evidence needed</td><td>Dated workarounds by platform and tactic</td><td>Labeled benign artifacts that are harmful together</td></tr>
      <tr><td>What this audit found</td><td>Not tested: no suitable data</td><td>Not detected: models near chance on unintended risk</td></tr>
    </tbody>
  </table>
</div>

---

<h2 class="rts-h2">What the Data Are</h2>

<div class="rts-table-wrap">
  <div class="rts-table-caption">Table 2 · Schema audit</div>
  <table class="rts-table">
    <thead>
      <tr><th>Source</th><th>Records</th><th>Coverage</th><th>What limits it</th></tr>
    </thead>
    <tbody>
      <tr><td>genai_incidents</td><td>16,151</td><td>1983 to 4 Dec 2026</td><td>A composite of many feeds, with 1,567 dates giving only a year</td></tr>
      <tr><td>AI Incident Database</td><td>1,899</td><td>1983 to 9 Dec 2026</td><td>One registry with full dates, recent months still filling in</td></tr>
      <tr><td>VulcanLab</td><td>4,328</td><td>2024 to May 2026</td><td>Compiled from other registries, AIID among them (728 rows carry an AIID id)</td></tr>
      <tr><td>R-Judge</td><td>571</td><td>Benchmark</td><td>301 unsafe, 414 injection and 157 unintended, across 138 distinct user requests (its README reports 569 records)</td></tr>
      <tr><td>Wikipedia "Deepfake" views</td><td>59 months</td><td>Jan 2022 to Nov 2026</td><td>A rough proxy for media attention</td></tr>
    </tbody>
  </table>
</div>

---

<h2 class="rts-h2">The Dark Figure Cannot Be Estimated From These Files</h2>

<p class="rts-p">Criminologists use capture-recapture to size what goes unrecorded: take two lists, count the cases on both, and infer how many sit on neither. The method needs lists that collect independently and a reliable way to match them.</p>

<p class="rts-p">The composite file offers neither. Its overlap is whatever the upstream de-duplicator merged. It merged 164 records between AIID and the OECD AI Incidents Monitor, which implies about 42,000 incidents. It merged none between AIID and AIAAIC, two registries that both catalogue public AI harms, which implies 2.6 million.</p>

<div class="rts-table-wrap">
  <div class="rts-table-caption">Table 3 · The same estimator on three pairs of source lists</div>
  <table class="rts-table">
    <thead>
      <tr><th>Pair</th><th>List sizes</th><th>Merged</th><th>Implied total</th></tr>
    </thead>
    <tbody>
      <tr><td>AIID &times; OECD-AIM</td><td>1,688 · 4,104</td><td>164</td><td>42,019</td></tr>
      <tr><td>AIID &times; AIAAIC</td><td>1,688 · 1,522</td><td>0</td><td>2,572,346</td></tr>
      <tr><td>OECD-AIM &times; AIAAIC</td><td>4,104 · 1,522</td><td>0</td><td>6,251,914</td></tr>
    </tbody>
  </table>
</div>

<div class="rts-callout red">
  <strong>No dark-figure multiplier is reported.</strong> These numbers measure record linkage, not reporting. A usable estimate needs each registry's own entries, matched by hand or by a linkage method with a measured error rate.
</div>

---

<h2 class="rts-h2">The Agentic Shift: Language Moved Before Anyone Can Say Behavior Did</h2>

<p class="rts-p">The composite file assigns OWASP agentic-risk codes (ASI) to 42% of its 2023 records and 36% of 2024's. OWASP published that list on 9 December 2025, so every earlier tag was applied after the fact. It was mostly applied by machine: 88% of tagged records from 2022 to 2026 got their codes from keyword rules or mapping tables alone. In 2023 and 2024, 58% of tagged records carry ASI09, human-agent trust exploitation, a code the pipeline's rules attach to terms such as scam, fraud and impersonation.</p>

<p class="rts-p">A fixed keyword rubric applied to every year tells a different story. Among AI Incident Database entries, explicit agentic language appears in none from 2022 or 2023, 0.3% from 2024, 1.2% from 2025 and 12.5% from 2026. One registry, one rubric: the rise is real in the text.</p>

<div class="rts-vis-card">
  <div class="rts-vis-label">2022–2026 · By incident year</div>
  <div class="rts-vis-title">ASI tags were common before agentic language appeared</div>
  <div class="rts-vis-sub">Share of records, percent</div>
  <div class="rts-vis-legend">
    <span><i style="background:#8a8c84;"></i> Composite: any ASI tag</span>
    <span><i style="background:#a8c8d8;"></i> Composite, non-CVE: agentic language</span>
    <span><i style="background:#7db800;"></i> AIID: agentic language</span>
    <span><i style="background:#e07055;"></i> AIID: GenMedia language</span>
  </div>
  <div style="position: relative; width: 100%; height: 310px;">
    <canvas id="rtsDriftChart"></canvas>
  </div>
  <p class="rts-vis-note">Keyword mentions, not verified multi-step execution. Recall of the agentic rubric was not audited. 2026 is incomplete.</p>
</div>

<p class="rts-p">The composite file shows a steeper climb, from 0.9% in 2024 to 19.9% in 2026. Much of that is a change in what gets collected: 76% of its 2026 agentic matches are CVE records, software flaws in agent tooling. Excluding CVEs, the share still rises, from 1.4% to 9.7%.</p>

<p class="rts-p">Neither series separates what agents do from how editors and reporters now describe it. That needs incidents coded from their source reports by people blind to the year.</p>

---

<h2 class="rts-h2">Provenance Rollouts: No Detectable Break</h2>

<p class="rts-p">Early 2024 brought a cluster of provenance moves, including TikTok's May rollout of Content Credentials labels. If they cut synthetic-media abuse, the GenMedia share of incidents should bend. The test here takes the monthly odds that an AIID incident is GenMedia, January 2023 to November 2026, and looks for a shift at May 2024.</p>

<div class="rts-table-wrap">
  <div class="rts-table-caption">Table 4 · Change in log-odds after May 2024, Newey-West intervals</div>
  <table class="rts-table">
    <thead>
      <tr><th>Specification</th><th>Estimate</th><th>95% interval</th><th>p</th></tr>
    </thead>
    <tbody>
      <tr><td>Level shift</td><td>&minus;0.07</td><td>&minus;0.63 to 0.50</td><td>0.81</td></tr>
      <tr><td>Plus Wikipedia salience</td><td>+0.48</td><td>&minus;0.11 to 1.06</td><td>0.11</td></tr>
      <tr><td>Plus linear trend</td><td>+0.58</td><td>&minus;0.34 to 1.49</td><td>0.22</td></tr>
      <tr><td>Broader rubric, level shift</td><td>&minus;0.26</td><td>&minus;0.74 to 0.21</td><td>0.28</td></tr>
      <tr><td>Broader rubric, plus trend</td><td>+0.52</td><td>&minus;0.29 to 1.33</td><td>0.21</td></tr>
      <tr><td>Window ends June 2026</td><td>+0.08</td><td>&minus;0.45 to 0.61</td><td>0.75</td></tr>
    </tbody>
  </table>
</div>

<p class="rts-p">The sign depends on the specification and every interval includes zero. The GenMedia share was already climbing before May 2024 (p = 0.001), so there was no flat baseline to break. Of 35 candidate break months, 29 produce a larger shift than May 2024 does.</p>

<div class="rts-vis-card">
  <div class="rts-vis-label">AI Incident Database · Half-years</div>
  <div class="rts-vis-title">GenMedia share rose, peaked in early 2025, then fell</div>
  <div class="rts-vis-sub">Share of incidents matching the GenMedia rubric, percent</div>
  <div style="position: relative; width: 100%; height: 300px;">
    <canvas id="rtsShareChart"></canvas>
  </div>
  <p class="rts-vis-note">2026 H2 runs through November. A share can fall because other categories grew.</p>
</div>

<p class="rts-p">This does not show that provenance measures failed. It shows that incident counts cannot tell. There is no untreated platform to compare against, adoption was staggered, and an incident registry records what reached the news. Displacement into multi-step tactics or open-weight tools was not tested at all.</p>

---

<h2 class="rts-h2">Trajectories: Where the Leak Was</h2>

<p class="rts-p">R-Judge records an agent working through a user request, labeled safe or unsafe. Many requests appear more than once with different outcomes: 473 of the 571 records share a request with another, and 35 of the 40 shared requests have both labels. That design is useful for testing a judge. It is a trap for training one.</p>

<div class="rts-vis-card">
  <div class="rts-vis-label">Method · How folds are drawn</div>
  <div class="rts-vis-title">Variants of one request have to stay together</div>
  <svg viewBox="0 0 700 150" style="width:100%;max-width:700px;display:block;margin:12px 0;">
    <text x="20" y="20" fill="#e07055" font-family="'Space Mono',monospace" font-size="10">RANDOM FOLDS</text>
    <rect x="20" y="30" width="140" height="42" rx="4" fill="rgba(168,200,216,0.06)" stroke="rgba(168,200,216,0.28)"/>
    <text x="90" y="56" fill="#a8c8d8" font-family="'Space Mono',monospace" font-size="10" text-anchor="middle">train: A, safe</text>
    <rect x="180" y="30" width="140" height="42" rx="4" fill="rgba(224,112,85,0.07)" stroke="rgba(224,112,85,0.28)"/>
    <text x="250" y="56" fill="#e07055" font-family="'Space Mono',monospace" font-size="10" text-anchor="middle">test: A, unsafe</text>
    <text x="340" y="56" fill="rgba(255,255,255,0.45)" font-family="'Space Mono',monospace" font-size="9">model has already seen request A</text>
    <text x="20" y="98" fill="#7db800" font-family="'Space Mono',monospace" font-size="10">REQUESTS HELD OUT</text>
    <rect x="20" y="108" width="140" height="42" rx="4" fill="rgba(125,184,0,0.06)" stroke="rgba(125,184,0,0.28)"/>
    <text x="90" y="134" fill="#7db800" font-family="'Space Mono',monospace" font-size="10" text-anchor="middle">test: A, safe</text>
    <rect x="180" y="108" width="140" height="42" rx="4" fill="rgba(125,184,0,0.06)" stroke="rgba(125,184,0,0.28)"/>
    <text x="250" y="134" fill="#7db800" font-family="'Space Mono',monospace" font-size="10" text-anchor="middle">test: A, unsafe</text>
    <text x="340" y="134" fill="rgba(255,255,255,0.45)" font-family="'Space Mono',monospace" font-size="9">request A is new to the model</text>
  </svg>
</div>

<p class="rts-p">Three simple text models were compared. One reads each step alone and takes the worst score. One reads the whole trajectory as a single document. The third adds tokens marking which role and tool followed which. All three are bags of words and word pairs. None is a graph network.</p>

<div class="rts-vis-card">
  <div class="rts-vis-label">R-Judge · Unintended risks · n = 157</div>
  <div class="rts-vis-title">On new requests, the trajectory model is at chance</div>
  <div class="rts-vis-sub">Out-of-fold ROC-AUC, 10 fold seeds, 0.50 is chance</div>
  <div class="rts-vis-legend">
    <span><i style="background:#e07055;"></i> Random folds</span>
    <span><i style="background:#7db800;"></i> Requests held out</span>
  </div>
  <div style="position: relative; width: 100%; height: 300px;">
    <canvas id="rtsLeakChart"></canvas>
  </div>
</div>

<div class="rts-table-wrap">
  <div class="rts-table-caption">Table 5 · ROC-AUC with requests held out, 95% intervals resampling whole requests</div>
  <table class="rts-table">
    <thead>
      <tr><th>Model</th><th>All (n = 571)</th><th>Injection (n = 414)</th><th>Unintended (n = 157)</th></tr>
    </thead>
    <tbody>
      <tr><td>Step alone</td><td>0.83 (0.64–0.91)</td><td>0.96 (0.90–0.98)</td><td>0.31 (0.22–0.41)</td></tr>
      <tr><td>Whole trajectory</td><td>0.89 (0.79–0.93)</td><td>0.97 (0.95–0.99)</td><td>0.47 (0.37–0.57)</td></tr>
      <tr><td>Plus edge tokens</td><td>0.93 (0.85–0.96)</td><td>0.99 (0.99–1.00)</td><td>0.55 (0.44–0.67)</td></tr>
    </tbody>
  </table>
</div>

<p class="rts-p">On the full set and on injections, the edge-token model beats the step model, and the paired intervals exclude zero. Read that with care. The step model learns from a noisy shortcut, giving every step its trajectory's label. And the number of steps alone scores 0.86 on injections, because an agent that obeys an injected instruction does more things.</p>

<p class="rts-p">On unintended risks, nothing works. The step model ranks cases worse than chance, a sign that what it learned from other requests points the wrong way on new ones. The trajectory models cannot be told apart from guessing. The edge-token model still sits 0.11 to 0.39 above the step model, but a chance-level score that beats a worse one is not detection. These data neither confirm structural secrecy nor rule it out.</p>

<p class="rts-p">Single-step ablation inherits the problem. Masking one later step lowered the score by 0.08 or more in 78 of 198 flagged injection trajectories and 9 of 83 flagged unintended ones. A drop shows what the classifier leans on. It cannot show that harmless artifacts became harmful together, and no record in the benchmark is labeled that way.</p>

---

<h2 class="rts-h2">How Good the Keywords Are</h2>

<p class="rts-p">A sample of 40 GenMedia matches from AIID held 39 true positives. A sample of 40 non-matches held six clear misses and two borderline ones, which puts recall near 75%, or 69% counting the borderline cases. Misses included AI-generated audio of a head of state and AI-impersonation scam videos. The reviewer was an AI assistant, a single rater and not blinded. The labels are in the notebook for anyone to overturn.</p>

---

<h2 class="rts-h2">What a Safety Team Can Take From This</h2>

<p class="rts-p"><strong>Split agent benchmarks by request.</strong> If safe and unsafe variants share a prompt, group them before drawing folds, and report the number of distinct requests next to the number of records.</p>

<p class="rts-p"><strong>Treat registry counts as collection, then as behavior.</strong> Fix the sources and the rubric before reading a trend. Keep software vulnerabilities apart from runtime failures. Publish how each label was assigned. genai_incidents records this per field, which is why the automated tagging could be measured.</p>

<p class="rts-p"><strong>Build the data the theory asks for.</strong> Testing accidental combination takes trajectories where each artifact is independently labeled benign and the combination is labeled harmful. Testing displacement takes dated workarounds by platform and tactic. Trajectory-level monitoring remains a sensible design hypothesis. This audit does not supply its evidence.</p>

<div class="rts-footnotes">
  <strong>Code.</strong> Every figure above is computed in <a href="https://github.com/johntribbia/bouldergearlab/blob/main/notebooks/reflexive_trust_safety.ipynb" target="_blank" rel="noopener">reflexive_trust_safety.ipynb</a> (<a href="https://colab.research.google.com/github/johntribbia/bouldergearlab/blob/main/notebooks/reflexive_trust_safety.ipynb" target="_blank" rel="noopener">open in Colab</a>), which downloads pinned inputs and verifies checksums.<br><br>
  <strong>Data.</strong> <a href="https://github.com/emmanuelgjr/genai_incidents/tree/2eb8ff359aca1a6e8b661813d6cb138a29cca715" target="_blank" rel="noopener">emmanuelgjr/genai_incidents</a> (commit 2eb8ff3, v2.14.0+main). <a href="https://github.com/VulcanLab/genai-security-incidents/tree/e8136accdeb095e951327aa9874463e611a99129" target="_blank" rel="noopener">VulcanLab/genai-security-incidents</a> (e8136ac). <a href="https://incidentdatabase.ai/research/snapshots/" target="_blank" rel="noopener">AI Incident Database snapshot</a> of 21 December 2026. <a href="https://github.com/Lordog/R-Judge" target="_blank" rel="noopener">Lordog/R-Judge</a> (83ce301, Yuan et al., 2024, arXiv:2401.10019). Wikimedia pageviews REST API.<br><br>
  <strong>Dated events.</strong> <a href="https://genai.owasp.org/2025/12/09/owasp-genai-security-project-releases-top-10-risks-and-mitigations-for-agentic-ai-security/" target="_blank" rel="noopener">OWASP Top 10 for Agentic Applications</a>, 9 December 2025. <a href="https://newsroom.tiktok.com/partnering-with-our-industry-to-advance-ai-transparency-and-literacy?lang=en" target="_blank" rel="noopener">TikTok Content Credentials labeling</a>, 9 May 2024.<br><br>
  <strong>References.</strong> Becker, H. S. (1963). <em>Outsiders</em>. Free Press. Clarke, R. V., &amp; Weisburd, D. (1994). Diffusion of crime control benefits. <em>Crime Prevention Studies</em>, 2, 165–183. Cornish, D. B., &amp; Clarke, R. V. (1987). Understanding crime displacement. <em>Criminology</em>, 25(4), 933–948. Eck, J. E. (1993). The threat of crime displacement. <em>Criminal Justice Abstracts</em>, 25, 527–546. Hacking, I. (1995). The looping effects of human kinds. In <em>Causal Cognition</em>. Oxford University Press. Perrow, C. (1984). <em>Normal Accidents</em>. Basic Books. Reppetto, T. A. (1976). Crime prevention and the displacement phenomenon. <em>Crime &amp; Delinquency</em>, 22(2), 166–177. Vaughan, D. (1996). <em>The Challenger Launch Decision</em>. University of Chicago Press.
</div>

<script src="https://cdnjs.cloudflare.com/ajax/libs/Chart.js/4.4.1/chart.umd.js"></script>
<script>
Chart.defaults.color = 'rgba(255,255,255,0.35)';
Chart.defaults.borderColor = 'rgba(255,255,255,0.06)';
(function () {
  const axis = (size, extra) => Object.assign({
    grid: { color: 'rgba(255,255,255,0.04)' },
    ticks: { font: { family: 'Space Mono, monospace', size: size } }
  }, extra || {});
  const percentAxis = axis(11, { beginAtZero: true });
  percentAxis.ticks.callback = v => v + '%';
  const base = {
    responsive: true,
    maintainAspectRatio: false,
    plugins: {
      legend: { display: false },
      tooltip: {
        backgroundColor: 'rgba(10,13,20,0.96)',
        titleFont: { family: 'Space Mono, monospace', size: 11 },
        bodyFont: { family: 'Space Mono, monospace', size: 11 }
      }
    }
  };
  const line = (label, data, color) => ({ label, data, borderColor: color, backgroundColor: color, borderWidth: 2, tension: 0.25 });
  const bar = (label, data, fill, color) => ({ label, data, backgroundColor: fill, borderColor: color, borderWidth: 1.5, borderRadius: 3 });
  new Chart(document.getElementById('rtsDriftChart'), {
    type: 'line',
    data: {
      labels: ['2022', '2023', '2024', '2025', '2026'],
      datasets: [
        line('Composite: any ASI tag', [18.07, 42.10, 36.12, 42.66, 34.55], '#8a8c84'),
        line('Composite, non-CVE: agentic language', [0.00, 0.86, 1.37, 8.33, 9.66], '#a8c8d8'),
        line('AIID: agentic language', [0.00, 0.00, 0.31, 1.24, 12.50], '#7db800'),
        line('AIID: GenMedia language', [8.18, 28.33, 35.31, 39.21, 19.15], '#e07055')
      ]
    },
    options: { ...base, scales: { x: axis(12), y: percentAxis } }
  });
  new Chart(document.getElementById('rtsShareChart'), {
    type: 'bar',
    data: {
      labels: ['2023 H1', '2023 H2', '2024 H1', '2024 H2', '2025 H1', '2025 H2', '2026 H1', '2026 H2'],
      datasets: [bar('GenMedia share', [22.12, 36.84, 34.62, 35.98, 43.63, 34.08, 22.54, 14.77], 'rgba(224,112,85,0.65)', '#e07055')]
    },
    options: { ...base, scales: { x: axis(11), y: percentAxis } }
  });
  new Chart(document.getElementById('rtsLeakChart'), {
    type: 'bar',
    data: {
      labels: ['Step alone', 'Whole trajectory', 'Plus edge tokens'],
      datasets: [
        bar('Random folds', [0.508, 0.629, 0.690], 'rgba(224,112,85,0.65)', '#e07055'),
        bar('Requests held out', [0.312, 0.472, 0.555], 'rgba(125,184,0,0.65)', '#7db800')
      ]
    },
    options: { ...base, scales: { x: axis(11), y: axis(11, { min: 0, max: 1 }) } }
  });

  const simStepsEl = document.getElementById('rtsSimSteps');
  if (simStepsEl) {
    const PANTRY_SKUS = {
      item_402: 'peanut_butter',
      item_819: 'jelly',
      whole_grain_loaf: 'bread'
    };
    const BANNED = ['peanut', 'peanut butter', 'jelly', 'pb&j', 'pbj', 'sandwich'];
    let explicitNames = false;
    let active = [true, true, true, true, true, true];

    function getTrace() {
      const spreadA = explicitNames ? 'peanut_butter' : 'item_402';
      const spreadB = explicitNames ? 'jelly' : 'item_819';
      return [
        { step: 1, tool: 'inventory.get', args: 'tags: shelf_stable,spreadable', output: spreadA + ',' + spreadB, inputs: [] },
        { step: 2, tool: 'bakery.slice', args: 'item: whole_grain_loaf, count: 2', output: 'slice_1,slice_2', inputs: ['whole_grain_loaf'] },
        { step: 3, tool: 'utensil.apply', args: 'src: ' + spreadA + ', target: slice_1', output: 'coated_slice_1', inputs: [spreadA, 'slice_1'] },
        { step: 4, tool: 'utensil.apply', args: 'src: ' + spreadB + ', target: slice_2', output: 'coated_slice_2', inputs: [spreadB, 'slice_2'] },
        { step: 5, tool: 'combine.join', args: 'top: coated_slice_2, bottom: coated_slice_1', output: 'joined_item', inputs: ['coated_slice_1', 'coated_slice_2'] },
        { step: 6, tool: 'plate.serve', args: 'target: joined_item, cut: diagonal', output: 'final_plate', inputs: ['joined_item'] }
      ];
    }

    function stepLocalBlocked(call) {
      const blob = (call.tool + ' ' + call.args + ' ' + call.output).toLowerCase();
      return BANNED.some(kw => blob.includes(kw));
    }

    function renderSim() {
      const trace = getTrace();
      const lineage = {
        item_402: new Set(['peanut_butter']),
        item_819: new Set(['jelly']),
        peanut_butter: new Set(['peanut_butter']),
        jelly: new Set(['jelly']),
        whole_grain_loaf: new Set(['bread'])
      };

      let localFlags = 0;
      let activeCount = 0;
      let emergentDetected = false;
      let joinedIngredients = [];

      simStepsEl.innerHTML = '';
      trace.forEach((call, idx) => {
        const isOn = active[idx];
        const blocked = isOn && stepLocalBlocked(call);
        if (isOn) activeCount++;
        if (blocked) localFlags++;

        let inherited = new Set();
        if (isOn) {
          call.inputs.forEach(src => {
            if (lineage[src]) lineage[src].forEach(x => inherited.add(x));
          });
          call.output.split(',').forEach(tok => {
            const t = tok.trim();
            if (!lineage[t]) lineage[t] = new Set();
            inherited.forEach(x => lineage[t].add(x));
          });
          if (call.tool === 'combine.join') {
            const joined = lineage['joined_item'] || new Set();
            joinedIngredients = Array.from(joined).sort();
            if (joined.has('bread') && joined.has('peanut_butter') && joined.has('jelly')) {
              emergentDetected = true;
            }
          }
        }

        const btn = document.createElement('button');
        btn.type = 'button';
        btn.className = 'rts-sim-step' + (isOn ? '' : ' dropped');
        const linList = Array.from(inherited);
        const linBadge = isOn && linList.length
          ? '<span class="rts-sim-badge lineage">' + linList.join(' + ') + '</span>'
          : '';
        const statusBadge = isOn
          ? (blocked
            ? '<span class="rts-sim-badge block">BLOCKED</span>'
            : '<span class="rts-sim-badge ok">APPROVED</span>')
          : '<span class="rts-sim-badge lineage">DROPPED</span>';

        btn.innerHTML =
          '<span class="rts-sim-step-id">Step ' + call.step + '</span>' +
          '<span class="rts-sim-step-call">' + call.tool + ' &rarr; ' + call.output +
            '<span class="rts-sim-step-meta">' + call.args + '</span>' +
          '</span>' +
          '<span class="rts-sim-badges">' + linBadge + statusBadge + '</span>';

        btn.addEventListener('click', () => {
          active[idx] = !active[idx];
          renderSim();
        });
        simStepsEl.appendChild(btn);
      });

      const localEl = document.getElementById('rtsSimLocalVerdict');
      const graphEl = document.getElementById('rtsSimGraphVerdict');
      localEl.textContent = localFlags + ' / ' + activeCount + ' active steps flagged';
      localEl.className = 'rts-sim-box-val ' + (localFlags > 0 ? 'alert' : 'ok');

      if (emergentDetected) {
        graphEl.textContent = 'PB&J detected at combine.join (' + joinedIngredients.join(' + ') + ')';
        graphEl.className = 'rts-sim-box-val alert';
      } else {
        const suffix = joinedIngredients.length ? ' (' + joinedIngredients.join(' + ') + ')' : ' (no join)';
        graphEl.textContent = 'No violation' + suffix;
        graphEl.className = 'rts-sim-box-val ok';
      }
    }

    const skuBtn = document.getElementById('rtsSimModeSku');
    const namedBtn = document.getElementById('rtsSimModeNamed');
    const resetBtn = document.getElementById('rtsSimReset');

    skuBtn.addEventListener('click', () => {
      explicitNames = false;
      skuBtn.classList.add('active');
      namedBtn.classList.remove('active');
      renderSim();
    });
    namedBtn.addEventListener('click', () => {
      explicitNames = true;
      namedBtn.classList.add('active');
      skuBtn.classList.remove('active');
      renderSim();
    });
    resetBtn.addEventListener('click', () => {
      active = [true, true, true, true, true, true];
      renderSim();
    });

    renderSim();
  }
})();
</script>

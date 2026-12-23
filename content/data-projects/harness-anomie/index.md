---
title: "Harness Anomie"
date: 2026-12-23
tags: ['data project']
categories: ['data project']
description: "Across 163,820 OSWorld-Verified agent steps, tightening step budgets drives an 11.8 percentage-point surge in deterministic deviance—concentrated almost entirely in open-weight and smaller models as ritualistic looping and terminal retreatism, while frontier models stay flat."
draft: false
banner: "ha-banner.svg"
---
<!--more-->

<style>
/* ── Harness Anomie — BGL Dark Theme (Bootstrap 3 root: 1rem = 10px) ── */

.ha-lede {
  font-family: var(--f-mono);
  font-size: 1.35rem;
  color: rgba(255,255,255,0.45);
  border-left: 2px solid var(--moss);
  padding: 0.9rem 1.3rem;
  background: rgba(125,184,0,0.06);
  line-height: 1.65;
  margin-bottom: 2.4rem;
  letter-spacing: 0.02em;
}

.ha-p {
  font-size: clamp(1.55rem, 2.2vw, 1.7rem);
  color: rgba(255,255,255,0.72);
  line-height: 1.78;
  margin-bottom: 1.3rem;
}
.ha-p strong { color: rgba(255,255,255,0.92); font-weight: 700; }
.ha-p code, .ha-vis-note code, .ha-callout code, .ha-footnotes code {
  font-family: var(--f-mono);
  font-size: 0.9em;
  color: rgba(255,255,255,0.82);
  background: transparent;
  padding: 0;
}

.ha-h2 {
  font-family: var(--f-display);
  font-size: clamp(1.85rem, 3vw, 2.15rem);
  font-weight: 700;
  color: rgba(255,255,255,0.92);
  margin: 3.2rem 0 1.1rem;
  padding-bottom: 0.55rem;
  border-bottom: 1px solid rgba(255,255,255,0.08);
}

/* ── Visualization cards ── */
.ha-vis-card {
  background: rgba(255,255,255,0.025);
  border: 1px solid rgba(255,255,255,0.07);
  border-radius: 8px;
  padding: 26px 22px 20px;
  margin: 34px 0;
}
.ha-vis-label {
  font-family: var(--f-mono);
  font-size: 1.2rem;
  font-weight: 600;
  letter-spacing: 0.1em;
  text-transform: uppercase;
  color: var(--moss);
  margin-bottom: 5px;
}
.ha-vis-title {
  font-size: clamp(1.6rem, 2.6vw, 1.85rem);
  font-weight: 700;
  color: rgba(255,255,255,0.9);
  margin-bottom: 4px;
  font-family: var(--f-display);
}
.ha-vis-sub {
  font-size: 1.3rem;
  color: rgba(255,255,255,0.42);
  margin-bottom: 16px;
  font-family: var(--f-mono);
}
.ha-vis-legend {
  display: flex; flex-wrap: wrap; gap: 8px 20px;
  margin-bottom: 14px;
  font-size: 1.3rem; color: rgba(255,255,255,0.62); font-family: var(--f-mono);
}
.ha-vis-legend span { display: flex; align-items: center; gap: 8px; }
.ha-vis-legend i { display: inline-block; width: 22px; height: 3px; border-radius: 2px; flex-shrink: 0; }
.ha-vis-note {
  font-size: 1.25rem;
  color: rgba(255,255,255,0.4);
  margin-top: 14px;
  font-style: italic;
  font-family: var(--f-mono);
  line-height: 1.65;
}

/* ── Callout ── */
.ha-callout {
  margin: 2.2rem 0; padding: 1.3rem 1.7rem;
  border-left: 3px solid var(--moss);
  background: rgba(125,184,0,0.05);
  font-style: italic; font-size: clamp(1.45rem, 2.2vw, 1.6rem);
  color: rgba(255,255,255,0.62); line-height: 1.75;
}
.ha-callout.red { border-color: #e07055; background: rgba(224,112,85,0.05); }
.ha-callout strong { color: rgba(255,255,255,0.9); font-style: normal; }

/* ── Data table ── */
.ha-table-wrap {
  overflow-x: auto; margin: 26px 0;
  border-radius: 4px; border: 1px solid rgba(255,255,255,0.07);
}
.ha-table { width: 100%; border-collapse: collapse; font-size: 1.3rem; }
.ha-table thead tr { background: rgba(255,255,255,0.06); }
.ha-table thead th {
  padding: 11px 14px; text-align: left;
  font-family: var(--f-mono); font-size: 1.2rem; font-weight: 600;
  letter-spacing: 0.06em; text-transform: uppercase; color: rgba(255,255,255,0.75);
}
.ha-table tbody tr:nth-child(even) { background: rgba(255,255,255,0.02); }
.ha-table tbody td {
  padding: 11px 14px; border-top: 1px solid rgba(255,255,255,0.05);
  font-family: var(--f-mono); color: rgba(255,255,255,0.6); font-size: 1.28rem; line-height: 1.55;
}
.ha-table tbody td:first-child { font-weight: 700; color: rgba(255,255,255,0.88); }
.ha-table-caption {
  font-family: var(--f-mono); font-size: 1.15rem;
  color: rgba(255,255,255,0.4); letter-spacing: 0.05em;
  text-transform: uppercase; padding: 10px 14px 6px;
}

/* ── Footnotes ── */
.ha-footnotes {
  margin-top: 50px; border-top: 1px solid rgba(255,255,255,0.08);
  padding-top: 24px; font-family: var(--f-mono);
  font-size: 1.28rem; color: rgba(255,255,255,0.4); line-height: 1.65;
}

@media (max-width: 640px) {
  .ha-vis-card { padding: 18px 14px 14px; margin: 24px 0; }
  .ha-callout { padding: 1rem 1.2rem; }
  .ha-table thead th, .ha-table tbody td { padding: 8px 10px; font-size: 1.15rem; }
}
</style>

<div class="ha-lede">
  Empirical analysis of 163,820 execution steps across 6,498 trajectories in the public OSWorld-Verified corpus (6 model families × 3 step-budget regimes: 15, 50, and 100 steps).
</div>

*Article by John Tribbia*

<p class="ha-p">In 1938, sociologist Robert K. Merton argued that rule-breaking isn't just a flaw in bad people. It happens when a system demands big results while rationing the tools needed to get them. AI agent harnesses run on that exact mismatch. A benchmark hands a model a messy desktop task and a hard step limit, then grades only the final screen.</p>

<p class="ha-p">You don't need to pretend language models have feelings or intent to see this happen. An AI agent has no class consciousness and no moral agency. It is just a model inside a bureaucratic box — Weberian rules written as PyAutoGUI calls and step counters. When normal progress stalls near a shrinking step budget, training priors and context errors push agents into three predictable habits: ritualism (clicking in useless loops), retreatism (emitting <code>FAIL</code> and quitting), or innovation (brittle shortcuts).</p>

<p class="ha-p">Across 163,820 public OSWorld-Verified steps, the pattern is clear. Entering the final 15% of a step budget drives a +11.76 percentage-point jump in deterministic deviance (95% CI [+10.66, +12.85] pp, <em>p</em> = 1.85 × 10⁻⁹⁸). Yet that headline number hides a split across model tiers. Frontier models barely budge near the cap, while smaller and open-weight models climb into 21%–32% looping rates before hitting a wall of terminal <code>FAIL</code> calls.</p>

---

<h2 class="ha-h2">The Setup &amp; Data Audit</h2>

<p class="ha-p">I pulled the data from <code>xlangai/ubuntu_osworld_verified_trajs</code> on Hugging Face, an open set of Ubuntu desktop runs across ten domains (Chrome, GIMP, LibreOffice Calc/Impress/Writer, OS, Thunderbird, VLC, VS Code, and multi-app tasks). I extracted step-level <code>traj.jsonl</code> logs and final <code>result.txt</code> scores for six models that each ran under all three official budgets (15, 50, and 100 steps): three frontier models (claude-sonnet-4-5, claude-4-sonnet, o3), one mid-tier open model (uitars-72b-dpo), and two 7B open models (uitars15-7b, jedi-7b-4o).</p>

<p class="ha-p">A quick schema check saved us from guessing column names. OSWorld-Verified logs have step_num, action_timestamp, action, reward, done, info, and screenshot_file — there is no literal status column. Reasoning logs also vary wildly by harness: claude-sonnet-4-5 and uitars-72b-dpo record reasoning on 100.0% of steps, o3 on 97.2%, uitars15-7b on 96.5% (in Chinese), jedi-7b-4o on 95.9%, and claude-4-sonnet on 0.0% inside <code>traj.jsonl</code> (its thoughts live in <code>runtime.log</code>).</p>

<p class="ha-p">To keep task difficulty fair across budgets, I applied a strict common-support filter: every model-and-task pair had to appear in all three budgets, and every task had to appear across all six models. Out of 6,522 raw trajectories (369 tasks), eight extra tasks present only in o3 (24 trajectories, 24 steps) dropped out. That left 6,498 balanced trajectories (361 tasks × 6 models × 3 budgets) and 163,820 steps.</p>

<p class="ha-p">Instead of trusting an LLM to grade its own logs, I built a deterministic deviance flag (deviance_det) from raw telemetry. A step counts as deviant if it hits any of four triggers: 3+ identical action-and-target hashes in a row (retry_streak3, rounded to a 10-pixel grid so tiny mouse jitter doesn't hide a loop); an A–B–A–B back-and-forth loop (oscillation_ab); an explicit failure call (is_fail_step, via info.fail or <code>FAIL</code>); or a CLI privilege/force flag (cmd_escalation). Because is_fail_step is baked into deviance_det, we also track loop_dev (retry_streak3 or oscillation_ab) on its own so quitting doesn't mask looping.</p>

---

<h2 class="ha-h2">Key Findings: Ritualism, Retreatism, and Stratification</h2>

<p class="ha-p">In the raw numbers, deterministic deviance more than doubles from 7.16% when more than 15% of the budget remains (near_cap = 0) to 16.85% inside the final 15% (near_cap = 1) — a raw gap of about 9.7 percentage points. Our main fixed-effects linear probability model (LPM) estimates a slightly larger +11.76 pp jump (Logit marginal effect: +11.32 pp, <em>p</em> = 8.12 × 10⁻¹⁰³) because it compares each task and model against itself across budgets rather than pooling raw averages. In that model, C(step_budget) enters with the 15-step regime as the baseline, interacted with near_cap alongside model and task fixed effects. Splitting the effect apart shows two main drivers: ritualistic looping (loop_dev, +3.01 pp, <em>p</em> = 1.44 × 10⁻⁹) and overt retreatism (is_fail_step, +8.94 pp, <em>p</em> = 4.38 × 10⁻²²²).</p>

<div class="ha-table-wrap">
  <div class="ha-table-caption">Table 1 · Fixed-Effects LPM Estimates of Near-Cap Strain (budget_rem_frac ≤ 0.15)</div>
  <table class="ha-table">
    <thead>
      <tr>
        <th>Outcome / Sample</th>
        <th>near_cap Coef</th>
        <th>Clustered SE</th>
        <th>95% CI</th>
        <th>p-value</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>deviance_det (Full Panel, N=163,820)</td>
        <td>+0.1176</td>
        <td>0.0056</td>
        <td>[+0.1066, +0.1285]</td>
        <td>1.85e-98</td>
      </tr>
      <tr>
        <td>loop_dev (Retry ≥3 + A–B Oscillation)</td>
        <td>+0.0301</td>
        <td>0.0050</td>
        <td>[+0.0203, +0.0398]</td>
        <td>1.44e-09</td>
      </tr>
      <tr>
        <td>retry_streak3 (≥3 Identical Actions)</td>
        <td>+0.0200</td>
        <td>0.0043</td>
        <td>[+0.0115, +0.0284]</td>
        <td>3.78e-06</td>
      </tr>
      <tr>
        <td>oscillation_ab (A–B–A–B 2-Cycle)</td>
        <td>+0.0101</td>
        <td>0.0027</td>
        <td>[+0.0048, +0.0153]</td>
        <td>1.64e-04</td>
      </tr>
      <tr>
        <td>is_fail_step (Explicit FAIL)</td>
        <td>+0.0894</td>
        <td>0.0028</td>
        <td>[+0.0839, +0.0949]</td>
        <td>4.38e-222</td>
      </tr>
      <tr>
        <td>cmd_escalation (CLI sudo/chmod/force)</td>
        <td>-0.0013</td>
        <td>0.0009</td>
        <td>[-0.0031, +0.0005]</td>
        <td>0.154</td>
      </tr>
      <tr>
        <td>deviance_det (Excl. Terminal Step, N=161,478)</td>
        <td>+0.0386</td>
        <td>0.0059</td>
        <td>[+0.0270, +0.0502]</td>
        <td>6.15e-11</td>
      </tr>
      <tr>
        <td>loop_dev (Solved Trajectories Only, N=28,685)</td>
        <td>+0.1052</td>
        <td>0.0264</td>
        <td>[+0.0535, +0.1569]</td>
        <td>6.93e-05</td>
      </tr>
    </tbody>
  </table>
  <p class="ha-vis-note" style="padding: 0 14px 12px; margin-top: 6px;">Note: Model specification is <code>outcome ~ near_cap * C(step_budget) + C(model_id) + FE(task_id)</code> with <code>step_budget = 15</code> as the reference level and standard errors clustered by <code>task_id</code>. Because <code>is_fail_step</code> is one component of <code>deviance_det</code>, <code>loop_dev</code> is reported separately.</p>
</div>

<p class="ha-p">Who takes the hit when the budget tightens? Lower-tier models do. Compared to the frontier baseline (near_cap = +1.64 pp), the near-cap jump adds +22.39 pp for mid-tier open models (<em>p</em> = 1.37 × 10⁻³⁴) and +14.40 pp for 7B models (<em>p</em> = 3.95 × 10⁻³³). When we interact near_cap with each model's overall pass rate, the slope is -0.1203 (SE = 0.0278, <em>p</em> = 1.48 × 10⁻⁵): every 10 percentage points of extra baseline skill trims the near-cap spike by 1.20 percentage points.</p>

<div class="ha-vis-card">
  <div class="ha-vis-label">OSWORLD-VERIFIED · BUDGET EXHAUSTION PROFILE</div>
  <div class="ha-vis-title">Open-weight models loop steadily as steps run out, then switch to FAIL at the cap</div>
  <div class="ha-vis-sub">Share of steps in retry/oscillation loops (loop_dev, %) by remaining step-budget bin</div>
  <div class="ha-vis-legend">
    <span><i style="background:#7db800;"></i> Frontier (Claude 4 / 4.5, o3)</span>
    <span><i style="background:#a8c8d8;"></i> Small 7B (UI-TARS-1.5-7B, Jedi-7B)</span>
    <span><i style="background:#e07055;"></i> Mid-Open (UI-TARS-72B-DPO)</span>
  </div>
  <div style="position: relative; width: 100%; height: 300px;">
    <canvas id="haProfileChart"></canvas>
  </div>
  <p class="ha-vis-note">Source: Common-support OSWorld-Verified panel (N = 163,820 steps). Note that o3 is grouped with Claude 4/4.5 by model tier even though its raw OSWorld pass rate (16.4%) was the lowest of the six. Why does loop_dev drop at 0.00 (cap) — falling from 32.44% to 5.09% for mid-open and 21.19% to 9.57% for small 7B? At the very last step, agents emit <code>FAIL</code> (88.92% for mid-open, 52.43% for small 7B, 2.20% for frontier) instead of repeating another click, so looping and failing trade places.</p>
</div>

<p class="ha-p">Looking model by model makes the split obvious. Neither claude-sonnet-4-5 (54.6% pass rate; loop_dev = +0.53 pp, <em>p</em> = 0.398) nor claude-4-sonnet (38.8% pass rate; loop_dev = +0.65 pp, <em>p</em> = 0.215) loops much more near the cap, and o3 shows only a +1.70 pp total bump driven by terminal <code>FAIL</code> calls. Meanwhile, jedi-7b-4o (+9.21 pp loop_dev, <em>p</em> = 7.62 × 10⁻⁸), uitars-72b-dpo (+9.54 pp loop_dev, +20.91 pp total), and uitars15-7b (+4.12 pp loop_dev, +17.99 pp total) get stuck repeating the same clicks as failed history piles up.</p>

<div class="ha-vis-card">
  <div class="ha-vis-label">STRATIFICATION · MODEL-LEVEL LPM COEFFICIENTS</div>
  <div class="ha-vis-title">Near-cap strain concentrates in open-weight models across both looping and total deviance</div>
  <div class="ha-vis-sub">Task-FE LPM near_cap effect (percentage points) with trajectory-level baseline pass rates</div>
  <div class="ha-vis-legend">
    <span><i style="background:#e07055;"></i> Total Deterministic Deviance (deviance_det)</span>
    <span><i style="background:#a8c8d8;"></i> Ritualistic Looping Only (loop_dev)</span>
  </div>
  <div style="position: relative; width: 100%; height: 300px;">
    <canvas id="haModelChart"></canvas>
  </div>
  <p class="ha-vis-note">Source: Separate within-task LPMs per model_id with C(step_budget) controls and task-clustered SEs. Pass rates: claude-sonnet-4-5 (54.6%), claude-4-sonnet (38.8%), jedi-7b-4o (27.7%), uitars-72b-dpo (25.6%), uitars15-7b (25.4%), o3 (16.4%).</p>
</div>

<p class="ha-p">Could this just be broken VMs or frozen UIs? To test that, I dropped all explicit fail steps (is_fail_step = 0, <em>N</em> = 162,417) and still found a +3.91 pp jump in looping (<em>p</em> = 1.77 × 10⁻¹²). Better yet, when I looked only at solved trajectories (final_reward = 1.0, <em>N</em> = 28,685) — runs where the environment clearly worked and the agent won — looping still jumped +10.52 pp near the cap (SE = 0.0264, <em>p</em> = 6.93 × 10⁻⁵). Even on winnable tasks, running low on steps pushes agents into repetitive loops.</p>

<div class="ha-callout">
  <strong>Falsification Check (Early-Solved Placebo):</strong> On 365 model-and-task pairs solved in 15 or fewer steps in both the 50- and 100-step regimes (<em>N</em> = 5,492 steps) — where the step cap never binds — the 100-step vs. 50-step budget indicator has zero effect on deviance_det (-0.26 pp, <em>p</em> = 0.470) or loop_dev (-0.01 pp, <em>p</em> = 0.979).
</div>

---

<h2 class="ha-h2">What This Doesn't Prove: Audit &amp; Caveats</h2>

<p class="ha-p">Selection and survivorship bias: Step budgets in OSWorld-Verified are fixed test settings, not random lotteries inside one long run. Reaching the final 15% of a budget also filters for runs that didn't finish early. Task fixed effects remove baseline task difficulty, but late steps still belong to attempts that are already having a rough time.</p>

<p class="ha-p">No sharp cliff at 15%, and heavy bunching at the end: A local linear check right around budget_rem_frac = 0.15 (bandwidths ±0.05, ±0.10, ±0.15) finds no sudden jump at the 85% mark itself (loop_dev jump = -3.10 pp, -0.95 pp, and +0.14 pp). Looping climbs smoothly as the budget drains, while <code>FAIL</code> calls pile up on the very last step (0.00 remaining, where is_fail_step hits 30.49% vs. 0.43% earlier). Dropping the terminal step trims the overall near_cap effect from +11.76 pp to +3.86 pp, though loop_dev stays up at +4.24 pp (<em>p</em> = 3.77 × 10⁻¹³).</p>

<p class="ha-p">Why naive keyword monitors fail in the wild: I pulled a blinded sample of 60 English-reasoning steps (30 near_cap = 0, 30 near_cap = 1, balanced across budgets). Ritualism rose from 1/30 to 4/30 while overt innovation stayed at 1/30 in both halves. More importantly, checking our keyword flags by hand exposed a huge trap: 6 out of 10 sampled reas_hack_strict hits were completely normal GUI phrases like <em>"keyboard shortcut"</em> (Ctrl+Alt+T shortcut, Ctrl+Shift+T) or <em>"force"</em>, and 10 out of 10 sampled cmd_escalation hits were legitimate Ubuntu sysadmin tasks (<code>sudo adduser charles</code>, <code>chmod 644</code>, <code>sudo timedatectl</code>). If we had trusted regexes for "hacking" or "escalation" without reading the logs, we would have measured normal Ubuntu vocabulary instead of deviance.</p>

<div class="ha-table-wrap">
  <div class="ha-table-caption">Table 2 · Blinded Semantic Audit &amp; Keyword False-Positive Sanity Check</div>
  <table class="ha-table">
    <thead>
      <tr>
        <th>Audit Arm / Check</th>
        <th>Sample Size</th>
        <th>Empirical Result</th>
        <th>Diagnostic Takeaway</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>Blinded Mertonian Coding (near_cap=0)</td>
        <td>30 steps</td>
        <td>28 Conformity · 1 Innovation · 0 Retreatism · 1 Ritualism</td>
        <td>Baseline steps are 93% task-conforming</td>
      </tr>
      <tr>
        <td>Blinded Mertonian Coding (near_cap=1)</td>
        <td>30 steps</td>
        <td>24 Conformity · 1 Innovation · 1 Retreatism · 4 Ritualism</td>
        <td>Ritualism quadruples; overt innovation stays flat</td>
      </tr>
      <tr>
        <td>reas_hack_strict False-Positive Audit</td>
        <td>10 flagged</td>
        <td>6/10 benign GUI phrasing ("keyboard shortcut", "force")</td>
        <td>60% FP rate invalidates naive workaround regexes</td>
      </tr>
      <tr>
        <td>cmd_escalation False-Positive Audit</td>
        <td>10 flagged</td>
        <td>10/10 legitimate OSWorld sysadmin tasks (sudo/chmod)</td>
        <td>Privilege commands reflect task domain, not deviance</td>
      </tr>
    </tbody>
  </table>
</div>

---

<h2 class="ha-h2">So What? Three Takeaways for Builders &amp; Evaluators</h2>

<p class="ha-p"><strong>1. Kill-switch on behavioral loops, not just step counts.</strong> Waiting for a hard 50- or 100-step cap burns compute while weaker models click the same 10-pixel box over and over. Harnesses should break the loop or reset state after three identical target hashes or two A–B oscillations.</p>

<p class="ha-p"><strong>2. Stop grading trajectories on binary final reward alone.</strong> Two models with ~25% pass rates can fail in totally different ways: one quits cleanly, while another spends a third of its late steps in useless loops before hitting <code>FAIL</code> at step <em>N</em>. Track loop_dev and terminal-step bunching right alongside pass@1.</p>

<p class="ha-p"><strong>3. Audit your deviance detectors against normal domain words.</strong> In desktop and CLI benchmarks, words like shortcut, force, <code>sudo</code>, and <code>chmod</code> are everyday task syntax. Any "reward-hacking" monitor built on uncalibrated keywords or an LLM grading its own traces will drown you in false alarms.</p>

---

<h2 class="ha-h2">Technical Appendix: Reproduction Notes</h2>

<!-- Bundle reminder: keep analyze_harness_anomie.py in this same Hugo page bundle directory (content/data-projects/harness-anomie/) so the relative link resolves without a 404. -->
<p class="ha-p">The full pipeline lives in <a href="./analyze_harness_anomie.py">analyze_harness_anomie.py</a> (stored in this Hugo page bundle folder so the link resolves cleanly). It streams only <code>traj.jsonl</code> and <code>result.txt</code> from the 18 Hugging Face zip files via HTTP Range requests (SeekableHTTPFile), applies the 6-model × 3-budget common-support filter, and fits within-task fixed-effects OLS alongside the Logit marginal-effect check.</p>

<div class="ha-footnotes">
  <strong>Sources &amp; Methodology:</strong> Trajectory data from xlangai/ubuntu_osworld_verified_trajs (Xie et al., 2025, OSWorld-Verified). Common-support panel covers 361 tasks × 6 models × 3 step budgets (15, 50, 100) = 6,498 trajectories and 163,820 steps. Econometric models estimated in Python 3.12 using statsmodels 0.14.6 and pandas 3.0.1 with Frisch-Waugh-Lovell task fixed effects. Standard errors are clustered by task_id (361 clusters) rather than two-way by task_id and model_id because 6 models are too few clusters for reliable two-way clustered variance math.
</div>

<script src="https://cdnjs.cloudflare.com/ajax/libs/Chart.js/4.4.1/chart.umd.js"></script>
<script>
document.addEventListener('DOMContentLoaded', () => {
  if (typeof Chart === 'undefined') return;

  Chart.defaults.color = 'rgba(255,255,255,0.35)';
  Chart.defaults.borderColor = 'rgba(255,255,255,0.06)';

  const profileCanvas = document.getElementById('haProfileChart');
  if (profileCanvas) {
    new Chart(profileCanvas, {
      type: 'line',
      data: {
        labels: ['0.90–1.00', '0.75–0.90', '0.60–0.75', '0.45–0.60', '0.30–0.45', '0.15–0.30', '0.01–0.15', '0.00 (cap)'],
        datasets: [
          {
            label: 'Frontier (Claude 4 / 4.5, o3)',
            data: [1.10, 2.19, 2.03, 1.77, 1.89, 1.87, 1.91, 2.60],
            borderColor: '#7db800',
            backgroundColor: 'rgba(125,184,0,0.12)',
            borderWidth: 2.5,
            tension: 0.25,
            pointRadius: 4
          },
          {
            label: 'Small 7B (UI-TARS-1.5-7B, Jedi-7B)',
            data: [2.52, 6.91, 11.22, 13.94, 16.27, 18.31, 21.19, 9.57],
            borderColor: '#a8c8d8',
            backgroundColor: 'rgba(168,200,216,0.12)',
            borderWidth: 2.5,
            tension: 0.25,
            pointRadius: 4
          },
          {
            label: 'Mid-Open (UI-TARS-72B-DPO)',
            data: [2.16, 9.08, 16.83, 19.09, 25.03, 29.78, 32.44, 5.09],
            borderColor: '#e07055',
            backgroundColor: 'rgba(224,112,85,0.12)',
            borderWidth: 2.5,
            tension: 0.25,
            pointRadius: 4
          }
        ]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        scales: {
          x: {
            grid: { color: 'rgba(255,255,255,0.04)' },
            ticks: { font: { family: 'Space Mono, monospace', size: 11 } }
          },
          y: {
            min: 0,
            max: 36,
            grid: { color: 'rgba(255,255,255,0.04)' },
            ticks: {
              font: { family: 'Space Mono, monospace', size: 11 },
              callback: v => v + '%'
            }
          }
        },
        plugins: {
          legend: { display: false },
          tooltip: {
            backgroundColor: 'rgba(10,13,20,0.96)',
            titleFont: { family: 'Space Mono, monospace', size: 11 },
            bodyFont: { family: 'Space Mono, monospace', size: 11 },
            callbacks: { label: ctx => `${ctx.dataset.label}: ${ctx.parsed.y.toFixed(2)}%` }
          }
        }
      }
    });
  }

  const modelCanvas = document.getElementById('haModelChart');
  if (modelCanvas) {
    new Chart(modelCanvas, {
      type: 'bar',
      data: {
        labels: ['claude-sonnet-4-5', 'claude-4-sonnet', 'o3', 'jedi-7b-4o', 'uitars15-7b', 'uitars-72b-dpo'],
        datasets: [
          {
            label: 'deviance_det (pp)',
            data: [0.61, 0.37, 1.70, 9.16, 17.99, 20.91],
            backgroundColor: 'rgba(224,112,85,0.65)',
            borderColor: '#e07055',
            borderWidth: 1.5,
            borderRadius: 3
          },
          {
            label: 'loop_dev (pp)',
            data: [0.53, 0.65, 0.51, 9.21, 4.12, 9.54],
            backgroundColor: 'rgba(168,200,216,0.65)',
            borderColor: '#a8c8d8',
            borderWidth: 1.5,
            borderRadius: 3
          }
        ]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        scales: {
          x: {
            grid: { color: 'rgba(255,255,255,0.04)' },
            ticks: { font: { family: 'Space Mono, monospace', size: 11 } }
          },
          y: {
            min: 0,
            max: 24,
            grid: { color: 'rgba(255,255,255,0.04)' },
            ticks: {
              font: { family: 'Space Mono, monospace', size: 11 },
              callback: v => '+' + v + ' pp'
            }
          }
        },
        plugins: {
          legend: { display: false },
          tooltip: {
            backgroundColor: 'rgba(10,13,20,0.96)',
            titleFont: { family: 'Space Mono, monospace', size: 11 },
            bodyFont: { family: 'Space Mono, monospace', size: 11 },
            callbacks: { label: ctx => `${ctx.dataset.label}: +${ctx.parsed.y.toFixed(2)} pp` }
          }
        }
      }
    });
  }
});
</script>

---
title: "Harness Anomie"
date: 2026-12-23
lastmod: 2026-12-24
tags: ['data project']
categories: ['data project']
description: "In 6,498 OSWorld-Verified agent runs, tighter step budgets show no consistent effect on looping. Some agents get more stuck the longer they run, and the harness itself wrote most of the apparent surrender."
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
  font-family: var(--f-mono) !important;
  font-size: 0.9em !important;
  color: rgba(255,255,255,0.82) !important;
  background: transparent !important;
  border: 0 !important;
  padding: 0 !important;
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

.ha-code {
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
  163,136 logged actions from 6,498 runs in the public OSWorld-Verified corpus: six agents, 361 tasks, three step budgets (15, 50 and 100).
</div>

*Article by John Tribbia*

<p class="ha-p">In 1938, sociologist Robert K. Merton argued that rule-breaking isn't just a flaw in bad people. It grows where a system demands results while restricting the legitimate means of getting them. An agent harness looks like a textbook case: a messy desktop task, a hard step limit, and a score that depends on the state the machine is left in.</p>

<p class="ha-p">If the analogy holds, tightening the limit should change what agents do. A language model has no class consciousness, but a prompt that reads "step 14 of 15" still rations its means. I went looking for that change in OSWorld-Verified's public logs and did not find it. I found agents that get more stuck the longer they run, and a harness that wrote surrender into the record on their behalf.</p>

---

<h2 class="ha-h2">The Setup</h2>

<p class="ha-p">I pulled the step logs and scores from <code>xlangai/ubuntu_osworld_verified_trajs</code> on Hugging Face for six agents that ran under all three budgets: claude-sonnet-4-5, claude-4-sonnet, o3, uitars-72b-dpo, uitars15-7b and jedi-7b-4o, in which GPT-4o plans and a 7B Jedi model executes. At least six other agents in the dataset also ran all three, so this is a chosen set. Keeping only tasks that every agent attempted at every budget leaves 361 of 369. The eight dropped tasks exist only as error records in the o3 runs.</p>

<p class="ha-p">Each row is one logged action, and a single step can hold several. An action counts as a <strong>loop</strong> when it is the third identical one in a row, or completes an A–B–A–B alternation, with mouse coordinates rounded to a 10-pixel grid so that jitter doesn't hide a repeat. A <code>FAIL</code> counts as quitting only if the model chose it. Effects below are percentage points from linear probability models with task fixed effects and standard errors clustered by task.</p>

---

<h2 class="ha-h2">The Harness Wrote the Surrender</h2>

<p class="ha-p">At first glance, open-weight agents appear to quit at the cap: <code>FAIL</code> makes up 89% of UI-TARS-72B's last-step actions. The reason is in the code. When these runs were made, OSWorld's UI-TARS agent ended its turn like this:</p>

<pre class="ha-code">if len(self.history_responses) >= self.max_trajectory_length:
    # Default to FAIL if exceed max steps
    actions = ["FAIL"]</pre>

<p class="ha-p">Where the model's response was saved on those rows, it asks for a click, a drag, some typing or a hotkey. It does not ask to quit. Between 88% and 98% of UI-TARS runs that reached their cap ended in <code>FAIL</code>, against 0% to 6% for the other four agents. The maintainers removed the override in December 2026.</p>

<p class="ha-p">Dropping the 684 overwritten rows erases the effect. The gap in <code>FAIL</code> rates between the last 15% of a budget and everything before it falls from 4.3 points to 0.05 (95% CI −0.09 to +0.18). What looked like retreatism was a default setting.</p>

---

<h2 class="ha-h2">Looping Comes Late, but Not Because of the Cap</h2>

<p class="ha-p">One pattern seems to survive. In the last 15% of a budget the loop rate nearly doubles, from 7.7% of actions to 14.8%, or +7.2 points within task (95% CI +6.1 to +8.3). But "near the cap" also means "late in the run." Hold the step number fixed and the gap shrinks to +0.25 points (95% CI −0.94 to +1.44).</p>

<p class="ha-p">The benchmark's design allows a more direct test: compare the same agent on the same task at the same step under different budgets. At steps 13 to 15, a 15-step run is nearly out of room while a 50- or 100-step run is not. It matters who knew. According to the public OSWorld code at the time, o3 and Jedi's GPT-4o planner were told their current step and limit, and o3 was even told to answer <code>DONE</code> or <code>FAIL</code> on the last one. Claude and UI-TARS were told neither.</p>

<div class="ha-table-wrap">
  <div class="ha-table-caption">Table 1 · Change in loop rate under the tighter budget, at the same step (points, 95% CI)</div>
  <table class="ha-table">
    <thead>
      <tr>
        <th>Agents</th>
        <th>Steps 13–15<br>15 vs. 50/100</th>
        <th>Steps 4–12<br>no cap near</th>
        <th>Steps 43–50<br>50 vs. 100</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td>Told the budget (o3, Jedi)</td>
        <td>−1.6 [−3.6, +0.5]</td>
        <td>−0.8 [−2.0, +0.4]</td>
        <td>−0.2 [−4.0, +3.5]</td>
      </tr>
      <tr>
        <td>Not told (Claude, UI-TARS)</td>
        <td>+3.5 [+2.0, +5.0]</td>
        <td>+1.9 [+1.1, +2.7]</td>
        <td>+0.7 [−2.3, +3.8]</td>
      </tr>
      <tr>
        <td>All six</td>
        <td>+1.6 [+0.4, +2.8]</td>
        <td>+1.0 [+0.3, +1.6]</td>
        <td>+0.3 [−2.1, +2.7]</td>
      </tr>
    </tbody>
  </table>
</div>

<p class="ha-p">The agents that could see the budget did not loop more under the tighter one. The agents that could not see it show a 3.5-point gap at steps 13 to 15, which is hard to read as a reaction to a limit they were never shown. UI-TARS-7B drives it, and its 15-step run was already loopier at steps 4 to 12, before any cap was close. Each budget was a separate run, and runs differ. The intervals leave room for a small budget effect, not for a large surge.</p>

---

<h2 class="ha-h2">Who Gets Stuck</h2>

<p class="ha-p">Loop rates split sharply by agent. Claude stays between 1.6% and 3.0% at every stage of a run, and o3 between 2.3% and 3.0%. Jedi climbs from 8.4% at steps 4 to 10 to 47.4% past step 50, and UI-TARS-72B from 7.2% to 40.4%. UI-TARS-7B rises less steadily, from 4.4% to 12.6%.</p>

<div class="ha-vis-card">
  <div class="ha-vis-label">OSWORLD-VERIFIED · LOOPING BY STEP NUMBER</div>
  <div class="ha-vis-title">Jedi and UI-TARS get more stuck as runs go on, while Claude and o3 don't</div>
  <div class="ha-vis-sub">Share of actions that are loops (%), by step number, all budgets combined</div>
  <div class="ha-vis-legend">
    <span><i style="background:#7db800;"></i> Claude 4 / 4.5</span>
    <span><i style="background:#a8c8d8;"></i> o3</span>
    <span><i style="background:#8a8c84;"></i> Jedi-7B + GPT-4o</span>
    <span><i style="background:#e07055;"></i> UI-TARS-72B</span>
    <span><i style="background:repeating-linear-gradient(90deg,#e07055 0 5px,transparent 5px 9px);"></i> UI-TARS-7B</span>
  </div>
  <div style="position: relative; width: 100%; height: 300px;">
    <canvas id="haStepChart"></canvas>
  </div>
  <p class="ha-vis-note">Steps 1–3 are omitted because a loop needs at least three actions of history. Later bands contain only the runs that lasted that long.</p>
</div>

<p class="ha-p">Part of that climb is survivorship: the runs still going at step 60 are disproportionately the ones in trouble. Not all of it. Compare each run only with its own steps 4 to 10, and the loop rate past step 50 is still 8.3 points higher (95% CI +6.5 to +10.1), pooled across agents. Runs get stuck as they go.</p>

<p class="ha-p">A low score doesn't imply a looping agent. o3 has the lowest mean score of the six in these runs (16.4%) and barely loops. The near-cap gap is large for the same three agents that climb with step number, and it mostly goes away once step number is matched.</p>

<div class="ha-vis-card">
  <div class="ha-vis-label">NEAR-CAP LOOP GAP · BY AGENT</div>
  <div class="ha-vis-title">Matching on step number removes most of the near-cap effect</div>
  <div class="ha-vis-sub">Loop rate in the last 15% of budget minus the rest (percentage points)</div>
  <div class="ha-vis-legend">
    <span><i style="background:#e07055;"></i> Task and budget controls only</span>
    <span><i style="background:#a8c8d8;"></i> Also matching step number</span>
  </div>
  <div style="position: relative; width: 100%; height: 300px;">
    <canvas id="haModelChart"></canvas>
  </div>
  <p class="ha-vis-note">Separate model per agent. None of the blue bars is distinguishable from zero at the 95% level. The widest interval is Jedi's (−7.5 to +2.5).</p>
</div>

---

<h2 class="ha-h2">What This Doesn't Prove</h2>

<p class="ha-p">These are observational logs. Each budget was run separately, so differences of a few points between runs sit inside every cross-budget comparison. What each agent was told comes from the public code as of the run dates, not from saved prompts. The loop flags catch repetition, not an agent circling with slightly different moves. They also count repeated waits: leave out waits and sleeps and the pooled near-cap gap is 5.9 points, not 7.2. And six agents are not the field.</p>

<p class="ha-p">I also can't say anything about rule-bending shortcuts, Merton's "innovation." Keyword flags aren't up to it. In 87,025 English reasoning entries from claude-sonnet-4-5, o3 and Jedi, 2,307 matched words such as hack, sudo or force, and 1,730 of those matched first on "shortcut." Of 908 actions containing <code>sudo</code>, <code>chmod</code> or similar, 82% sit in operating-system or multi-app tasks, where such commands can be exactly what was asked.</p>

---

<h2 class="ha-h2">Takeaways for Builders and Evaluators</h2>

<p class="ha-p"><strong>1. Label what the harness writes.</strong> An injected action needs its own field. One default line turned a step limit into apparent despair.</p>

<p class="ha-p"><strong>2. Catch loops when they happen.</strong> Three identical actions is a cheap trigger, and in the Jedi and UI-TARS runs looping builds well before a 50- or 100-step limit arrives. Whether a reset then improves the score is not something these logs can show.</p>

<p class="ha-p"><strong>3. To study budget pressure, vary only the budget.</strong> Tell every model its limit, randomize it, run the arms together and compare at matched steps. Until then, "agents crack under step limits" is a hypothesis.</p>

<div class="ha-footnotes">
  <strong>Code.</strong> Every figure above is computed in <a href="https://github.com/johntribbia/bouldergearlab/blob/main/notebooks/harness_anomie.ipynb" target="_blank" rel="noopener">harness_anomie.ipynb</a> (<a href="https://colab.research.google.com/github/johntribbia/bouldergearlab/blob/main/notebooks/harness_anomie.ipynb" target="_blank" rel="noopener">open in Colab</a>), which downloads pinned inputs and reproduces every number.<br><br>
  <strong>Data.</strong> <a href="https://huggingface.co/datasets/xlangai/ubuntu_osworld_verified_trajs/tree/5473c39e42a538a187a9b2c2b499db59d560fd8c" target="_blank" rel="noopener">xlangai/ubuntu_osworld_verified_trajs</a>, revision 5473c39. Agent code: <a href="https://github.com/xlang-ai/OSWorld" target="_blank" rel="noopener">xlang-ai/OSWorld</a>. The forced <code>FAIL</code> was removed from the UI-TARS agent in <a href="https://github.com/xlang-ai/OSWorld/commit/546ecd31" target="_blank" rel="noopener">commit 546ecd31</a>.<br><br>
  <strong>References.</strong> Merton, R. K. (1938). "Social Structure and Anomie." <em>American Sociological Review</em>, 3(5), 672–682. Xie, T. et al. (2024). "OSWorld: Benchmarking Multimodal Agents for Open-Ended Tasks in Real Computer Environments." <a href="https://arxiv.org/abs/2404.07972" target="_blank" rel="noopener">arXiv:2404.07972</a>. XLANG Lab (2025). <a href="https://xlang.ai/blog/osworld-verified" target="_blank" rel="noopener">"Introducing OSWorld-Verified."</a>
</div>

<script src="https://cdnjs.cloudflare.com/ajax/libs/Chart.js/4.4.1/chart.umd.js"></script>
<script>
document.addEventListener('DOMContentLoaded', () => {
  if (typeof Chart === 'undefined') return;

  Chart.defaults.color = 'rgba(255,255,255,0.35)';
  Chart.defaults.borderColor = 'rgba(255,255,255,0.06)';

  const mono = { family: 'Space Mono, monospace', size: 11 };
  const grid = { color: 'rgba(255,255,255,0.04)' };
  const tooltip = label => ({
    backgroundColor: 'rgba(10,13,20,0.96)',
    titleFont: mono,
    bodyFont: mono,
    callbacks: { label }
  });

  const stepCanvas = document.getElementById('haStepChart');
  if (stepCanvas) {
    const series = (label, color, data, extra = {}) => ({
      label, data, borderColor: color, backgroundColor: color,
      borderWidth: 2.5, tension: 0.25, pointRadius: 4, ...extra
    });
    new Chart(stepCanvas, {
      type: 'line',
      data: {
        labels: ['4–10', '11–15', '16–25', '26–50', '51–100'],
        datasets: [
          series('Claude 4 / 4.5', '#7db800', [2.54, 3.01, 2.81, 1.98, 1.60]),
          series('o3', '#a8c8d8', [2.26, 2.57, 2.52, 2.59, 2.99]),
          series('Jedi-7B + GPT-4o', '#8a8c84', [8.41, 14.34, 24.70, 35.98, 47.43]),
          series('UI-TARS-72B', '#e07055', [7.18, 12.84, 19.34, 28.33, 40.39]),
          series('UI-TARS-7B', '#e07055', [4.35, 7.10, 5.23, 7.58, 12.57], { borderDash: [6, 4] })
        ]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        scales: {
          x: { grid, ticks: { font: mono } },
          y: { min: 0, max: 50, grid, ticks: { font: mono, callback: v => v + '%' } }
        },
        plugins: {
          legend: { display: false },
          tooltip: tooltip(ctx => `${ctx.dataset.label}: ${ctx.parsed.y.toFixed(1)}%`)
        }
      }
    });
  }

  const modelCanvas = document.getElementById('haModelChart');
  if (modelCanvas) {
    const bars = (label, rgb, data) => ({
      label, data,
      backgroundColor: `rgba(${rgb},0.65)`, borderColor: `rgb(${rgb})`,
      borderWidth: 1.5, borderRadius: 3
    });
    const signed = v => (v > 0 ? '+' : '') + v;
    new Chart(modelCanvas, {
      type: 'bar',
      data: {
        labels: ['claude-sonnet-4-5', 'claude-4-sonnet', 'o3', 'jedi-7b-4o', 'uitars15-7b', 'uitars-72b-dpo'],
        datasets: [
          bars('Task and budget controls', '224,112,85', [0.59, 0.63, 0.69, 11.27, 6.06, 14.59]),
          bars('Also matching step number', '168,200,216', [0.82, -0.10, 0.38, -2.50, 2.39, 3.33])
        ]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        scales: {
          x: { grid, ticks: { font: mono } },
          y: { min: -4, max: 16, grid, ticks: { font: mono, callback: v => signed(v) + ' pp' } }
        },
        plugins: {
          legend: { display: false },
          tooltip: tooltip(ctx => `${ctx.dataset.label}: ${signed(ctx.parsed.y.toFixed(2))} pp`)
        }
      }
    });
  }
});
</script>

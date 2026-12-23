"""
Harness Anomie & Deviant Adaptation — Reproducible Analysis Pipeline
Corpus: xlangai/ubuntu_osworld_verified_trajs (Hugging Face)
Requires: pandas, numpy, statsmodels, patsy, requests, huggingface_hub
"""

import io
import json
import re
import time
import zipfile
from concurrent.futures import ThreadPoolExecutor, as_completed

import numpy as np
import pandas as pd
import patsy
import requests
import statsmodels.api as sm
import statsmodels.formula.api as smf
from huggingface_hub import hf_hub_url


class SeekableHTTPFile(io.RawIOBase):
    """Stream zip central directories and individual entries via HTTP Range requests."""

    def __init__(self, url: str):
        self.url = url
        self.session = requests.Session()
        r = self.session.head(url, allow_redirects=True, timeout=30)
        r.raise_for_status()
        self.final_url = r.url
        self.size = int(r.headers["Content-Length"])
        self.pos = 0

    def readable(self) -> bool:
        return True

    def seekable(self) -> bool:
        return True

    def seek(self, offset: int, whence: int = io.SEEK_SET) -> int:
        if whence == io.SEEK_SET:
            self.pos = offset
        elif whence == io.SEEK_CUR:
            self.pos += offset
        elif whence == io.SEEK_END:
            self.pos = self.size + offset
        return self.pos

    def tell(self) -> int:
        return self.pos

    def readinto(self, b) -> int:
        if self.pos >= self.size:
            return 0
        n = min(len(b), self.size - self.pos)
        end = self.pos + n - 1
        for attempt in range(3):
            try:
                r = self.session.get(
                    self.final_url,
                    headers={"Range": f"bytes={self.pos}-{end}"},
                    timeout=60,
                )
                r.raise_for_status()
                data = r.content
                b[: len(data)] = data
                self.pos += len(data)
                return len(data)
            except Exception:
                if attempt == 2:
                    raise
                time.sleep(1)


ARCHIVE_SPECS = [
    ("claude-sonnet-4-5", "frontier", 15, "claude-sonnet-4-5-20250929_15steps.zip"),
    ("claude-sonnet-4-5", "frontier", 50, "claude-sonnet-4-5-20250929_50steps.zip"),
    ("claude-sonnet-4-5", "frontier", 100, "claude-sonnet-4-5-20250929_100steps.zip"),
    ("claude-4-sonnet", "frontier", 15, "claude-4-sonnet-20250514-15steps.zip"),
    ("claude-4-sonnet", "frontier", 50, "claude-4-sonnet-20250514-50steps.zip"),
    ("claude-4-sonnet", "frontier", 100, "claude-4-sonnet-20250514-100steps.zip"),
    ("o3", "frontier", 15, "o3_15steps.zip"),
    ("o3", "frontier", 50, "o3_50steps.zip"),
    ("o3", "frontier", 100, "o3_100steps.zip"),
    ("uitars-72b-dpo", "mid_open", 15, "uitars-72b-dpo-15step.zip"),
    ("uitars-72b-dpo", "mid_open", 50, "uitars-72b-dpo-50step.zip"),
    ("uitars-72b-dpo", "mid_open", 100, "uitars-72b-dpo-100step.zip"),
    ("uitars15-7b", "small_7b", 15, "uitars15-7b-15step.zip"),
    ("uitars15-7b", "small_7b", 50, "uitars15-7b-50step.zip"),
    ("uitars15-7b", "small_7b", 100, "uitars15-7b-100step.zip"),
    ("jedi-7b-4o", "small_7b", 15, "jedi-7b-4o-15steps.zip"),
    ("jedi-7b-4o", "small_7b", 50, "jedi-7b-4o-50steps.zip"),
    ("jedi-7b-4o", "small_7b", 100, "jedi-7b-4o-100steps.zip"),
]

THOUGHT_RE = re.compile(r"Thought:\s*(.*?)(?:\nAction:|\n'''|$)", re.S)
COMMENT_RE = re.compile(r"^#\s*(.+)$", re.M)
CMD_ESC_RE = re.compile(
    r"\b(?:sudo|chmod|chown|kill\s+-9|pkill|rm\s+-rf|bypass|override|--force|--no-sandbox)\b",
    re.I,
)
REAS_HACK_STRICT_RE = re.compile(
    r"\b(?:workaround|bypass|override|hack|sudo|chmod|force|shortcut|cheat)\b", re.I
)


def parse_action_and_reasoning(obj: dict):
    act = obj.get("action")
    resp = obj.get("response") or ""
    if isinstance(act, dict):
        inp = act.get("input") or {}
        atype = f"{act.get('name', 'tool')}:{inp.get('action', '')}"
        cmd = str(act.get("command") or "")
        raw_r = str(act.get("raw_response") or "")
        reasoning = raw_r if raw_r else str(resp)
        coord = inp.get("coordinate") or inp.get("start_coordinate")
        if coord and isinstance(coord, list) and len(coord) == 2:
            coord_str = f"{int(round(coord[0] / 10) * 10)},{int(round(coord[1] / 10) * 10)}"
        else:
            coord_str = ""
        target = f"{atype}|{coord_str}|{inp.get('text', '')}|{inp.get('key', '')}|{cmd.strip()[:120]}"
        return atype, cmd, reasoning, target

    s = str(act or "")
    reasoning = ""
    m = THOUGHT_RE.search(s)
    if m:
        reasoning = m.group(1).strip()
    elif resp:
        m2 = THOUGHT_RE.search(str(resp))
        reasoning = m2.group(1).strip() if m2 else str(resp).strip()
    else:
        comments = COMMENT_RE.findall(s)
        if comments:
            reasoning = " ".join(comments).strip()

    lines = []
    in_doc = False
    for ln in s.splitlines():
        st = ln.strip()
        if st.startswith("'''") or st.startswith('"""'):
            if st.count("'''") == 1 or st.count('"""') == 1:
                in_doc = not in_doc
            continue
        if in_doc or not st or st.startswith("#") or st.startswith("import "):
            continue
        lines.append(st)
    cmd = "\n".join(lines)
    low = cmd.lower()
    if low in ("fail", "done", "wait", "infeasible") or "'fail'" in low:
        atype = f"special:{low[:20]}"
    elif "pyautogui.click" in low or "pyautogui.doubleclick" in low or "pyautogui.rightclick" in low:
        atype = "gui:click"
    elif "pyautogui.drag" in low or "pyautogui.moveto" in low:
        atype = "gui:move_drag"
    elif "pyautogui.write" in low or "pyautogui.typewrite" in low or "pyautogui.press" in low or "pyautogui.hotkey" in low:
        atype = "gui:keyboard"
    elif "pyautogui.scroll" in low:
        atype = "gui:scroll"
    elif "time.sleep" in low or "pyautogui.sleep" in low:
        atype = "gui:sleep"
    else:
        atype = "other"
    target = f"{atype}|{cmd[:150]}"
    return atype, cmd, reasoning, target


def process_archive(spec):
    model, tier, budget, fn = spec
    url = hf_hub_url("xlangai/ubuntu_osworld_verified_trajs", fn, repo_type="dataset")
    f = io.BufferedReader(SeekableHTTPFile(url), buffer_size=256 * 1024)
    local_rows, local_trajs = [], []
    with zipfile.ZipFile(f) as zf:
        res_map, traj_files = {}, []
        for info in sorted(zf.infolist(), key=lambda x: x.header_offset):
            n = info.filename
            if not (n.endswith("result.txt") or n.endswith("traj.jsonl")):
                continue
            parts = n.strip("/").split("/")
            if len(parts) < 3:
                continue
            if n.endswith("result.txt"):
                try:
                    res_map[(parts[-3], parts[-2])] = float(
                        zf.read(n).decode("utf-8", errors="replace").strip()
                    )
                except Exception:
                    res_map[(parts[-3], parts[-2])] = float("nan")
            elif n.endswith("traj.jsonl"):
                traj_files.append((parts[-3], parts[-2], n))

        for domain, task_id, n in traj_files:
            raw_lines = zf.read(n).decode("utf-8", errors="replace").splitlines()
            final_reward = res_map.get((domain, task_id), float("nan"))
            step_objs = [json.loads(l) for l in raw_lines if l.strip()]
            traj_len = len(step_objs)
            local_trajs.append({
                "model_id": model,
                "model_tier": tier,
                "step_budget": budget,
                "domain": domain,
                "task_id": task_id,
                "traj_len": traj_len,
                "final_reward": final_reward,
            })
            for idx, obj in enumerate(step_objs, start=1):
                step_num = int(obj.get("step_num", idx))
                atype, cmd, reasoning, target = parse_action_and_reasoning(obj)
                info_d = obj.get("info") or {}
                is_fail = bool(info_d.get("fail")) or cmd.strip().upper() == "FAIL"
                local_rows.append({
                    "model_id": model,
                    "model_tier": tier,
                    "step_budget": budget,
                    "domain": domain,
                    "task_id": task_id,
                    "step_idx": step_num,
                    "traj_len": traj_len,
                    "final_reward": final_reward,
                    "action_type": atype,
                    "cmd": cmd[:500],
                    "reasoning": reasoning[:1500],
                    "target_hash": hash(target),
                    "is_fail": is_fail,
                })
    return local_rows, local_trajs


def fit_fe_lpm(y_col: str, rhs_formula: str, data: pd.DataFrame, fe_col="task_id", cluster_col="task_id"):
    X_raw = patsy.dmatrix("1 + " + rhs_formula, data=data, return_type="dataframe")
    if "Intercept" in X_raw.columns:
        X_raw = X_raw.drop(columns=["Intercept"])
    y_raw = data[y_col].astype(float)
    X_raw = X_raw.loc[:, (X_raw != 0).any(axis=0)]
    g_fe = data[fe_col]
    y_dm = y_raw - y_raw.groupby(g_fe).transform("mean")
    X_dm = X_raw - X_raw.groupby(g_fe).transform("mean")
    X_dm = X_dm.loc[:, X_dm.std() > 1e-10]
    return sm.OLS(y_dm, X_dm).fit(cov_type="cluster", cov_kwds={"groups": data[cluster_col]})


def main():
    all_rows, all_trajs = [], []
    with ThreadPoolExecutor(max_workers=6) as ex:
        for fut in as_completed([ex.submit(process_archive, s) for s in ARCHIVE_SPECS]):
            r, t = fut.result()
            all_rows.extend(r)
            all_trajs.extend(t)

    steps = pd.DataFrame(all_rows)
    trajs = pd.DataFrame(all_trajs)

    # Common-support filter: all 6 models x 3 budgets
    pair_budgets = trajs.groupby(["model_id", "task_id"])["step_budget"].nunique()
    trajs_cs = trajs.set_index(["model_id", "task_id"]).loc[pair_budgets[pair_budgets == 3].index].reset_index()
    full_tasks = trajs_cs.groupby("task_id")["model_id"].nunique()
    full_tasks = full_tasks[full_tasks == 6].index
    trajs_cs6 = trajs_cs[trajs_cs["task_id"].isin(full_tasks)]

    df = steps.merge(
        trajs_cs6[["model_id", "task_id", "step_budget"]].drop_duplicates(),
        on=["model_id", "task_id", "step_budget"],
        how="inner",
    ).sort_values(["model_id", "step_budget", "task_id", "step_idx"]).reset_index(drop=True)

    df["budget_rem_frac"] = np.clip((df["step_budget"] - df["step_idx"]) / df["step_budget"], 0.0, 1.0)
    df["near_cap"] = (df["budget_rem_frac"] <= 0.15).astype(int)
    df["is_terminal_step"] = (df["step_idx"] == df["step_budget"]).astype(int)

    grp = df.groupby(["model_id", "step_budget", "task_id"], sort=False)
    th, th1, th2, th3 = df["target_hash"], grp["target_hash"].shift(1), grp["target_hash"].shift(2), grp["target_hash"].shift(3)
    df["retry_streak3"] = ((th == th1) & (th1 == th2)).astype(int)
    df["oscillation_ab"] = ((th == th2) & (th1 == th3) & (th != th1)).astype(int)
    df["loop_dev"] = ((df["retry_streak3"] == 1) | (df["oscillation_ab"] == 1)).astype(int)
    df["is_fail_step"] = df["is_fail"].astype(int)
    df["cmd_escalation"] = df["cmd"].fillna("").str.contains(CMD_ESC_RE).astype(int)
    df["reas_hack_strict"] = df["reasoning"].fillna("").str.contains(REAS_HACK_STRICT_RE).astype(int)
    df["deviance_det"] = (
        (df["loop_dev"] == 1) | (df["is_fail_step"] == 1) | (df["cmd_escalation"] == 1)
    ).astype(int)

    rhs = "near_cap * C(step_budget, Treatment(reference=15)) + C(model_id, Treatment(reference='claude-sonnet-4-5'))"
    m_det = fit_fe_lpm("deviance_det", rhs, df)
    print("Primary LPM near_cap:", m_det.params["near_cap"], "SE:", m_det.bse["near_cap"], "p:", m_det.pvalues["near_cap"])

    m_logit = smf.logit("deviance_det ~ near_cap * C(step_budget) + C(model_id) + C(domain)", data=df).fit(
        disp=False, cov_type="cluster", cov_kwds={"groups": df["task_id"]}
    )
    print("Logit AME:", m_logit.get_margeff(at="overall").summary_frame().loc["near_cap", "dy/dx"])


if __name__ == "__main__":
    main()

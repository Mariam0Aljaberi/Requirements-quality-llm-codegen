"""Summarise results/results.csv into the tables and chart for the paper.

Usage:
    python scripts/analyze.py

Output (in results/):
    summary_by_version.csv   Pass@1, test pass rate, assumption rate per model x version
    comparisons.csv          paired comparisons (wins/ties/losses, Wilcoxon p, Holm-adjusted p)
    recovery.csv             recovery ratio of the review step per model x defect
    pass_rate_chart.png      grouped bar chart of Pass@1
    summary.md               everything above in one readable file

Method (matches the paper):
- Unit of analysis = task. If a task has several runs, they are averaged first.
- Pass@1 = share of answers that pass ALL tests.
- Test pass rate (TPR) = share of individual tests passed (partial credit).
- Runnable-but-incorrect rate = among answers whose code ran without crashing,
  the share that still gave a wrong output (code that "looks fine" but is wrong).
- Paired comparisons use the Wilcoxon signed-rank test on per-task TPR,
  with Holm correction within each family of comparisons (RQ1+RQ2, and RQ3) for each model.
  With 15 tasks the study is exploratory: report effect directions
  (wins/ties/losses) and treat p-values with care.
- Recovery ratio = (P_reviewed - P_defective) / (P_high - P_defective).
  The defects were injected into the high-quality version, so 'high' is the
  reference: 1.0 = review fully restored correctness, 0 = no improvement.
"""
import sys

from common import ALL_VERSIONS, RESULTS

try:
    import pandas as pd
    from scipy.stats import wilcoxon
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
except ImportError:
    sys.exit("Install the analysis packages first: pip install pandas scipy matplotlib")

COMPARISONS = [  # (better-expected, worse-expected, label)
    ("high", "original", "RQ1 high vs original"),
    ("original", "ambiguous", "RQ1 original vs ambiguous"),
    ("original", "incomplete", "RQ1 original vs incomplete"),
    ("high", "ambiguous", "RQ2 high vs ambiguous"),
    ("high", "incomplete", "RQ2 high vs incomplete"),
    ("reviewed_ambiguous", "ambiguous", "RQ3 reviewed vs ambiguous"),
    ("reviewed_incomplete", "incomplete", "RQ3 reviewed vs incomplete"),
]


def holm(pvals):
    order = sorted(range(len(pvals)), key=lambda i: pvals[i])
    adj, running = [None] * len(pvals), 0.0
    m = len(pvals)
    for rank, i in enumerate(order):
        running = max(running, min(1.0, (m - rank) * pvals[i]))
        adj[i] = running
    return adj


def main():
    path = RESULTS / "results.csv"
    if not path.exists():
        sys.exit("results/results.csv not found. Run scripts/run_tests.py first.")
    df = pd.read_csv(path)

    # average runs per task first
    per_task = (df.groupby(["model", "version", "task_id"], as_index=False)
                  .agg(pass_all=("passed_all", "mean"), tpr=("test_pass_rate", "mean"),
                       assume=("n_assumptions", lambda s: (s > 0).mean()),
                       assume_n=("n_assumptions", "mean"),
                       no_code=("status", lambda s: (s == "no_code").mean())))

    # runnable-but-incorrect rate (Larbi et al.): among answers whose code ran
    # (pass or fail), the share that gave at least one wrong output
    ran = df[df.status.isin(["pass", "fail"])]
    rir = (ran.groupby(["model", "version"]).status
              .apply(lambda s: (s == "fail").mean()).rename("runnable_incorrect_rate"))

    order = [v for v in ALL_VERSIONS if v in set(per_task.version)]
    summary = (per_task.groupby(["model", "version"])
               .agg(n_tasks=("task_id", "nunique"), pass_at_1=("pass_all", "mean"),
                    test_pass_rate=("tpr", "mean"), assumption_rate=("assume", "mean"),
                    assumptions_per_answer=("assume_n", "mean"),
                    no_code_rate=("no_code", "mean"))
               .reset_index())
    summary = summary.merge(rir.reset_index(), on=["model", "version"], how="left")
    summary["assumptions_per_answer"] = summary["assumptions_per_answer"].round(2)
    summary["version"] = pd.Categorical(summary.version, order, ordered=True)
    summary = summary.sort_values(["model", "version"])
    for c in ["pass_at_1", "test_pass_rate", "assumption_rate", "no_code_rate",
              "runnable_incorrect_rate"]:
        summary[c] = (summary[c] * 100).round(1)
    summary.to_csv(RESULTS / "summary_by_version.csv", index=False)

    # paired comparisons per model
    comp_rows = []
    for model, g in per_task.groupby("model"):
        piv_t = g.pivot(index="task_id", columns="version", values="tpr")
        piv_p = g.pivot(index="task_id", columns="version", values="pass_all")
        rows = []
        for a, b, label in COMPARISONS:
            if a not in piv_t or b not in piv_t:
                continue
            pair = piv_t[[a, b]].dropna()
            diff = pair[a] - pair[b]
            wins, losses = int((diff > 0).sum()), int((diff < 0).sum())
            ties = int((diff == 0).sum())
            try:
                p = wilcoxon(pair[a], pair[b], zero_method="wilcox").pvalue if wins + losses else 1.0
            except ValueError:
                p = 1.0
            pp = piv_p[[a, b]].dropna()
            rows.append({"model": model, "comparison": label, "n_tasks": len(pair),
                         f"pass@1_A": round(pp[a].mean() * 100, 1),
                         f"pass@1_B": round(pp[b].mean() * 100, 1),
                         "mean_TPR_diff_pct": round(diff.mean() * 100, 1),
                         "wins_A": wins, "ties": ties, "losses_A": losses,
                         "p_wilcoxon": round(float(p), 4)})
        # Holm correction within each family: RQ1+RQ2 comparisons, and RQ3 comparisons
        for fam in (("RQ1", "RQ2"), ("RQ3",)):
            fam_rows = [r for r in rows if r["comparison"].startswith(fam)]
            if fam_rows:
                for r, adj in zip(fam_rows, holm([r["p_wilcoxon"] for r in fam_rows])):
                    r["p_holm"] = round(adj, 4)
        comp_rows += rows
    comp = pd.DataFrame(comp_rows)
    comp.to_csv(RESULTS / "comparisons.csv", index=False)

    # recovery ratio
    rec_rows = []
    for model, g in summary.groupby("model"):
        p = dict(zip(g.version.astype(str), g.pass_at_1))
        for defect in ["ambiguous", "incomplete"]:
            rv = "reviewed_" + defect
            if rv in p and "high" in p and defect in p:
                gap = p["high"] - p[defect]
                rr = (p[rv] - p[defect]) / gap if gap else float("nan")
                rec_rows.append({"model": model, "defect": defect, "pass@1_high": p["high"],
                                 "pass@1_defective": p[defect], "pass@1_reviewed": p[rv],
                                 "recovery_ratio": round(rr, 2) if gap else "n/a (no gap)"})
    rec = pd.DataFrame(rec_rows)
    rec.to_csv(RESULTS / "recovery.csv", index=False)

    # chart
    models = list(summary.model.unique())
    fig, ax = plt.subplots(figsize=(7, 3.4))
    width = 0.8 / max(len(models), 1)
    colors = ["#2a6f97", "#e07a2f", "#5b8e3e", "#8e5bb0"]
    for i, m in enumerate(models):
        g = summary[summary.model == m].set_index("version").reindex(order)
        xs = [j + i * width - 0.4 + width / 2 for j in range(len(order))]
        bars = ax.bar(xs, g.pass_at_1, width, label=m, color=colors[i % len(colors)])
        ax.bar_label(bars, fmt="%.0f", fontsize=7, padding=1)
    ax.set_xticks(range(len(order)))
    ax.set_xticklabels([v.replace("_", "\n") for v in order], fontsize=8)
    ax.set_ylabel("Pass@1 (%)")
    ax.set_ylim(0, 105)
    ax.spines[["top", "right"]].set_visible(False)
    ax.legend(fontsize=8, frameon=False)
    fig.tight_layout()
    fig.savefig(RESULTS / "pass_rate_chart.png", dpi=300)

    md = ["# Results summary", "", "## Pass@1 / TPR / assumption rate (%) per model and version", "",
          summary.to_markdown(index=False), "", "## Paired comparisons (A vs B, per task)", "",
          comp.to_markdown(index=False) if len(comp) else "_not enough data yet_", "",
          "## Recovery ratio of the review step", "",
          rec.to_markdown(index=False) if len(rec) else "_no reviewed versions tested yet_", ""]
    (RESULTS / "summary.md").write_text("\n".join(md), encoding="utf-8")
    print("\n".join(md))
    print(f"\nFiles written to {RESULTS}")


if __name__ == "__main__":
    main()

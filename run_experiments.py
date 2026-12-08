"""跑完整實驗並輸出 results/ 下的 CSV。執行：python run_experiments.py

主要方法 3 問題 × 3 參數值 × 10 次 = 90 次
隨機方法 3 問題 × 10 次 = 30 次（共用於三個參數比較）
"""
import csv
import os
import statistics
import time

import config
from algorithms import pso, random_search
from problems import PROBLEMS

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "results")


def main():
    os.makedirs(OUT, exist_ok=True)
    raw_rows, curve_rows = [], []

    for prob, (f, lo, hi, _) in PROBLEMS.items():
        conditions = [(f"PSO", v) for v in config.COMPARE_VALUES] + [("Random", None)]
        for method, value in conditions:
            seeds = config.SEEDS if method == "PSO" else config.RANDOM_SEEDS
            for run, seed in enumerate(seeds, start=1):
                t0 = time.perf_counter()
                if method == "PSO":
                    params = dict(config.FIXED, **{config.COMPARE_PARAM: value})
                    ev, _ = pso(f, lo, hi, seed, config.BUDGET, **params)
                else:
                    ev = random_search(f, lo, hi, seed, config.BUDGET)
                dt = time.perf_counter() - t0
                bx, by = ev.best_pos
                raw_rows.append({
                    "problem": prob, "method": method,
                    "param_name": config.COMPARE_PARAM if method == "PSO" else "",
                    "param_value": value if method == "PSO" else "",
                    "run": run, "seed": seed,
                    "best_value": repr(ev.best_value), "best_x": repr(bx), "best_y": repr(by),
                    "evaluations": ev.count, "time_sec": f"{dt:.4f}", "feasible": True,
                })
                label = f"{config.COMPARE_PARAM}={value}" if method == "PSO" else "Random"
                for i, b in enumerate(ev.curve, start=1):
                    curve_rows.append({"problem": prob, "condition": label, "run": run,
                                       "evaluation": i, "best_so_far": repr(b)})

    write_csv("raw_results.csv", raw_rows)
    write_csv("curves.csv", curve_rows)
    write_csv("summary.csv", summarize(raw_rows))
    print(f"完成：{len(raw_rows)} 次執行，輸出於 {OUT}")


def summarize(raw_rows):
    groups = {}
    for r in raw_rows:
        key = (r["problem"], r["method"], r["param_value"])
        groups.setdefault(key, []).append(r)
    rows = []
    for (prob, method, value), rs in groups.items():
        vals = [float(r["best_value"]) for r in rs if r["feasible"]]
        rows.append({
            "problem": prob,
            "condition": f"{config.COMPARE_PARAM}={value}" if method == "PSO" else "Random",
            "best": f"{min(vals):.6g}",
            "mean": f"{statistics.mean(vals):.6g}",
            "sample_std": f"{statistics.stdev(vals):.6g}",   # 樣本標準差，同 Excel STDEV.S
            "feasible": f"{len(vals)}/{len(rs)}",
            "evaluations_each": ",".join(sorted({str(r['evaluations']) for r in rs})),
        })
    return rows


def write_csv(name, rows):
    with open(os.path.join(OUT, name), "w", newline="", encoding="utf-8-sig") as fp:
        w = csv.DictWriter(fp, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)


if __name__ == "__main__":
    main()

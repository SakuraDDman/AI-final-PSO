# 執行 120 次批次實驗並輸出 CSV 至 results/
import csv
import os
import statistics
import time

import config
from algorithms import pso, random_search
from problems import PROBLEMS

base_dir = os.path.dirname(os.path.abspath(__file__))
result_dir = os.path.join(base_dir, "results")


def write_csv(filename, rows):
    filepath = os.path.join(result_dir, filename)
    headers = list(rows[0].keys())
    with open(filepath, "w", newline="", encoding="utf-8-sig") as file:
        writer = csv.DictWriter(file, fieldnames=headers)
        writer.writeheader()
        writer.writerows(rows)


def summarize(raw_rows):
    groups = {}
    for row in raw_rows:
        key = (row["problem"], row["method"], row["param_value"])
        if key not in groups:
            groups[key] = []
        groups[key].append(row)

    summary_rows = []
    for (prob_name, method, param_val), group_rows in groups.items():
        valid_vals = [float(r["best_value"]) for r in group_rows if r["feasible"]]
        eval_counts = sorted(set(str(r["evaluations"]) for r in group_rows))
        cond_name = f"{config.COMPARE_PARAM}={param_val}" if method == "PSO" else "Random"

        summary_rows.append({
            "problem": prob_name,
            "condition": cond_name,
            "best": f"{min(valid_vals):.6g}",
            "mean": f"{statistics.mean(valid_vals):.6g}",
            "sample_std": f"{statistics.stdev(valid_vals):.6g}",  # 樣本標準差（同 STDEV.S）
            "feasible": f"{len(valid_vals)}/{len(group_rows)}",
            "evaluations_each": ",".join(eval_counts),
        })
    return summary_rows


def main():
    os.makedirs(result_dir, exist_ok=True)
    raw_rows = []
    curve_rows = []

    for prob_name, (func, low, high, _) in PROBLEMS.items():
        conditions = []
        for val in config.COMPARE_VALUES:
            conditions.append(("PSO", val))
        conditions.append(("Random", None))

        for method, param_val in conditions:
            seeds = config.SEEDS if method == "PSO" else config.RANDOM_SEEDS

            for run_idx, seed in enumerate(seeds, start=1):
                start_time = time.perf_counter()
                if method == "PSO":
                    params = config.FIXED.copy()
                    params[config.COMPARE_PARAM] = param_val
                    ev, _ = pso(func, low, high, seed, config.BUDGET, **params)
                else:
                    ev = random_search(func, low, high, seed, config.BUDGET)
                elapsed = time.perf_counter() - start_time

                best_x, best_y = ev.best_pos
                raw_rows.append({
                    "problem": prob_name,
                    "method": method,
                    "param_name": config.COMPARE_PARAM if method == "PSO" else "",
                    "param_value": param_val if method == "PSO" else "",
                    "run": run_idx,
                    "seed": seed,
                    "best_value": repr(ev.best_value),
                    "best_x": repr(best_x),
                    "best_y": repr(best_y),
                    "evaluations": ev.count,
                    "time_sec": f"{elapsed:.4f}",
                    "feasible": True,
                })

                cond_label = f"{config.COMPARE_PARAM}={param_val}" if method == "PSO" else "Random"
                for eval_idx, best_val in enumerate(ev.curve, start=1):
                    curve_rows.append({
                        "problem": prob_name,
                        "condition": cond_label,
                        "run": run_idx,
                        "evaluation": eval_idx,
                        "best_so_far": repr(best_val),
                    })

    write_csv("raw_results.csv", raw_rows)
    write_csv("curves.csv", curve_rows)
    write_csv("summary.csv", summarize(raw_rows))
    print(f"完成：{len(raw_rows)} 次執行，輸出於 {result_dir}")


if __name__ == "__main__":
    main()

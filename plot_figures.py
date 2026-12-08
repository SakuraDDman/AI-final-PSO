"""畫圖。需先執行 run_experiments.py。執行：python plot_figures.py

fig_convergence.png  代表執行的搜尋過程圖（報告第六節）
fig_trajectory_*.png 代表執行中無人機群的飛行軌跡（主題用圖）
"""
import csv
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import config
from algorithms import pso
from problems import PROBLEMS

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "results")
prob = config.REPRESENTATIVE["problem"]
run = config.REPRESENTATIVE["run"]
seed = config.SEEDS[run - 1]
SHOW_ROUNDS = 25


def convergence():
    curves = {}
    with open(os.path.join(RES, "curves.csv"), encoding="utf-8-sig") as fp:
        for r in csv.DictReader(fp):
            if r["problem"] == prob and int(r["run"]) == run:
                curves.setdefault(r["condition"], []).append(float(r["best_so_far"]))
    plt.figure(figsize=(7, 4.5))
    for cond, ys in curves.items():
        plt.plot(range(1, len(ys) + 1), ys, label=cond,
                 linestyle="--" if cond == "Random" else "-")
    plt.yscale("symlog", linthresh=1e-6)
    plt.xlabel("Evaluations")
    plt.ylabel("Best value so far")
    plt.title(f"{prob}, run {run} (PSO seed {seed}, Random seed {config.RANDOM_SEEDS[run - 1]})")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig(os.path.join(RES, "fig_convergence.png"), dpi=150)
    plt.close()


def trajectory():
    f, lo, hi, opt = PROBLEMS[prob]
    n = 120
    xs = [lo + (hi - lo) * i / (n - 1) for i in range(n)]
    Z = [[f(x, y) for x in xs] for y in xs]
    for value in config.COMPARE_VALUES:
        params = dict(config.FIXED, **{config.COMPARE_PARAM: value})
        _, traj = pso(f, lo, hi, seed, config.BUDGET, **params, record_trajectory=True)
        plt.figure(figsize=(5.5, 5))
        plt.contourf(xs, xs, Z, levels=30, cmap="Greys_r", alpha=0.6)
        traj = traj[:SHOW_ROUNDS + 1]  # 只畫前幾輪，否則線太密看不清
        n_drones = len(traj[0])
        for b in range(n_drones):
            px = [step[b][0] for step in traj]
            py = [step[b][1] for step in traj]
            plt.plot(px, py, linewidth=0.7, alpha=0.7)
            plt.scatter(px[0], py[0], s=10, color="tab:blue", zorder=3)
            plt.scatter(px[-1], py[-1], s=14, color="tab:orange", zorder=3)
        plt.scatter(*opt, marker="*", s=180, color="red", zorder=4, label="survivor (optimum)")
        plt.xlim(lo, hi)
        plt.ylim(lo, hi)
        plt.title(f"Drone paths, first {SHOW_ROUNDS} rounds: {prob}, {config.COMPARE_PARAM}={value}", fontsize=9)
        plt.legend(loc="upper right", fontsize=8)
        plt.tight_layout()
        plt.savefig(os.path.join(RES, f"fig_trajectory_{config.COMPARE_PARAM}_{value}.png"), dpi=150)
        plt.close()


if __name__ == "__main__":
    convergence()
    trajectory()
    print("圖已輸出至", RES)

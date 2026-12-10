# 繪製代表執行收斂曲線與無人機飛行軌跡（需先執行 run_experiments.py）
import csv
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

import config
from algorithms import pso
from problems import PROBLEMS

base_dir = os.path.dirname(os.path.abspath(__file__))
result_dir = os.path.join(base_dir, "results")

target_prob = config.REPRESENTATIVE["problem"]
target_run = config.REPRESENTATIVE["run"]
target_seed = config.SEEDS[target_run - 1]
SHOW_ROUNDS = 25  # 僅繪製前 25 輪軌跡，避免路徑過密


def plot_convergence():
    curves = {}
    csv_path = os.path.join(result_dir, "curves.csv")
    with open(csv_path, encoding="utf-8-sig") as file:
        for row in csv.DictReader(file):
            if row["problem"] == target_prob and int(row["run"]) == target_run:
                cond = row["condition"]
                if cond not in curves:
                    curves[cond] = []
                curves[cond].append(float(row["best_so_far"]))

    plt.figure(figsize=(7, 4.5))
    for cond, values in curves.items():
        line_style = "--" if cond == "Random" else "-"
        plt.plot(range(1, len(values) + 1), values, label=cond, linestyle=line_style)

    plt.yscale("symlog", linthresh=1e-6)
    plt.xlabel("Evaluations")
    plt.ylabel("Best value so far")
    rand_seed = config.RANDOM_SEEDS[target_run - 1]
    plt.title(f"{target_prob}, run {target_run} (PSO seed {target_seed}, Random seed {rand_seed})")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.tight_layout()
    plt.savefig(os.path.join(result_dir, "fig_convergence.png"), dpi=150)
    plt.close()


def plot_trajectory():
    func, low, high, opt_pos = PROBLEMS[target_prob]

    grid_size = 120
    grid_x = [low + (high - low) * i / (grid_size - 1) for i in range(grid_size)]
    grid_z = [[func(x, y) for x in grid_x] for y in grid_x]

    for val in config.COMPARE_VALUES:
        params = config.FIXED.copy()
        params[config.COMPARE_PARAM] = val
        _, traj = pso(func, low, high, target_seed, config.BUDGET, **params, record_trajectory=True)

        plt.figure(figsize=(5.5, 5))
        plt.contourf(grid_x, grid_x, grid_z, levels=30, cmap="Greys_r", alpha=0.6)

        traj = traj[:SHOW_ROUNDS + 1]
        num_drones = len(traj[0])
        for drone_idx in range(num_drones):
            path_x = [step[drone_idx][0] for step in traj]
            path_y = [step[drone_idx][1] for step in traj]
            plt.plot(path_x, path_y, linewidth=0.7, alpha=0.7)
            plt.scatter(path_x[0], path_y[0], s=10, color="tab:blue", zorder=3)
            plt.scatter(path_x[-1], path_y[-1], s=14, color="tab:orange", zorder=3)

        plt.scatter(opt_pos[0], opt_pos[1], marker="*", s=180, color="red", zorder=4, label="survivor (optimum)")
        plt.xlim(low, high)
        plt.ylim(low, high)
        plt.title(f"Drone paths, first {SHOW_ROUNDS} rounds: {target_prob}, {config.COMPARE_PARAM}={val}", fontsize=9)
        plt.legend(loc="upper right", fontsize=8)
        plt.tight_layout()
        save_name = f"fig_trajectory_{config.COMPARE_PARAM}_{val}.png"
        plt.savefig(os.path.join(result_dir, save_name), dpi=150)
        plt.close()


if __name__ == "__main__":
    plot_convergence()
    plot_trajectory()
    print("圖表已輸出至", result_dir)

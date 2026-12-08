"""PSO（主要方法）與隨機搜尋（對照方法）。

兩者共用同一個 Evaluator：每計算一次完整候選解 (x, y) 的目標值就計一次，
初始化也算在預算內。curve[i] = 第 i+1 次評估後「截至當時」的最佳值。
"""
import random


class Evaluator:
    def __init__(self, func, budget):
        self.func = func
        self.budget = budget
        self.count = 0
        self.best_value = float("inf")
        self.best_pos = None
        self.curve = []

    def __call__(self, x, y):
        if self.count >= self.budget:
            raise RuntimeError("超過評估預算")
        v = self.func(x, y)
        self.count += 1
        if v < self.best_value:
            self.best_value = v
            self.best_pos = (x, y)
        self.curve.append(self.best_value)
        return v


def handle_boundary(x, v, lo, hi):
    """超界處理：位置截回邊界，該維速度反向（無人機碰到搜救區邊界就折返）。"""
    if x < lo or x > hi:
        return max(lo, min(hi, x)), -v
    return x, v


def pso(func, lo, hi, seed, budget, n_particles, w, c1, c2, vmax_ratio,
        record_trajectory=False):
    if budget % n_particles != 0:
        raise ValueError("BUDGET 必須能被粒子數整除")
    rng = random.Random(seed)
    ev = Evaluator(func, budget)
    vmax = (hi - lo) * vmax_ratio
    dim = 2

    # 1. 初始化：位置在範圍內均勻抽樣，速度在 ±vmax 內均勻抽樣
    pos = [[rng.uniform(lo, hi) for _ in range(dim)] for _ in range(n_particles)]
    vel = [[rng.uniform(-vmax, vmax) for _ in range(dim)] for _ in range(n_particles)]
    val = [ev(*p) for p in pos]
    pbest = [p[:] for p in pos]
    pbest_val = val[:]
    g = min(range(n_particles), key=lambda i: pbest_val[i])
    gbest, gbest_val = pbest[g][:], pbest_val[g]

    trajectory = [[p[:] for p in pos]] if record_trajectory else None

    # 2. 迭代：每輪先固定本輪的群體最佳，再更新全部粒子
    rounds = budget // n_particles - 1
    for _ in range(rounds):
        g_fixed = gbest[:]
        for i in range(n_particles):
            for d in range(dim):
                r1, r2 = rng.random(), rng.random()
                v = (w * vel[i][d]
                     + c1 * r1 * (pbest[i][d] - pos[i][d])
                     + c2 * r2 * (g_fixed[d] - pos[i][d]))
                v = max(-vmax, min(vmax, v))          # 速度上限
                x = pos[i][d] + v
                pos[i][d], vel[i][d] = handle_boundary(x, v, lo, hi)
            f = ev(*pos[i])
            if f < pbest_val[i]:
                pbest[i], pbest_val[i] = pos[i][:], f
                if f < gbest_val:
                    gbest, gbest_val = pos[i][:], f
        if record_trajectory:
            trajectory.append([p[:] for p in pos])

    assert ev.count == budget, ev.count
    return ev, trajectory


def random_search(func, lo, hi, seed, budget):
    rng = random.Random(seed)
    ev = Evaluator(func, budget)
    for _ in range(budget):
        ev(rng.uniform(lo, hi), rng.uniform(lo, hi))
    assert ev.count == budget
    return ev

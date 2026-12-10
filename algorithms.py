# PSO 與隨機搜尋實作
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
        val = self.func(x, y)
        self.count += 1
        if val < self.best_value:
            self.best_value = val
            self.best_pos = (x, y)
        self.curve.append(self.best_value)
        return val


def handle_boundary(x, v, low, high):
    # 超出範圍時截回邊界並將該維速度反向
    if x < low or x > high:
        clamped_x = max(low, min(high, x))
        return clamped_x, -v
    return x, v


def pso(func, low, high, seed, budget, n_particles, w, c1, c2, vmax_ratio,
        record_trajectory=False):
    if budget % n_particles != 0:
        raise ValueError("budget 必須能被粒子數整除")

    rand = random.Random(seed)
    evaluator = Evaluator(func, budget)
    vmax = (high - low) * vmax_ratio
    dim = 2

    # 初始化位置與速度
    positions = []
    for _ in range(n_particles):
        pos = [rand.uniform(low, high) for _ in range(dim)]
        positions.append(pos)

    velocities = []
    for _ in range(n_particles):
        vel = [rand.uniform(-vmax, vmax) for _ in range(dim)]
        velocities.append(vel)

    values = []
    for pos in positions:
        values.append(evaluator(pos[0], pos[1]))

    pbest = [pos.copy() for pos in positions]
    pbest_val = values.copy()

    best_idx = 0
    for i in range(1, n_particles):
        if pbest_val[i] < pbest_val[best_idx]:
            best_idx = i
    gbest = pbest[best_idx].copy()
    gbest_val = pbest_val[best_idx]

    trajectory = None
    if record_trajectory:
        trajectory = [[pos.copy() for pos in positions]]

    # 迭代更新（扣除初始化 1 輪）
    num_rounds = budget // n_particles - 1
    for _ in range(num_rounds):
        round_gbest = gbest.copy()  # 同步更新：固定本輪參考的 gbest

        for i in range(n_particles):
            for d in range(dim):
                r1 = rand.random()
                r2 = rand.random()
                new_v = (
                    w * velocities[i][d]
                    + c1 * r1 * (pbest[i][d] - positions[i][d])
                    + c2 * r2 * (round_gbest[d] - positions[i][d])
                )
                if new_v > vmax:
                    new_v = vmax
                elif new_v < -vmax:
                    new_v = -vmax

                new_x = positions[i][d] + new_v
                positions[i][d], velocities[i][d] = handle_boundary(new_x, new_v, low, high)

            score = evaluator(positions[i][0], positions[i][1])
            if score < pbest_val[i]:
                pbest[i] = positions[i].copy()
                pbest_val[i] = score
                if score < gbest_val:
                    gbest = positions[i].copy()
                    gbest_val = score

        if record_trajectory:
            trajectory.append([pos.copy() for pos in positions])

    assert evaluator.count == budget
    return evaluator, trajectory


def random_search(func, low, high, seed, budget):
    rand = random.Random(seed)
    evaluator = Evaluator(func, budget)
    for _ in range(budget):
        rx = rand.uniform(low, high)
        ry = rand.uniform(low, high)
        evaluator(rx, ry)
    assert evaluator.count == budget
    return evaluator

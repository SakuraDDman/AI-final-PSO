# 程式驗證：目標值計算、邊界限制與評估次數檢查
import math
import sys

import config
from algorithms import pso, random_search, handle_boundary
from problems import PROBLEMS, sphere, rastrigin, rosenbrock

all_ok = True


def check(label, actual, expected, tol=1e-12):
    global all_ok
    passed = math.isclose(actual, expected, abs_tol=tol)
    if not passed:
        all_ok = False
    status = "PASS" if passed else "FAIL"
    print(f"[{status}] {label}: 預期 {expected}，實際 {actual}")


# 1. 已知點目標值檢查
check("Sphere(0,0)", sphere(0, 0), 0)
check("Sphere(3,-4)", sphere(3, -4), 25)
check("Rastrigin(0,0)", rastrigin(0, 0), 0)
check("Rastrigin(1,1)", rastrigin(1, 1), 2)
check("Rosenbrock(1,1)", rosenbrock(1, 1), 0)
check("Rosenbrock(0,0)", rosenbrock(0, 0), 1)

# 超界處理測試（x=6 超出 [-5, 5]，截回 5 且速度反向）
new_x, new_vx = handle_boundary(6.0, 1.5, -5.0, 5.0)
check("超界 x=6 截回", new_x, 5.0)
check("超界速度反向", new_vx, -1.5)
check("截回後 Sphere(5,0)", sphere(new_x, 0.0), 25)

# 2. 評估點範圍檢查
for prob_name, (func, low, high, _) in PROBLEMS.items():
    visited = []

    def record_and_eval(x, y):
        visited.append((x, y))
        return func(x, y)

    for w_val in config.COMPARE_VALUES:
        params = config.FIXED.copy()
        params["w"] = w_val
        pso(record_and_eval, low, high, 1, config.BUDGET, **params)

    all_inside = True
    for px, py in visited:
        if not (low <= px <= high and low <= py <= high):
            all_inside = False
            break

    if not all_inside:
        all_ok = False
    status = "PASS" if all_inside else "FAIL"
    print(f"[{status}] {prob_name} PSO 所有 {len(visited)} 個評估點皆在 [{low}, {high}] 內")

# 3. 評估次數檢查
func, low, high, _ = PROBLEMS["Sphere"]
for val in config.COMPARE_VALUES:
    params = config.FIXED.copy()
    params[config.COMPARE_PARAM] = val
    ev, _ = pso(func, low, high, 1, config.BUDGET, **params)
    check(f"PSO 評估次數（{config.COMPARE_PARAM}={val}）", ev.count, config.BUDGET)

ev_rand = random_search(func, low, high, 1, config.BUDGET)
check("隨機方法評估次數", ev_rand.count, config.BUDGET)

if all_ok:
    print("\n全部通過")
    sys.exit(0)
else:
    print("\n有檢查未通過")
    sys.exit(1)

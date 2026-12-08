"""程式驗證：對應報告「程式驗證」表格的三項檢查。執行：python verify.py"""
import math

import config
from algorithms import pso, random_search, handle_boundary
from problems import PROBLEMS, sphere, rastrigin, rosenbrock

ok = True


def check(name, got, expected, tol=1e-12):
    global ok
    passed = math.isclose(got, expected, abs_tol=tol)
    ok &= passed
    print(f"[{'PASS' if passed else 'FAIL'}] {name}: 預期 {expected}，實際 {got}")


# 1. 目標值計算（已知點）
check("Sphere(0,0)", sphere(0, 0), 0)
check("Sphere(3,-4)", sphere(3, -4), 25)
check("Rastrigin(0,0)", rastrigin(0, 0), 0)
check("Rastrigin(1,1)", rastrigin(1, 1), 2)
check("Rosenbrock(1,1)", rosenbrock(1, 1), 0)
check("Rosenbrock(0,0)", rosenbrock(0, 0), 1)

# 1b. 超界示範：Sphere 範圍 [-5,5]，x 方向飛到 6（速度 +1.5）→ 截回 5、速度反向 -1.5
x, vx = handle_boundary(6.0, 1.5, -5.0, 5.0)
check("超界 x=6 截回", x, 5.0)
check("超界速度反向", vx, -1.5)
check("截回後 Sphere(5,0)", sphere(x, 0.0), 25)

# 2. 限制處理：所有評估點都在範圍內
for name, (f, lo, hi, _) in PROBLEMS.items():
    seen = []
    for wv in config.COMPARE_VALUES:
        ev, _ = pso(lambda x, y: (seen.append((x, y)), f(x, y))[1], lo, hi, 1,
                    config.BUDGET, **dict(config.FIXED, w=wv))
    inside = all(lo <= x <= hi and lo <= y <= hi for x, y in seen)
    ok &= inside
    print(f"[{'PASS' if inside else 'FAIL'}] {name} PSO 所有 {len(seen)} 個評估點皆在 [{lo}, {hi}] 內")

# 3. 評估次數：兩種方法都剛好 BUDGET 次
f, lo, hi, _ = PROBLEMS["Sphere"]
for v in config.COMPARE_VALUES:
    params = dict(config.FIXED, **{config.COMPARE_PARAM: v})
    ev, _ = pso(f, lo, hi, 1, config.BUDGET, **params)
    check(f"PSO 評估次數（{config.COMPARE_PARAM}={v}）", ev.count, config.BUDGET)
ev = random_search(f, lo, hi, 1, config.BUDGET)
check("隨機方法評估次數", ev.count, config.BUDGET)

print("\n全部通過" if ok else "\n有檢查未通過")
raise SystemExit(0 if ok else 1)

# 測試函數定義與搜尋範圍
import math


def sphere(x, y):
    return x * x + y * y


def rastrigin(x, y):
    # cos 使用弧度
    return 20 + x * x + y * y - 10 * math.cos(2 * math.pi * x) - 10 * math.cos(2 * math.pi * y)


def rosenbrock(x, y):
    return (1 - x) ** 2 + 100 * (y - x * x) ** 2


# 名稱: (函數, 下界, 上界, 已知最佳解座標)
PROBLEMS = {
    "Sphere": (sphere, -5.0, 5.0, (0.0, 0.0)),
    "Rastrigin": (rastrigin, -5.12, 5.12, (0.0, 0.0)),
    "Rosenbrock": (rosenbrock, -2.0, 2.0, (1.0, 1.0)),
}

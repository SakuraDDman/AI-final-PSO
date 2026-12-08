"""三個二維目標函數（課程公告指定）。函數值越小越好。

無人機搜救：函數值 = 無人機離受困者還有多遠，機隊要找到函數最低點（受困者位置）。
"""
import math


def sphere(x, y):
    return x * x + y * y


def rastrigin(x, y):
    # cos 使用弧度
    return 20 + x * x + y * y - 10 * math.cos(2 * math.pi * x) - 10 * math.cos(2 * math.pi * y)


def rosenbrock(x, y):
    return (1 - x) ** 2 + 100 * (y - x * x) ** 2


# 名稱: (函數, 下界, 上界, 已知最小值位置)
PROBLEMS = {
    "Sphere": (sphere, -5.0, 5.0, (0.0, 0.0)),
    "Rastrigin": (rastrigin, -5.12, 5.12, (0.0, 0.0)),
    "Rosenbrock": (rosenbrock, -2.0, 2.0, (1.0, 1.0)),
}

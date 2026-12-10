# 實驗參數設定

BUDGET = 2000  # 每次評估上限（含初始化）
SEEDS = list(range(1, 11))
RANDOM_SEEDS = list(range(1, 11))

# 比較參數：慣性權重 w
COMPARE_PARAM = "w"
COMPARE_VALUES = [0.3, 0.6, 0.9]

# 固定參數
FIXED = {
    "n_particles": 25,   # 粒子數（25 + 79 輪 * 25 = 2000）
    "w": None,
    "c1": 1.5,
    "c2": 1.5,
    "vmax_ratio": 0.25,  # 速度上限比例
}

# 事前指定的代表圖（Rastrigin 第 3 次，seed = 3）
REPRESENTATIVE = {"problem": "Rastrigin", "run": 3}

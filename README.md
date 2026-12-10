# 第 13 組：無人機群搜救（PSO 期末專題）

本專題以粒子群最佳化（PSO）在 Sphere、Rastrigin、Rosenbrock 三個二維函數上搜尋最小值，比較慣性權重 `w` 對搜尋結果與穩定度的影響，並與均勻隨機搜尋進行對照。

## 環境需求
- Python 3.12 以上（開發環境為 Python 3.13）
- 核心演算法僅使用標準函式庫：`random`、`math`、`statistics`、`csv`、`time`
- 繪圖需安裝 `matplotlib`：
  ```bash
  pip install matplotlib
  ```

## 執行步驟
於 `pso_drones/` 目錄依序執行：
```bash
python verify.py           # 程式驗證（已知點、範圍限制、評估次數）
python run_experiments.py  # 執行 120 次實驗並輸出 results/*.csv
python plot_figures.py     # 繪製代表執行收斂圖與前 25 輪軌跡圖
```

## 檔案說明
- `config.py`：實驗參數、亂數種子與代表圖設定
- `problems.py`：三個測試函數與搜尋範圍定義
- `algorithms.py`：PSO、隨機搜尋與評估計數器 `Evaluator`
- `verify.py`：16 項單元驗證腳本
- `run_experiments.py`：批次實驗與統計彙整
- `plot_figures.py`：收斂曲線與飛行軌跡繪圖
- `results/raw_results.csv`：120 次實驗原始紀錄
- `results/summary.csv`：各條件十次統計彙整（最佳值、平均、樣本標準差、可行次數）
- `results/curves.csv`：每次評估後的當下最佳值紀錄
- `results/fig_convergence.png`：代表執行收斂曲線圖
- `results/fig_trajectory_w_*.png`：三個 `w` 設定下前 25 輪飛行軌跡圖

## 實驗設定
- 比較參數：慣性權重 `w` = `0.3` / `0.6` / `0.9`
- 固定參數：粒子數 25、`c1 = c2 = 1.5`、速度上限為各維範圍寬度 25%
- 超界處理：座標截回邊界、該維速度反向，再進行評估
- 評估預算：初始 25 + 79 輪 × 25 = 2000 次評估；隨機方法相同
- 亂數種子：PSO 與隨機方法皆使用種子 `1`～`10`，每次重新初始化
- 代表圖：事前指定 Rastrigin 第 3 次執行（seed 3）

如需改測其他參數，直接調整 `config.py` 中的 `COMPARE_PARAM` 與 `COMPARE_VALUES`。

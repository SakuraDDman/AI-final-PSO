# PSO 無人機群搜救：慣性權重 w 對搜尋的影響

## 環境
- Python 3.12 以上（開發時使用 3.13）
- 核心演算法只用標準函式庫：random、math、statistics、csv
- 畫圖需要 matplotlib：`pip install matplotlib`

## 執行步驟
```bash
python verify.py           # 1. 程式驗證：已知點、範圍限制、評估次數
python run_experiments.py  # 2. 跑 120 次實驗，輸出 results/*.csv（約 1 秒）
python plot_figures.py     # 3. 畫代表圖與無人機飛行軌跡圖
```

## 檔案
| 檔案 | 內容 |
|---|---|
| `config.py` | 所有參數、種子、代表圖設定 |
| `problems.py` | Sphere、Rastrigin、Rosenbrock 與範圍 |
| `algorithms.py` | PSO、隨機搜尋、評估計數器 |
| `results/raw_results.csv` | 120 次原始結果（問題、方法、參數、執行編號、種子、最佳值、位置、評估次數、時間、可行性） |
| `results/summary.csv` | 每種條件十次的最佳、平均、樣本標準差、可行次數 |
| `results/curves.csv` | 每次評估後的目前最佳值 |
| `results/fig_convergence.png` | 代表執行的搜尋過程圖 |
| `results/fig_trajectory_*.png` | 代表執行中無人機群前 25 輪的飛行軌跡 |

## 實驗設定
- 比較參數：慣性權重 `w` = 0.3 / 0.6 / 0.9
- 固定條件：粒子 25、c1 = c2 = 1.5、速度上限 = 各維範圍寬度 × 25%
- 超界處理：位置截回邊界，該維速度反向，再評估
- 預算：初始 25 + 79 輪 × 25 = 2000 次評估；隨機方法同樣 2000 次
- 種子：PSO 第 k 次執行用種子 k（1..10），隨機方法同樣用種子 k；每次從頭初始化
- 代表圖：Rastrigin 第 3 次執行（種子 3），在實驗前指定

改比較參數時，只要修改 `config.py` 的 `COMPARE_PARAM` 和 `COMPARE_VALUES`。
"# AI-final-PSO" 
"# AI-final-PSO" 

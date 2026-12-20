# 釣魚對決（簡單版）

雙人釣魚遊戲，給高中生程度寫的版本：一個檔案、約 90 行、EV3 Lab 匯出 272 個積木。

- P1：馬達 A + 觸碰感測器 1（魚鉤在左邊）
- P2：馬達 D + 觸碰感測器 4（魚鉤在右邊）
- 海裡同時只有一條魚，從左右兩邊輪流游進來，高度和大小隨機。兩人搶同一條。
- 1 放鉤：轉馬達上下移動魚鉤（馬達 2 度 = 1 像素）。
- 2 咬鉤：魚游到魚鉤旁邊（20 像素內）時按觸碰感測器，魚上鉤，跟著魚鉤走。
- 3 拉魚：把馬達轉回去，讓魚鉤升到最上面，魚才算你的。魚越大分數越高（1 到 3 分），但逃得越快（大魚 3 秒、小魚 5 秒內要拉到頂）。
- 一局 60 秒，結束顯示兩人分數。

畫面用 EV3 Studio 畫板畫的圖：魚（大小兩種、左右兩個方向）。圖片的原始碼在 `tools/art.py`，`python3 tools/make.py` 會重新產生 `fishing.ev3s`。

檔案：`fishing.ev3s`（原始碼，用 [EV3 Studio](https://github.com/cheerawab/ev3-studio) 開）、`fishing.ev3`（EV3 Lab 專案，260 多個積木）、`fishing.rbf`（主機程式）。

重新產生：`ev3s export-ev3 fishing.ev3s -o fishing.ev3`、`ev3s build fishing.ev3s -o fishing.rbf`。

模擬器跑過（畫面、計分、結束畫面），沒有在真的 EV3 或 EV3 Lab 開過。

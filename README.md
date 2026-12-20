# 釣魚對決（簡單版）

雙人釣魚遊戲，給高中生程度寫的版本：一個檔案、約 60 行、EV3-G 匯出 124 個積木。

- P1：馬達 A + 觸碰感測器 1（魚鉤在左邊）
- P2：馬達 D + 觸碰感測器 4（魚鉤在右邊）
- 兩條魚在海裡來回游（一條往右、一條往左，高度隨機）。轉馬達上下移動魚鉤（馬達 2 度 = 1 像素），魚游到魚鉤旁邊（20 像素內）時按觸碰感測器就得 1 分，魚會重新出現。
- 一局 60 秒，結束顯示兩人分數。

檔案：`fishing.ev3s`（原始碼，用 [EV3 Studio](https://github.com/cheerawab/ev3-studio) 開）、`fishing.ev3`（EV3 Lab 專案）、`fishing.rbf`（主機程式）。

重新產生：`ev3s export-ev3 fishing.ev3s -o fishing.ev3`、`ev3s build fishing.ev3s -o fishing.rbf`。

模擬器跑過（畫面、結束畫面、分數顯示），沒有在真的 EV3 或 EV3 Lab 開過。

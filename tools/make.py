"""產生 fishing.ev3s：art.py 的圖片 + 下面的程式。"""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import art

PROGRAM = '''
# 釣魚對決（簡單版）：兩個人搶同一條魚。
# 1. 轉動自己的馬達，讓魚鉤下降或上升。
# 2. 魚游到自己的魚鉤旁邊時，按下觸碰感測器，魚就會上鉤。
# 3. 上鉤後反方向轉馬達，把魚鉤拉回最上面；拉不到頂，魚就會逃走。
# 大魚 3 分但 3 秒就逃走，小魚 1 分、有 5 秒。
# 玩家 1：馬達 A + 觸碰感測器 1（魚鉤在左邊）。玩家 2：馬達 D + 觸碰感測器 4（魚鉤在右邊）。
#
# ==== 變數說明 ====
# s1：玩家 1 的分數
# s2：玩家 2 的分數
# y1：玩家 1 魚鉤的高度（螢幕 y 座標，10 在最上面、120 在最下面）
# y2：玩家 2 魚鉤的高度
# fx：魚的 x 座標（魚的中心點）
# fy：魚的 y 座標
# fd：魚游的方向和速度（3 向右、-3 向左，每 0.05 秒移動 3 格）
# fp：魚的分數（1 是小魚、3 是大魚）
# fh：魚的狀態（0 在游、1 被玩家 1 釣住、2 被玩家 2 釣住）
# ft：被釣住的魚逃走的時間點（計時器 1 的秒數）
# ==== 圖片說明 ====
# small_r、small_l：小魚，向右、向左
# big_r、big_l：大魚，向右、向左
var s1 = 0
var s2 = 0
var y1 = 10
var y2 = 10
var fx = 0
var fy = 60
var fd = 3
var fp = 1
var fh = 0
var ft = 0

motor.A.reset()
motor.D.reset()
timer(1).reset()
while timer(1) < 60:
    # 魚鉤高度：馬達轉 2 度 = 1 個像素，限制在 10 到 120 之間
    y1 = min(max(motor.A.degrees / 2, 10), 120)
    y2 = min(max(motor.D.degrees / 2, 10), 120)
    if fh == 0:
        fx = fx + fd
        # 魚游出畫面：換方向，從另一邊游進來，並隨機決定高度和大小
        if fx > 178 or fx < 0:
            fd = 0 - fd
            fx = 89 - 29.6667 * fd
            fy = random(20, 110)
            fp = 1 + 2 * random(0, 1)
        # 上鉤：按下感測器，而且魚在魚鉤附近（20 像素內）
        if touch(1).pressed and abs(fx - 30) < 20 and abs(fy - y1) < 20:
            fh = 1
            ft = timer(1) + 6 - fp
            sound.tone(440, 0.1, wait=False)
        elif touch(4).pressed and abs(fx - 148) < 20 and abs(fy - y2) < 20:
            fh = 2
            ft = timer(1) + 6 - fp
            sound.tone(440, 0.1, wait=False)
    elif fh == 1:
        # 魚被釣住，跟著魚鉤移動；拉到最上面就得分
        fx = 30
        fy = y1
        if y1 <= 12:
            s1 = s1 + fp
            sound.tone(880, 0.2, wait=False)
            fh = 0
            fx = 999
    else:
        fx = 148
        fy = y2
        if y2 <= 12:
            s2 = s2 + fp
            sound.tone(880, 0.2, wait=False)
            fh = 0
            fx = 999
    if fh > 0 and timer(1) > ft:
        sound.tone(200, 0.2, wait=False)
        fh = 0
        fx = 999
    screen.clear()
    screen.line(0, 8, 177, 8)
    screen.line(30, 0, 30, y1)
    screen.circle(30, y1 + 3, 3)
    screen.line(148, 0, 148, y2)
    screen.circle(148, y2 + 3, 3)
    if fp == 1:
        if fd > 0:
            screen.image(small_r, fx - 10, fy - 5)
        else:
            screen.image(small_l, fx - 10, fy - 5)
    else:
        if fd > 0:
            screen.image(big_r, fx - 21, fy - 10)
        else:
            screen.image(big_l, fx - 21, fy - 10)
    screen.text(s1, 0, 0)
    screen.text(s2, 160, 0)
    wait 0.05
screen.clear()
screen.text("P1 " + s1, 40, 40, font=2)
screen.text("P2 " + s2, 40, 70, font=2)
sound.tone(440, 1)
wait 5
'''

out = pathlib.Path(__file__).parent.parent / "fishing.ev3s"
out.write_text(art.lines() + "\n" + PROGRAM)
print("wrote", out)

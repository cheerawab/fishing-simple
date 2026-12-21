"""遊戲用的圖片（用文字畫，`#` = 黑色），轉成 fishing.ev3s 裡的 `image` 行。
同樣的圖也可以用 EV3 Studio 的畫板畫；這裡只是把圖存在 repo 裡。"""

def base_fish():
    """21 x 5 的魚，頭在右邊：橢圓身體、左邊扇形尾巴、一隻眼睛。"""
    w, h = 21, 5
    cx, cy, rx, ry = 13.0, 2.0, 7.5, 2.6
    rows = []
    for y in range(h):
        row = ""
        for x in range(w):
            body = ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2 <= 1
            tail = x <= 6 and abs(y - cy) <= (7 - x) * 0.34 + 0.2
            row += "#" if body or tail else "."
        rows.append(row)
    ey, ex = 1, 17
    rows[ey] = rows[ey][:ex] + "." + rows[ey][ex + 1 :]
    return rows


BASE = base_fish()


def scale(art, kx, ky):
    """用整數倍放大。相同的列會被編譯器合併成一個方塊，
    所以大魚的積木數不會比小魚多。"""
    return ["".join(c * kx for c in row) for row in art for _ in range(ky)]


SMALL = scale(BASE, 1, 2)
# 大魚（3 分）：寬是基本圖的 2 倍、高是 4 倍（相同的列會被合併，
# 所以大魚的積木數不會比小魚多）
BIG = scale(BASE, 2, 4)


def flip(art):
    return [r[::-1] for r in art]


def encode(name, art):
    w = len(art[0])
    assert all(len(r) == w for r in art), name
    px = [c == "#" for r in art for c in r]
    runs, cur, n = [], False, 0
    for p in px:
        if p == cur:
            n += 1
        else:
            runs.append(n)
            cur, n = p, 1
    runs.append(n)
    return f'image {name} = "{w}x{len(art)}:{",".join(map(str, runs))}"'


def lines():
    return "\n".join(
        [
            encode("small_r", SMALL),
            encode("small_l", flip(SMALL)),
            encode("big_r", BIG),
            encode("big_l", flip(BIG)),
        ]
    )


if __name__ == "__main__":
    print(lines())

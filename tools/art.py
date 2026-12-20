"""Pictures of the game (drawn here as text, `#` = black) -> `image` lines of fishing.ev3s.
The same pictures can be drawn in the EV3 Studio drawing pad; this just keeps them in the repo."""

def base_fish():
    """21 x 5, head on the right: an oval body, a fan tail on the left, an eye."""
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
    """Bigger by whole numbers. Rows that stay equal are joined by the compiler (one rectangle),
    so a big fish costs no more blocks than a small one."""
    return ["".join(c * kx for c in row) for row in art for _ in range(ky)]


SMALL = scale(BASE, 1, 2)
# the big fish (3 points): twice as wide and four times as high as the base picture (rows that stay equal are joined, so
# a big fish costs no more blocks than a small one)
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

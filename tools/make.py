"""Writes fishing.ev3s: the pictures from art.py + the program below."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import art

PROGRAM = '''
# Fishing duel (simple version): two players race for the same fish.
# 1. Turn your motor to lower or raise your hook.
# 2. When the fish is at your hook, press your touch sensor: it bites.
# 3. Reel it in: turn your motor back so the hook comes up to the top before the fish gets away.
# Big fish are worth 3 points but get away sooner (3 seconds, a small one 5 seconds).
# P1: motor A + touch sensor 1 (hook on the left).  P2: motor D + touch sensor 4 (hook on the right).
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
    # hooks: 2 degrees of the motor = 1 pixel
    y1 = min(max(motor.A.degrees / 2, 10), 120)
    y2 = min(max(motor.D.degrees / 2, 10), 120)
    if fh == 0:
        fx = fx + fd
        # the fish has left the sea: the next one comes from the other side
        if fx > 178 or fx < 0:
            fd = 0 - fd
            fx = 89 - 29.6667 * fd
            fy = random(20, 110)
            fp = 1 + 2 * random(0, 1)
        # bite: the sensor is pressed and the fish is near the hook
        if touch(1).pressed and abs(fx - 30) < 20 and abs(fy - y1) < 20:
            fh = 1
            ft = timer(1) + 6 - fp
            sound.tone(440, 0.1, wait=False)
        elif touch(4).pressed and abs(fx - 148) < 20 and abs(fy - y2) < 20:
            fh = 2
            ft = timer(1) + 6 - fp
            sound.tone(440, 0.1, wait=False)
    elif fh == 1:
        # the fish is on the hook and comes with it; at the top it is yours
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

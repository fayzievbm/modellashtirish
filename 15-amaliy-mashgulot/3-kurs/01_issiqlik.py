"""15-amaliy mashg‘ulot, 1-misol. Issiqlik sig‘imi va RC zanjiri.

Kirish x — vaqt, min. Natija — harorat farqi, K.
Python 3 standart kutubxonasi yetarli.
"""
import math


BOSH = 30


def f(t, u):
    return 2*math.sin(.5*t)-.25*u


def yechim(x, n=256, bosh=BOSH, eyler=False):
    if not isinstance(n, int) or n <= 0:
        raise ValueError("Qadamlar soni musbat butun son bo‘lsin.")
    if x < 0:
        raise ValueError("Yakuniy vaqt manfiy bo‘la olmaydi.")
    u, h = bosh, x/n
    for i in range(n):
        t = i*h
        a = f(t, u)
        if eyler:
            u += h*a
            continue
        b = f(t+h/2, u+h*a/2)
        c = f(t+h/2, u+h*b/2)
        d = f(t+h, u+h*c)
        u += h*(a+2*b+2*c+d)/6
    return u


def hisobla(x):
    return yechim(x)


def tekshir(x):
    u = yechim(x)
    h, a = x / 8, f(0, BOSH)
    print(f"u′(0) = {a:.10g}")
    print(f"Eylerning birinchi qadami, h = {h:g}, u₁ = {BOSH + h*a:.10g}")
    print(f"Vaqt doimiysi (min) = {4 / 1:g}, turg‘un amplituda (K) = {8/math.sqrt(5):.10g}")
    print("n           Eyler        Runge–Kutta")
    for n in (8, 16, 32, 64, 128, 256):
        print(f"{n:3d}  {yechim(x, n, eyler=True):16.10g}  {yechim(x, n):16.10g}")


if __name__ == "__main__":
    x = 6
    print(f"Vaqt, min: {x:g}")
    print(f"Harorat farqi, K: {hisobla(x):.10g}")
    tekshir(x)
    print("\nVaqt, min  |  Harorat farqi, K")
    for qiymat in [0, 2, 4, 6, 8, 10, 12]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")

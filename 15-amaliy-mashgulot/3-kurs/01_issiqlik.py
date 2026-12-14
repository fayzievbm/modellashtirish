"""15-amaliy mashg‘ulot, 1-misol. Issiqlik sig‘imi va RC zanjiri.

Kirish x — vaqt, min. Natija — harorat farqi, k.
Python 3 standart kutubxonasi yetarli.
"""
from math import sin


BOSH = 30


def f(t, u):
    return 2*sin(.5*t)-.25*u


def yechim(x, n=256, bosh=BOSH, eyler=False):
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
    for n in (8, 16, 32, 64, 128, 256):
        print("n, Eyler, RK4:", n, yechim(x, n, eyler=True), yechim(x, n))


if __name__ == "__main__":
    x = 6
    print(f"Vaqt, min: {x:g}")
    print(f"Harorat farqi, K: {hisobla(x):.10g}")
    tekshir(x)
    print("\nVaqt, min  |  Harorat farqi, K")
    for qiymat in [0, 2, 4, 6, 8, 10, 12]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")

"""1-amaliy mashg‘ulot, 5-misol. Yog‘in vaqtida suv omborining to‘lishi.

Kirish x — vaqt, soat. Natija — hajm, m³.
Python 3 standart kutubxonasi yetarli.
"""
from math import exp


BOSH = 2


def f(t, u):
    return 8*exp(-0.5*t)-0.3*u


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
    x = 1.5
    print(f"Vaqt, soat: {x:g}")
    print(f"Hajm, m³: {hisobla(x):.10g}")
    tekshir(x)
    print("\nVaqt, soat  |  Hajm, m³")
    for qiymat in [0, 0.5, 1, 1.5, 2, 2.5, 3]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")

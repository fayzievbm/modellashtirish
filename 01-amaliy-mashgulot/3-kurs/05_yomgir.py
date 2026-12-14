"""1-amaliy mashg‘ulot, 5-misol. Yog‘in vaqtida suv omborining to‘lishi.

Kirish x — vaqt, soat. Natija — hajm, m³.
Python 3 standart kutubxonasi yetarli.
"""
import math


BOSH = 2


def f(t, u):
    return 8*math.exp(-0.5*t)-0.3*u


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
    aniq = 42 * math.exp(-0.3 * x) - 40 * math.exp(-0.5 * x)
    t_max = 5 * math.log(20 / 12.6)
    print(f"Aniq hajm (m³) = {aniq:.10g}, maksimum vaqti (soat) = {t_max:.10g}")
    print("n           Eyler        Runge–Kutta")
    for n in (8, 16, 32, 64, 128, 256):
        print(f"{n:3d}  {yechim(x, n, eyler=True):16.10g}  {yechim(x, n):16.10g}")


if __name__ == "__main__":
    x = 1.5
    print(f"Vaqt, soat: {x:g}")
    print(f"Hajm, m³: {hisobla(x):.10g}")
    tekshir(x)
    print("\nVaqt, soat  |  Hajm, m³")
    for qiymat in [0, 0.5, 1, 1.5, 2, 2.5, 3]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")

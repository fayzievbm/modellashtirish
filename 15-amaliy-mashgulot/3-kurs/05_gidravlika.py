"""15-amaliy mashg‘ulot, 5-misol. Gidravlik analogiyaning chiziqlilik chegarasi.

Kirish x — vaqt, min. Natija — sath, m.
Python 3 standart kutubxonasi yetarli.
"""
import math


BOSH = 4


def f(t, u):
    # Oxirgi qadamning oraliq qiymati nol chegarasidan pastga tushishi mumkin.
    return -0.4 * math.sqrt(max(u, 0.0))


def yechim(x, n=256, bosh=BOSH, eyler=False):
    if not isinstance(n, int) or n <= 0:
        raise ValueError("Qadamlar soni musbat butun son bo‘lsin.")
    if x < 0:
        raise ValueError("Yakuniy vaqt manfiy bo‘la olmaydi.")
    if bosh < 0:
        raise ValueError("Boshlang‘ich sath manfiy bo‘la olmaydi.")
    # √u(t) = √u(0) − 0.2t. Idish bo‘shagach sath nolda qoladi.
    if x >= 5 * math.sqrt(bosh):
        return 0.0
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
    return max(u, 0.0)


def hisobla(x):
    return yechim(x)


def tekshir(x):
    u = yechim(x)
    h, a = x / 8, f(0, BOSH)
    print(f"u′(0) = {a:.10g}")
    print(f"Eylerning birinchi qadami, h = {h:g}, u₁ = {BOSH + h*a:.10g}")
    aniq = max(math.sqrt(BOSH) - 0.2*x, 0)**2
    chiziqli = BOSH * math.exp(-0.2*x)
    print(f"Aniq sath (m) = {aniq:.10g}, eksponensial model (m) = {chiziqli:.10g}")
    print(f"Modellar farqi (m) = {chiziqli - aniq:.10g}")
    print("n           Eyler        Runge–Kutta")
    for n in (8, 16, 32, 64, 128, 256):
        print(f"{n:3d}  {yechim(x, n, eyler=True):16.10g}  {yechim(x, n):16.10g}")


if __name__ == "__main__":
    x = 3
    print(f"Vaqt, min: {x:g}")
    print(f"Sath, m: {hisobla(x):.10g}")
    tekshir(x)
    print("\nVaqt, min  |  Sath, m")
    for qiymat in [0, 1, 2, 3, 4, 5, 6]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")

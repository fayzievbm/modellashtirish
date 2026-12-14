"""3-amaliy mashg‘ulot, 3-misol. Zichligi o‘zgaruvchi qatlam bosimi.

Kirish x — chuqurlik, m. Natija — bosim, kPa.
Python 3 standart kutubxonasi yetarli.
"""
from math import exp


def f(t, x):
    return 9.81*(1+.08*(1-exp(-t)))


def integral(x, n=256, usul="Simpson"):
    if x < 0:
        raise ValueError("Chuqurlik manfiy bo‘la olmaydi.")
    a, b = 0,x
    if usul not in ("Simpson", "T", "Trapetsiya"):
        raise ValueError("Usul sifatida Simpson yoki T (trapetsiya) ni tanlang.")
    if not isinstance(n, int) or n <= 0 or (usul == "Simpson" and n % 2):
        raise ValueError("n musbat butun son bo‘lsin. Simpson usuli uchun juft n zarur.")
    h = (b-a)/n
    s = f(a, x) + f(b, x)
    for k in range(1, n):
        vazn = 4 if k % 2 and usul == "Simpson" else 2
        s += vazn * f(a+k*h, x)
    return h*s/(3 if usul == "Simpson" else 2)


def hisobla(x):
    return integral(x)


def tekshir(x):
    natija = hisobla(x)
    print(f"Bosim chegaralari (kPa) = [{9.81 * x:.10g}, {9.81 * 1.08 * x:.10g}]")
    print("n        Trapetsiya          Simpson")
    for n in (4, 8, 16, 32, 64, 256):
        print(f"{n:3d}  {integral(x, n, 'T'):16.10g}  {integral(x, n):16.10g}")
    print(f"Runge bahosi (S₁₆) = {abs(integral(x, 16) - integral(x, 8)) / 15:.6g}")


if __name__ == "__main__":
    x = 2
    print(f"Chuqurlik, m: {x:g}")
    print(f"Bosim, kPa: {hisobla(x):.10g}")
    tekshir(x)
    print("\nChuqurlik, m  |  Bosim, kPa")
    for qiymat in [0.5, 1, 1.5, 2, 2.5, 3, 3.5]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")

"""16-amaliy mashg‘ulot, 1-misol. O‘zgaruvchan tezlikda yo‘l bo‘yicha o‘rtacha.

Kirish x — notekislik. Natija — o‘rtacha sur’at, min/km.
Python 3 standart kutubxonasi yetarli.
"""
from math import cos, pi


def f(t, x):
    return 1/(1+x*cos(2*pi*t))


def integral(x, n=256, usul="Simpson"):
    if abs(x) >= 1:
        raise ValueError("Yo‘l davomida tezlik musbat bo‘lishi uchun |x| < 1 zarur.")
    a, b = 0,1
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
    print(f"O‘rtacha tezlik (km/soat) = {60 / natija:.10g}, vaqt (s) = {60 * natija:.10g}")
    print("n        Trapetsiya          Simpson")
    for n in (4, 8, 16, 32, 64, 256):
        print(f"{n:3d}  {integral(x, n, 'T'):16.10g}  {integral(x, n):16.10g}")
    print(f"Runge bahosi (S₁₆) = {abs(integral(x, 16) - integral(x, 8)) / 15:.6g}")


if __name__ == "__main__":
    x = 0.4
    print(f"Notekislik: {x:g}")
    print(f"O‘rtacha sur’at, min/km: {hisobla(x):.10g}")
    tekshir(x)
    print("\nNotekislik  |  O‘rtacha sur’at, min/km")
    for qiymat in [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")

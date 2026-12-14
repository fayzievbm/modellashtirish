"""9-amaliy mashg‘ulot, 4-misol. Notekis tor uchun Reley bahosi.

Kirish x — zichlik parametri. Natija — reley bahosi, 1/s².
Python 3 standart kutubxonasi yetarli.
"""
from math import cos, pi


def f(t, x):
    return 2*pi**2*cos(pi*t)**2/(1+x/2)


def integral(x, n=256, usul="Simpson"):
    if x <= -1:
        raise ValueError("Tor zichligi hamma nuqtada musbat bo‘lishi kerak.")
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
    print(f"Asosiy chastota kvadrati uchun yuqori chegara π²/(1+x/2) = {pi**2 / (1 + x/2):.10g}")
    print("n        Trapetsiya          Simpson")
    for n in (4, 8, 16, 32, 64, 256):
        print(f"{n:3d}  {integral(x, n, 'T'):16.10g}  {integral(x, n):16.10g}")
    print(f"Runge bahosi (S₁₆) = {abs(integral(x, 16) - integral(x, 8)) / 15:.6g}")


if __name__ == "__main__":
    x = 0.6
    print(f"Zichlik parametri: {x:g}")
    print(f"Reley bahosi, 1/s²: {hisobla(x):.10g}")
    tekshir(x)
    print("\nZichlik parametri  |  Reley bahosi, 1/s²")
    for qiymat in [0, 0.2, 0.4, 0.6, 0.8, 1, 1.2]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")

"""2-amaliy mashg‘ulot, 5-misol. Sarf grafigidan yig‘indi hajmga.

Kirish x — so‘nish, 1/soat. Natija — hajm, m³.
Python 3 standart kutubxonasi yetarli.
"""
import math


def f(t, x):
    return 10*math.exp(-x*t)*(1+.2*math.sin(math.pi*t))


def integral(x, n=256, usul="Simpson"):
    a, b = 0,4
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
    # x = 0 da tebranuvchi had ikki to‘liq davrda qisqaradi.
    hajm = 40 if x == 0 else -math.expm1(-4 * x) * (10 / x + 2 * math.pi / (x*x + math.pi**2))
    print(f"Aniq hajm (m³) = {hajm:.10g}")
    print("n        Trapetsiya          Simpson")
    for n in (4, 8, 16, 32, 64, 256):
        print(f"{n:3d}  {integral(x, n, 'T'):16.10g}  {integral(x, n):16.10g}")
    print(f"Runge bahosi (S₁₆) = {abs(integral(x, 16) - integral(x, 8)) / 15:.6g}")


if __name__ == "__main__":
    x = 0.4
    print(f"So‘nish, 1/soat: {x:g}")
    print(f"Hajm, m³: {hisobla(x):.10g}")
    tekshir(x)
    print("\nSo‘nish, 1/soat  |  Hajm, m³")
    for qiymat in [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")

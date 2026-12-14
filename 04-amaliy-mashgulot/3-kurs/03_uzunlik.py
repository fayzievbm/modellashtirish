"""4-amaliy mashg‘ulot, 3-misol. Sinov chizig‘ining uzunlik funksionali.

Kirish x — amplituda, m. Natija — uzunlik, m.
Python 3 standart kutubxonasi yetarli.
"""
import math


def f(t, x):
    return math.sqrt(1+(math.pi*x*math.cos(math.pi*t))**2)


def integral(x, n=256, usul="Simpson"):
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
    print(f"Jensen tengsizligi bo‘yicha yuqori chegara (m) = {math.sqrt(1 + (math.pi*x)**2/2):.10g}")
    print("n        Trapetsiya          Simpson")
    for n in (4, 8, 16, 32, 64, 256):
        print(f"{n:3d}  {integral(x, n, 'T'):16.10g}  {integral(x, n):16.10g}")
    print(f"Runge bahosi (S₁₆) = {abs(integral(x, 16) - integral(x, 8)) / 15:.6g}")


if __name__ == "__main__":
    x = 0.4
    print(f"Amplituda, m: {x:g}")
    print(f"Uzunlik, m: {hisobla(x):.10g}")
    tekshir(x)
    print("\nAmplituda, m  |  Uzunlik, m")
    for qiymat in [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")

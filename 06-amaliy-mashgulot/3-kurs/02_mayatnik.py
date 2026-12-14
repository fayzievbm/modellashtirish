"""6-amaliy mashg‘ulot, 2-misol. Katta amplitudali mayatnik davri.

Kirish x — amplituda, gradus. Natija — davr, s.
Python 3 standart kutubxonasi yetarli.
"""
from math import pi, radians, sin, sqrt


def f(t, x):
    return 4/sqrt(9.81)/sqrt(1-sin(radians(x)/2)**2*sin(t)**2)


def integral(x, n=256, usul="Simpson"):
    if not 0 <= x < 180:
        raise ValueError("Tebranish uchun amplituda 0 dan 180 gradusgacha, 180 dan kichik bo‘lsin.")
    a, b = 0,pi/2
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
    # x gradusda. Nisbiy xatoning maxraji katta amplitudadagi davr.
    t0 = 2 * pi / sqrt(9.81)
    print(f"Kichik burchak formulasi (s) = {t0:.10g}")
    print(f"Davrlar farqi (s) = {natija - t0:.10g}")
    print(f"Nisbiy xato = {100 * abs(natija - t0) / natija:.2f}%")
    print("n        Trapetsiya          Simpson")
    for n in (4, 8, 16, 32, 64, 256):
        print(f"{n:3d}  {integral(x, n, 'T'):16.10g}  {integral(x, n):16.10g}")
    print(f"Runge bahosi (S₁₆) = {abs(integral(x, 16) - integral(x, 8)) / 15:.6g}")


if __name__ == "__main__":
    x = 60
    print(f"Amplituda, gradus: {x:g}")
    print(f"Davr, s: {hisobla(x):.10g}")
    tekshir(x)
    print("\nAmplituda, gradus  |  Davr, s")
    for qiymat in [15, 30, 45, 60, 75, 90, 105]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")

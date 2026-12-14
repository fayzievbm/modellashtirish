"""5-amaliy mashg‘ulot, 3-misol. Taqsimlangan tezlik va impuls oqimi.

Kirish x — profil darajasi. Natija — impuls oqimi, N.
Python 3 standart kutubxonasi yetarli.
"""
import math


def f(t, x):
    return 2*math.pi*1000*.02**2*9*t*(1-t**x)**2


def integral(x, n=256, usul="Simpson"):
    if x <= 0:
        raise ValueError("Profil darajasi musbat bo‘lishi kerak.")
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
    ortacha = 3 * x / (x + 2)
    beta = natija / (1000 * math.pi * 0.02**2 * ortacha**2)
    print(f"O‘rtacha tezlik (m/s) = {ortacha:.10g}, impuls tuzatish koeffitsiyenti = {beta:.10g}")
    print("n        Trapetsiya          Simpson")
    for n in (4, 8, 16, 32, 64, 256):
        print(f"{n:3d}  {integral(x, n, 'T'):16.10g}  {integral(x, n):16.10g}")
    print(f"Runge bahosi (S₁₆) = {abs(integral(x, 16) - integral(x, 8)) / 15:.6g}")


if __name__ == "__main__":
    x = 4
    print(f"Profil darajasi: {x:g}")
    print(f"Impuls oqimi, N: {hisobla(x):.10g}")
    tekshir(x)
    print("\nProfil darajasi  |  Impuls oqimi, N")
    for qiymat in [1, 2, 3, 4, 5, 6, 7]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")

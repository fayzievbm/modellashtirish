"""9-amaliy mashg‘ulot, 4-misol. Notekis tor uchun Reley bahosi.

Kirish x — zichlik parametri. Natija — chastota kvadrati, 1/s².
Python 3 standart kutubxonasi yetarli.
"""
from math import cos, pi


def f(t, x):
    return 2*pi**2*cos(pi*t)**2/(1+x/2)


def integral(x, n=256, usul="Simpson"):
    a, b = 0,1
    if n <= 0 or n % 2:
        raise ValueError("Juft va musbat n tanlang")
    h = (b-a)/n
    s = f(a, x) + f(b, x)
    for k in range(1, n):
        vazn = 4 if k % 2 and usul == "Simpson" else 2
        s += vazn * f(a+k*h, x)
    return h*s/(3 if usul == "Simpson" else 2)


def hisobla(x):
    return integral(x)


def tekshir(x):
    for n in (4, 8, 16, 32, 64):
        print("n, trapetsiya, Simpson:", n, integral(x, n, "T"), integral(x, n))


if __name__ == "__main__":
    x = 0.6
    print(f"Zichlik parametri: {x:g}")
    print(f"Chastota kvadrati, 1/s²: {hisobla(x):.10g}")
    tekshir(x)
    print("\nZichlik parametri  |  Chastota kvadrati, 1/s²")
    for qiymat in [0, 0.2, 0.4, 0.6, 0.8, 1, 1.2]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")

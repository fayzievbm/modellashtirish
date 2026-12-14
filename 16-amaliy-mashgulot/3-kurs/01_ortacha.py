"""16-amaliy mashg‘ulot, 1-misol. O‘zgaruvchan tezlikda yo‘l bo‘yicha o‘rtacha.

Kirish x — notekislik. Natija — o‘rtacha sur’at, min/km.
Python 3 standart kutubxonasi yetarli.
"""
from math import cos, pi


def f(t, x):
    return 1/(1+x*cos(2*pi*t))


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
    x = 0.4
    print(f"Notekislik: {x:g}")
    print(f"O‘rtacha sur’at, min/km: {hisobla(x):.10g}")
    tekshir(x)
    print("\nNotekislik  |  O‘rtacha sur’at, min/km")
    for qiymat in [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")

"""3-amaliy mashg‘ulot, 3-misol. Zichligi o‘zgaruvchi qatlam bosimi.

Kirish x — chuqurlik, m. Natija — bosim, kpa.
Python 3 standart kutubxonasi yetarli.
"""
from math import exp


def f(t, x):
    return 9.81*(1+.08*(1-exp(-t)))


def integral(x, n=256, usul="Simpson"):
    a, b = 0,x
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
    x = 2
    print(f"Chuqurlik, m: {x:g}")
    print(f"Bosim, kPa: {hisobla(x):.10g}")
    tekshir(x)
    print("\nChuqurlik, m  |  Bosim, kPa")
    for qiymat in [0.5, 1, 1.5, 2, 2.5, 3, 3.5]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")

"""4-amaliy mashg‘ulot, 3-misol. Sinov chizig‘ining uzunlik funksionali.

Kirish x — amplituda, m. Natija — uzunlik, m.
Python 3 standart kutubxonasi yetarli.
"""
from math import cos, pi, sqrt


def f(t, x):
    return sqrt(1+(pi*x*cos(pi*t))**2)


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
    print(f"Amplituda, m: {x:g}")
    print(f"Uzunlik, m: {hisobla(x):.10g}")
    tekshir(x)
    print("\nAmplituda, m  |  Uzunlik, m")
    for qiymat in [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")

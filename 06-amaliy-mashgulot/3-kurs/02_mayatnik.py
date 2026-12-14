"""6-amaliy mashg‘ulot, 2-misol. Katta amplitudali mayatnik davri.

Kirish x — amplituda, gradus. Natija — davr, s.
Python 3 standart kutubxonasi yetarli.
"""
from math import pi, radians, sin, sqrt


def f(t, x):
    return 4/sqrt(9.81)/sqrt(1-sin(radians(x)/2)**2*sin(t)**2)


def integral(x, n=256, usul="Simpson"):
    a, b = 0,pi/2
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
    x = 60
    print(f"Amplituda, gradus: {x:g}")
    print(f"Davr, s: {hisobla(x):.10g}")
    tekshir(x)
    print("\nAmplituda, gradus  |  Davr, s")
    for qiymat in [15, 30, 45, 60, 75, 90, 105]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")

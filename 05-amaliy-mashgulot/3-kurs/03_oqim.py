"""5-amaliy mashg‘ulot, 3-misol. Taqsimlangan tezlik va impuls oqimi.

Kirish x — profil darajasi. Natija — impuls oqimi, n.
Python 3 standart kutubxonasi yetarli.
"""
from math import pi


def f(t, x):
    return 2*pi*1000*.02**2*9*t*(1-t**x)**2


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
    x = 4
    print(f"Profil darajasi: {x:g}")
    print(f"Impuls oqimi, N: {hisobla(x):.10g}")
    tekshir(x)
    print("\nProfil darajasi  |  Impuls oqimi, N")
    for qiymat in [1, 2, 3, 4, 5, 6, 7]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")

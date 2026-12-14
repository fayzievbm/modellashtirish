"""12-amaliy mashg‘ulot, 4-misol. Simmetrik tizimni yig‘indi va farqqa ajratish.

Kirish x — vaqt. Natija — birinchi indeks.
Python 3 standart kutubxonasi yetarli.
"""


BOSH = 1,.4


def f(t, u, v):
    return -.7*u+.2*v,.2*u-.7*v


def yechim(x, n=256, bosh=BOSH, eyler=False):
    """To‘rtinchi tartibli Runge–Kutta usuli yoki oshkor Eyler sxemasi."""
    u, v = bosh
    h = x / n
    for i in range(n):
        t = i*h
        a, b = f(t, u, v)
        if eyler:
            u, v = u + h*a, v + h*b
            continue
        c, d = f(t+h/2, u+h*a/2, v+h*b/2)
        e, g = f(t+h/2, u+h*c/2, v+h*d/2)
        k, m = f(t+h, u+h*e, v+h*g)
        u += h*(a+2*c+2*e+k)/6
        v += h*(b+2*d+2*g+m)/6
    return u, v


def hisobla(x):
    return yechim(x)[0]


def tekshir(x):
    for n in (8, 16, 32, 64, 128, 256):
        print("n, Eyler, RK4:", n, yechim(x, n, eyler=True), yechim(x, n))


if __name__ == "__main__":
    x = 3
    print(f"Vaqt: {x:g}")
    print(f"Birinchi indeks: {hisobla(x):.10g}")
    tekshir(x)
    print("\nVaqt  |  Birinchi indeks")
    for qiymat in [0, 1, 2, 3, 4, 5, 6]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")

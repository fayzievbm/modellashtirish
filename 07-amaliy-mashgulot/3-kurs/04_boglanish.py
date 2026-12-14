"""7-amaliy mashg‘ulot, 4-misol. Ichki kuchlar va nisbiy harakat.

Kirish x — vaqt, s. Natija — nisbiy siljish, m.
Python 3 standart kutubxonasi yetarli.
"""


BOSH = .2,0


def f(t, u, v):
    return v,-6*u-1.5*v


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
    x = 0.9
    print(f"Vaqt, s: {x:g}")
    print(f"Nisbiy siljish, m: {hisobla(x):.10g}")
    tekshir(x)
    print("\nVaqt, s  |  Nisbiy siljish, m")
    for qiymat in [0, 0.3, 0.6, 0.9, 1.2, 1.5, 1.8]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")

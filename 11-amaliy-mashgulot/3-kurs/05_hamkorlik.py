"""11-amaliy mashg‘ulot, 5-misol. Bir tomonlama foyda va kechikkan javob.

Kirish x — vaqt. Natija — birinchi tur zichligi.
Python 3 standart kutubxonasi yetarli.
"""


BOSH = .4,.2


def f(t, u, v):
    return u*(1-u+.5*v),.6*v*(1-v)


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
    print(f"Birinchi tur zichligi: {hisobla(x):.10g}")
    tekshir(x)
    print("\nVaqt  |  Birinchi tur zichligi")
    for qiymat in [0, 1, 2, 3, 4, 5, 6]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")

"""4-amaliy mashg‘ulot, 4-misol. Erkin chekkali funksional.

Kirish x — koordinata. Natija — ekstremal qiymati va ekstremal hosilasi.
Python 3 standart kutubxonasi yetarli.
"""
import math


BOSH = 1,-math.tanh(1)


def f(t, u, v):
    return v,u


def yechim(x, n=256, bosh=BOSH, eyler=False):
    """To‘rtinchi tartibli Runge–Kutta usuli yoki oshkor Eyler sxemasi."""
    if not isinstance(n, int) or n <= 0:
        raise ValueError("Qadamlar soni musbat butun son bo‘lsin.")
    if not 0 <= x <= 1:
        raise ValueError("Ekstremal [0, 1] kesmada aniqlangan.")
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
    """Grafikda birinchi komponent ishlatiladi. yechim(x) ikkala qiymatni beradi."""
    return yechim(x)[0]


def tekshir(x):
    u, v = yechim(x)
    print(f"Ekstremal hosilasi: {v:.10g}")
    a, b = f(0, *BOSH)
    h = x / 8
    print(f"Y′(0) = ({a:.10g}, {b:.10g})")
    print(f"Eylerning birinchi qadami, h = {h:g}, Y₁ = ({BOSH[0]+h*a:.10g}, {BOSH[1]+h*b:.10g})")
    print(f"Aniq ekstremal = {math.cosh(1 - x) / math.cosh(1):.10g}")
    print(f"J minimumi = {math.tanh(1):.10g}")
    print("n     Eyler (u, v)                     Runge–Kutta (u, v)")
    for n in (8, 16, 32, 64, 128, 256):
        eu, ev = yechim(x, n, eyler=True)
        ru, rv = yechim(x, n)
        print(f"{n:3d}   ({eu:.10g}, {ev:.10g})    ({ru:.10g}, {rv:.10g})")


if __name__ == "__main__":
    x = 0.6
    print(f"Koordinata: {x:g}")
    print(f"Ekstremal qiymati: {hisobla(x):.10g}")
    tekshir(x)
    print("\nKoordinata  |  Ekstremal qiymati")
    for qiymat in [0, 0.2, 0.4, 0.6, 0.8, 0.9, 1]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")

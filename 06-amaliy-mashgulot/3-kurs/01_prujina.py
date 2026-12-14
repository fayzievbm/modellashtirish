"""6-amaliy mashg‘ulot, 1-misol. Nochiziqli prujinada energiya yo‘qotilishi.

Kirish x — vaqt, s. Natija — siljish (m) va tezlik (m/s).
Python 3 standart kutubxonasi yetarli.
"""


BOSH = .4,0


def f(t, u, v):
    return v,-.4*v-4*u-10*u**3


def yechim(x, n=256, bosh=BOSH, eyler=False):
    """To‘rtinchi tartibli Runge–Kutta usuli yoki oshkor Eyler sxemasi."""
    if not isinstance(n, int) or n <= 0:
        raise ValueError("Qadamlar soni musbat butun son bo‘lsin.")
    if x < 0:
        raise ValueError("Yakuniy vaqt manfiy bo‘la olmaydi.")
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
    print(f"Tezlik (m/s): {v:.10g}")
    a, b = f(0, *BOSH)
    h = x / 8
    print(f"Y′(0) = ({a:.10g}, {b:.10g})")
    print(f"Eylerning birinchi qadami, h = {h:g}, Y₁ = ({BOSH[0]+h*a:.10g}, {BOSH[1]+h*b:.10g})")
    def energiya(s, tezlik):
        return tezlik**2 / 2 + 2 * s**2 + 2.5 * s**4

    e0, e = energiya(*BOSH), energiya(u, v)
    print(f"Dastlabki energiya (J) = {e0:.10g}, oxirgi energiya (J) = {e:.10g}")
    print(f"Energiya yo‘qotilishi (J) = {e0 - e:.10g}")
    print("n     Eyler (u, v)                     Runge–Kutta (u, v)")
    for n in (8, 16, 32, 64, 128, 256):
        eu, ev = yechim(x, n, eyler=True)
        ru, rv = yechim(x, n)
        print(f"{n:3d}   ({eu:.10g}, {ev:.10g})    ({ru:.10g}, {rv:.10g})")


if __name__ == "__main__":
    x = 0.75
    print(f"Vaqt, s: {x:g}")
    print(f"Siljish (m): {hisobla(x):.10g}")
    tekshir(x)
    print("\nVaqt, s  |  Siljish, m")
    for qiymat in [0, 0.25, 0.5, 0.75, 1, 1.25, 1.5]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")

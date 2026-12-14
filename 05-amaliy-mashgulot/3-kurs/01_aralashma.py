"""5-amaliy mashg‘ulot, 1-misol. O‘zgaruvchi hajmda massa balansi.

Kirish x — vaqt, min. Natija — tuz massasi, g.
Python 3 standart kutubxonasi yetarli.
"""


BOSH = 200


def f(t, u):
    return 6-2*u/(50+t)


def yechim(x, n=256, bosh=BOSH, eyler=False):
    if not isinstance(n, int) or n <= 0:
        raise ValueError("Qadamlar soni musbat butun son bo‘lsin.")
    if x < 0:
        raise ValueError("Yakuniy vaqt manfiy bo‘la olmaydi.")
    u, h = bosh, x/n
    for i in range(n):
        t = i*h
        a = f(t, u)
        if eyler:
            u += h*a
            continue
        b = f(t+h/2, u+h*a/2)
        c = f(t+h/2, u+h*b/2)
        d = f(t+h, u+h*c)
        u += h*(a+2*b+2*c+d)/6
    return u


def hisobla(x):
    return yechim(x)


def tekshir(x):
    u = yechim(x)
    h, a = x / 8, f(0, BOSH)
    print(f"u′(0) = {a:.10g}")
    print(f"Eylerning birinchi qadami, h = {h:g}, u₁ = {BOSH + h*a:.10g}")
    hajm = 50 + x
    print(f"Aniq massa (g) = {2 * hajm + 250000 / hajm**2:.10g}")
    print(f"Konsentratsiya (g/l) = {u / hajm:.10g}")
    print("n           Eyler        Runge–Kutta")
    for n in (8, 16, 32, 64, 128, 256):
        print(f"{n:3d}  {yechim(x, n, eyler=True):16.10g}  {yechim(x, n):16.10g}")


if __name__ == "__main__":
    x = 15
    print(f"Vaqt, min: {x:g}")
    print(f"Tuz massasi, g: {hisobla(x):.10g}")
    tekshir(x)
    print("\nVaqt, min  |  Tuz massasi, g")
    for qiymat in [0, 5, 10, 15, 20, 25, 30]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")

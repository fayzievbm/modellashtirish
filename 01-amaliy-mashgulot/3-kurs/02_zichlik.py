"""1-amaliy mashg‘ulot, 2-misol. Cheklangan resurs va doimiy chiqim.

Kirish x — vaqt, yil. Natija — kutiladigan son.
Python 3 standart kutubxonasi yetarli.
"""


BOSH = 120


def f(t, u):
    return 0.6*u*(1-u/600)-50


def yechim(x, n=256, bosh=BOSH, eyler=False):
    if not isinstance(n, int) or n <= 0:
        raise ValueError("Qadamlar soni musbat butun son bo‘lsin.")
    if x < 0:
        raise ValueError("Yakuniy vaqt manfiy bo‘la olmaydi.")
    if bosh < 0:
        raise ValueError("Boshlang‘ich son manfiy bo‘la olmaydi.")
    u, h = bosh, x/n
    for i in range(n):
        if u <= 0:
            return 0.0
        t = i*h
        a = f(t, u)
        if eyler:
            u += h*a
            continue
        b = f(t+h/2, u+h*a/2)
        c = f(t+h/2, u+h*b/2)
        d = f(t+h, u+h*c)
        u += h*(a+2*b+2*c+d)/6
    return max(u, 0.0)


def hisobla(x):
    return yechim(x)


def tekshir(x):
    u = yechim(x)
    h, a = x / 8, f(0, BOSH)
    print(f"u′(0) = {a:.10g}")
    print(f"Eylerning birinchi qadami, h = {h:g}, u₁ = {BOSH + h*a:.10g}")
    print(f"Muvozanat qiymatlari 100 va 500 bosh. Oxirgi o‘sish sur’ati (bosh/yil) = {f(x, u):.10g}")
    print("n           Eyler        Runge–Kutta")
    for n in (8, 16, 32, 64, 128, 256):
        print(f"{n:3d}  {yechim(x, n, eyler=True):16.10g}  {yechim(x, n):16.10g}")


if __name__ == "__main__":
    x = 3
    print(f"Vaqt, yil: {x:g}")
    print(f"Kutiladigan son: {hisobla(x):.10g}")
    tekshir(x)
    print("\nVaqt, yil  |  Kutiladigan son")
    for qiymat in [0, 1, 2, 3, 4, 5, 6]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")

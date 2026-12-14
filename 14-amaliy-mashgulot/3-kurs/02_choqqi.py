"""14-amaliy mashg‘ulot, 2-misol. Faza egri chizig‘i va maksimal ulush.

Kirish x — moyil ulush. Natija — faol ulush.
Python 3 standart kutubxonasi yetarli.
"""


def f(t, x):
    return .04+(x-.96)*(-1+1/(3*(.96+(x-.96)*t)))


def integral(x, n=256, usul="Simpson"):
    if not 0 < x <= 0.96:
        raise ValueError("Moyil ulush 0 dan katta va 0.96 dan oshmasligi kerak.")
    a, b = 0,1
    if usul not in ("Simpson", "T", "Trapetsiya"):
        raise ValueError("Usul sifatida Simpson yoki T (trapetsiya) ni tanlang.")
    if not isinstance(n, int) or n <= 0 or (usul == "Simpson" and n % 2):
        raise ValueError("n musbat butun son bo‘lsin. Simpson usuli uchun juft n zarur.")
    h = (b-a)/n
    s = f(a, x) + f(b, x)
    for k in range(1, n):
        vazn = 4 if k % 2 and usul == "Simpson" else 2
        s += vazn * f(a+k*h, x)
    return h*s/(3 if usul == "Simpson" else 2)


def hisobla(x):
    return integral(x)


def tekshir(x):
    natija = hisobla(x)
    s_max = 1 / 3
    i_max = integral(s_max)
    print(f"Cho‘qqida S = {s_max:.10g}, I = {i_max:.10g}, R = {1 - s_max - i_max:.10g}")
    print(f"Maksimal faol ulush = {100 * i_max:.2f}%")
    print("n        Trapetsiya          Simpson")
    for n in (4, 8, 16, 32, 64, 256):
        print(f"{n:3d}  {integral(x, n, 'T'):16.10g}  {integral(x, n):16.10g}")
    print(f"Runge bahosi (S₁₆) = {abs(integral(x, 16) - integral(x, 8)) / 15:.6g}")


if __name__ == "__main__":
    x = 1/3
    print(f"Moyil ulush: {x:g}")
    print(f"Faol ulush: {hisobla(x):.10g}")
    tekshir(x)
    print("\nMoyil ulush  |  Faol ulush")
    for qiymat in [0.1, 0.17, 0.25, 1/3, 0.5, 0.7, 0.9]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")

"""14-amaliy mashg‘ulot, 2-misol. Faza egri chizig‘i va maksimal ulush.

Kirish x — moyil ulush. Natija — faol ulush.
Python 3 standart kutubxonasi yetarli.
"""


def f(t, x):
    return .04+(x-.96)*(-1+1/(3*(.96+(x-.96)*t)))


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
    x = 0.3333333333333333
    print(f"Moyil ulush: {x:g}")
    print(f"Faol ulush: {hisobla(x):.10g}")
    tekshir(x)
    print("\nMoyil ulush  |  Faol ulush")
    for qiymat in [0.1, 0.17, 0.25, 0.3333333333333333, 0.5, 0.7, 0.9]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")

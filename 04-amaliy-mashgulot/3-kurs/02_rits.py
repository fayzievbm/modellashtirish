"""4-amaliy mashg‘ulot, 2-misol. Rits usulida ikkita erkin parametr.

Kirish x — yuk parametri. Natija — birinchi koeffitsiyent.
Python 3 standart kutubxonasi yetarli.
"""


def sistema(x):
    # Birinchi va ikkinchi tenglama koeffitsiyentlari, so‘ng o‘ng tomon.
    return 1/3,1/6,1/6,2/15,x/12,x/20


def yechim(x):
    a, b, c, d, p, q = sistema(x)
    D = a*d - b*c
    if abs(D) < 1e-13:
        raise ValueError("Sistema yagona yechimga ega emas")
    return (p*d - b*q)/D, (a*q - p*c)/D


def hisobla(x):
    return yechim(x)[0]


def tekshir(x):
    u, v = yechim(x)
    a, b, c, d, p, q = sistema(x)
    print("Ikkinchi noma’lum:", v)
    print("Qoldiqlar:", a*u + b*v - p, c*u + d*v - q)


if __name__ == "__main__":
    x = 4
    print(f"Yuk parametri: {x:g}")
    print(f"Birinchi koeffitsiyent: {hisobla(x):.10g}")
    tekshir(x)
    print("\nYuk parametri  |  Birinchi koeffitsiyent")
    for qiymat in [1, 2, 3, 4, 5, 6, 7]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")

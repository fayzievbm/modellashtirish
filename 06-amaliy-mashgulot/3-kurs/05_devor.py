"""6-amaliy mashg‘ulot, 5-misol. Ikki tugunli devor va ichki manba.

Kirish x — manba, w. Natija — birinchi tugun, °c.
Python 3 standart kutubxonasi yetarli.
"""


def sistema(x):
    # Birinchi va ikkinchi tenglama koeffitsiyentlari, so‘ng o‘ng tomon.
    return 5,-2,-2,6,240+x,80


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
    x = 12
    print(f"Manba, W: {x:g}")
    print(f"Birinchi tugun, °C: {hisobla(x):.10g}")
    tekshir(x)
    print("\nManba, W  |  Birinchi tugun, °C")
    for qiymat in [0, 4, 8, 12, 16, 20, 24]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")

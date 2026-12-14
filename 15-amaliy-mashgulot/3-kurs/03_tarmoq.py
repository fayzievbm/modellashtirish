"""15-amaliy mashg‘ulot, 3-misol. Issiqlik va elektr tarmoqlarida tugun usuli.

Kirish x — bog‘lanish, w/k. Natija — birinchi harorat, °c.
Python 3 standart kutubxonasi yetarli.
"""


def sistema(x):
    # Birinchi va ikkinchi tenglama koeffitsiyentlari, so‘ng o‘ng tomon.
    return 3+x,-x,-x,2+x,270,40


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
    x = 2
    print(f"Bog‘lanish, W/K: {x:g}")
    print(f"Birinchi harorat, °C: {hisobla(x):.10g}")
    tekshir(x)
    print("\nBog‘lanish, W/K  |  Birinchi harorat, °C")
    for qiymat in [0.5, 1, 1.5, 2, 2.5, 3, 3.5]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")

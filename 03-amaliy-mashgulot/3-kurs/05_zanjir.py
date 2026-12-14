"""3-amaliy mashg‘ulot, 5-misol. Tugun potensiallari va Kirxgof qonuni.

Kirish x — o‘tkazuvchanlik, s. Natija — potensial, v.
Python 3 standart kutubxonasi yetarli.
"""


def sistema(x):
    # Birinchi va ikkinchi tenglama koeffitsiyentlari, so‘ng o‘ng tomon.
    return 2+x,-x,-x,1+x,6,1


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
    x = 0.8
    print(f"O‘tkazuvchanlik, S: {x:g}")
    print(f"Potensial, V: {hisobla(x):.10g}")
    tekshir(x)
    print("\nO‘tkazuvchanlik, S  |  Potensial, V")
    for qiymat in [0.2, 0.4, 0.6, 0.8, 1, 1.2, 1.4]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")

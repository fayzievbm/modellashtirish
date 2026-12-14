"""11-amaliy mashg‘ulot, 1-misol. Birga yashash muvozanati.

Kirish x — raqobat koeffitsiyenti. Natija — birinchi tur zichligi.
Python 3 standart kutubxonasi yetarli.
"""


def sistema(x):
    # Birinchi va ikkinchi tenglama koeffitsiyentlari, so‘ng o‘ng tomon.
    return 1,x,.25,1,100,80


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
    x = 0.4
    print(f"Raqobat koeffitsiyenti: {x:g}")
    print(f"Birinchi tur zichligi: {hisobla(x):.10g}")
    tekshir(x)
    print("\nRaqobat koeffitsiyenti  |  Birinchi tur zichligi")
    for qiymat in [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")

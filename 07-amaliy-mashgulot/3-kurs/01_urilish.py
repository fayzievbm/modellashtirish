"""7-amaliy mashg‘ulot, 1-misol. Qisman elastik urilish va energiya yo‘qotilishi.

Kirish x — tiklanish koeffitsiyenti. Natija — birinchi tezlik, m/s.
Python 3 standart kutubxonasi yetarli.
"""


def sistema(x):
    # Birinchi va ikkinchi tenglama koeffitsiyentlari, so‘ng o‘ng tomon.
    return 3,2,-1,1,10,5*x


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
    x = 0.6
    print(f"Tiklanish koeffitsiyenti: {x:g}")
    print(f"Birinchi tezlik, m/s: {hisobla(x):.10g}")
    tekshir(x)
    print("\nTiklanish koeffitsiyenti  |  Birinchi tezlik, m/s")
    for qiymat in [0, 0.2, 0.4, 0.6, 0.7, 0.8, 1]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")

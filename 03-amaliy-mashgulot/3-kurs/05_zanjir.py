"""3-amaliy mashg‘ulot, 5-misol. Tugun potensiallari va Kirxgof qonuni.

Kirish x — o‘tkazuvchanlik, S. Natija — birinchi potensial (V) va ikkinchi potensial (V).
Python 3 standart kutubxonasi yetarli.
"""


def sistema(x):
    if x < 0:
        raise ValueError("O‘tkazuvchanlik manfiy bo‘la olmaydi.")
    # Birinchi va ikkinchi tenglama koeffitsiyentlari, so‘ng o‘ng tomon.
    return 2+x,-x,-x,1+x,6,1


def yechim(x):
    a, b, c, d, p, q = sistema(x)
    D = a*d - b*c
    if abs(D) < 1e-13:
        raise ValueError("Sistema yagona yechimga ega emas")
    return (p*d - b*q)/D, (a*q - p*c)/D


def hisobla(x):
    """Grafikda birinchi komponent ishlatiladi. yechim(x) ikkala qiymatni beradi."""
    return yechim(x)[0]


def tekshir(x):
    u, v = yechim(x)
    a, b, c, d, p, q = sistema(x)
    print(f"Ikkinchi potensial (V): {v:.10g}")
    print(f"Yerga oqadigan toklar yig‘indisi (A) = {2*u + v:.10g}")
    print(f"D = {a*d-b*c:.10g}, Dᵤ = {p*d-b*q:.10g}, Dᵥ = {a*q-p*c:.10g}")
    print(f"Tenglamalar qoldiqlari = {a*u+b*v-p:.3g}, {c*u+d*v-q:.3g}")


if __name__ == "__main__":
    x = 0.8
    print(f"O‘tkazuvchanlik, S: {x:g}")
    print(f"Birinchi potensial (V): {hisobla(x):.10g}")
    tekshir(x)
    print("\nO‘tkazuvchanlik, S  |  Birinchi potensial, V")
    for qiymat in [0.2, 0.4, 0.6, 0.8, 1, 1.2, 1.4]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")

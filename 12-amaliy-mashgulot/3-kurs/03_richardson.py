"""12-amaliy mashg‘ulot, 3-misol. Richardson modelida o‘lchovsiz indekslar.

Kirish x — tashqi had. Natija — birinchi indeks va ikkinchi indeks.
Python 3 standart kutubxonasi yetarli.
"""


def sistema(x):
    # Birinchi va ikkinchi tenglama koeffitsiyentlari, so‘ng o‘ng tomon.
    return .8,-.2,-.3,.9,x,.3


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
    print(f"Ikkinchi indeks: {v:.10g}")
    print(f"Dinamika matritsasining izi = {-a-d:.10g}, determinanti = {a*d - b*c:.10g}")
    print(f"D = {a*d-b*c:.10g}, Dᵤ = {p*d-b*q:.10g}, Dᵥ = {a*q-p*c:.10g}")
    print(f"Tenglamalar qoldiqlari = {a*u+b*v-p:.3g}, {c*u+d*v-q:.3g}")


if __name__ == "__main__":
    x = 0.4
    print(f"Tashqi had: {x:g}")
    print(f"Birinchi indeks: {hisobla(x):.10g}")
    tekshir(x)
    print("\nTashqi had  |  Birinchi indeks")
    for qiymat in [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")

"""8-amaliy mashg‘ulot, 3-misol. Bog‘langan koordinatalar va massa matritsasi.

Kirish x — bog‘lanish. Natija — birinchi tezlanish q″ va ikkinchi tezlanish s″.
Python 3 standart kutubxonasi yetarli.
"""


def sistema(x):
    if abs(x) >= 2**0.5:
        raise ValueError("Massa matritsasi musbat aniqlangan bo‘lishi uchun |x| < √2 zarur.")
    # Birinchi va ikkinchi tenglama koeffitsiyentlari, so‘ng o‘ng tomon.
    return 2,x,x,1,-3,2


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
    print(f"Ikkinchi tezlanish s″: {v:.10g}")
    print(f"Massa matritsasi determinanti = {2 - x*x:.10g}")
    print(f"D = {a*d-b*c:.10g}, Dᵤ = {p*d-b*q:.10g}, Dᵥ = {a*q-p*c:.10g}")
    print(f"Tenglamalar qoldiqlari = {a*u+b*v-p:.3g}, {c*u+d*v-q:.3g}")


if __name__ == "__main__":
    x = 0.4
    print(f"Bog‘lanish: {x:g}")
    print(f"Birinchi tezlanish q″: {hisobla(x):.10g}")
    tekshir(x)
    print("\nBog‘lanish  |  Birinchi tezlanish")
    for qiymat in [0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")

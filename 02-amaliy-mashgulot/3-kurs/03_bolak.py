"""2-amaliy mashg‘ulot, 3-misol. Bo‘lakli tarifning uzluksizligi.

Kirish x — chegara, m³. Natija — dastlabki va ortiqcha sarf stavkalari (ming so‘m/m³).
Python 3 standart kutubxonasi yetarli.
"""


def sistema(x):
    # 3 va 12 m³ iste’mol. Har satrda ortiqcha sarf, so‘ng limit ichidagi sarf.
    if not 0 < x < 12:
        raise ValueError("0 < x < 12 zarur. Aks holda ikkala stavka aniqlanmaydi.")
    if x < 15 / 14:
        raise ValueError("Bu limitda birinchi stavka manfiy bo‘ladi. Tarifni tekshiring.")
    return 12 - x, x, max(3 - x, 0), min(3, x), 51, 9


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
    # Sistema ustunlari (u, v), tarif pog‘onalari esa (v, u) tartibida.
    print(f"Dastlabki {x:g} m³ uchun {v:.10g}, ortiqcha qism uchun {u:.10g} ming so‘m/m³")
    print(f"D = {a*d-b*c:.10g}, Dᵤ = {p*d-b*q:.10g}, Dᵥ = {a*q-p*c:.10g}")
    print(f"Tenglamalar qoldiqlari = {a*u+b*v-p:.3g}, {c*u+d*v-q:.3g}")


if __name__ == "__main__":
    x = 7
    print(f"Chegara, m³: {x:g}")
    print(f"Ikkinchi stavka (ming so‘m/m³): {hisobla(x):.10g}")
    tekshir(x)
    print("\nChegara, m³  |  Ikkinchi stavka, ming so‘m/m³")
    for qiymat in [4, 5, 6, 7, 8, 9, 10]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")

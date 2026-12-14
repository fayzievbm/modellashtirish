"""13-amaliy mashg‘ulot, 1-misol. Kurno duopoliyasida muvozanat.

Kirish x — birinchi xarajat. Natija — birinchi korxona hajmi va ikkinchi korxona hajmi.
Python 3 standart kutubxonasi yetarli.
"""


def sistema(x):
    if x < 0:
        raise ValueError("Birlik xarajat manfiy bo‘la olmaydi.")
    # Birinchi va ikkinchi tenglama koeffitsiyentlari, so‘ng o‘ng tomon.
    return 2,1,1,2,100-x,80


def yechim(x):
    # Raqib yolg‘iz ishlab chiqarsa, v = (100 - 20)/2 = 40.
    if x >= 60:
        return 0.0, 40.0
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
    print(f"Ikkinchi korxona hajmi: {v:.10g}")
    narx = 100 - u - v
    print(f"Muvozanat narxi = {narx:.10g}, birinchi korxona foydasi = {(narx-x)*u:.10g}")
    if x >= 60:
        print("Chegaraviy muvozanat. Birinchi korxonaning kirishdan foydasi yo‘q.")
        print(f"Birinchi korxonaning chegaraviy foydasi = {p-v:.10g}")
        return
    print(f"D = {a*d-b*c:.10g}, Dᵤ = {p*d-b*q:.10g}, Dᵥ = {a*q-p*c:.10g}")
    print(f"Tenglamalar qoldiqlari = {a*u+b*v-p:.3g}, {c*u+d*v-q:.3g}")


if __name__ == "__main__":
    x = 25
    print(f"Birinchi xarajat: {x:g}")
    print(f"Birinchi korxona hajmi: {hisobla(x):.10g}")
    tekshir(x)
    print("\nBirinchi xarajat  |  Birinchi hajm")
    for qiymat in [10, 15, 20, 25, 30, 35, 40]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")

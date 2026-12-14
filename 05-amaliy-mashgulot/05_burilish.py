"""5-amaliy mashg‘ulot. 5-misol. Oqimning to‘g‘ri burchakka burilishi.

Kirish kattaligi x — massa sarfi, kg/s.
Hisoblanadigan y — kuch moduli, n.
Faqat Python 3 standart kutubxonasi kerak.
"""
from math import cos, sin, tan, exp, log, pi, sqrt, radians, acos, atan, ceil, floor


def hisobla(x):
    """Oqimning to‘g‘ri burchakka burilishi. Massa sarfi, kg/s berilganda natijani hisoblaydi."""
    return sqrt(2)*3*x


if __name__ == "__main__":
    # Avval qo‘llanmadagi qiymatni tekshiramiz.
    x = 4
    y = hisobla(x)
    print(f"Massa sarfi, kg/s: {x:g}")
    print(f"Kuch moduli, N: {y:.8g}")
    # Taqqoslash uchun grafikdagi yettita qiymat.
    print("\nMassa sarfi, kg/s  |  Kuch moduli, N")
    for qiymat in [1, 2, 3, 4, 5, 6, 7]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.8g}")

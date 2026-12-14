"""9-amaliy mashg‘ulot. 5-misol. Mahkamlangan torning asosiy toni.

Kirish kattaligi x — taranglik, n.
Hisoblanadigan y — chastota, hz.
Faqat Python 3 standart kutubxonasi kerak.
"""
from math import cos, sin, tan, exp, log, pi, sqrt, radians, acos, atan, ceil, floor


def hisobla(x):
    """Mahkamlangan torning asosiy toni. Taranglik, N berilganda natijani hisoblaydi."""
    return sqrt(x/0.01)/3


if __name__ == "__main__":
    # Avval qo‘llanmadagi qiymatni tekshiramiz.
    x = 36
    y = hisobla(x)
    print(f"Taranglik, N: {x:g}")
    print(f"Chastota, Hz: {y:.8g}")
    # Taqqoslash uchun grafikdagi yettita qiymat.
    print("\nTaranglik, N  |  Chastota, Hz")
    for qiymat in [9, 16, 25, 36, 49, 64, 81]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.8g}")

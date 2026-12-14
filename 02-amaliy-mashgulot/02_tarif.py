"""2-amaliy mashg‘ulot. 2-misol. Ikki kuzatuvdan tarifni topish.

Kirish kattaligi x — masofa, km.
Hisoblanadigan y — to‘lov, so‘m.
Faqat Python 3 standart kutubxonasi kerak.
"""
from math import cos, sin, tan, exp, log, pi, sqrt, radians, acos, atan, ceil, floor


def hisobla(x):
    """Ikki kuzatuvdan tarifni topish. Masofa, km berilganda natijani hisoblaydi."""
    a=(22000-10000)/(8-2)
    return 10000+a*(x-2)


if __name__ == "__main__":
    # Avval qo‘llanmadagi qiymatni tekshiramiz.
    x = 6
    y = hisobla(x)
    print(f"Masofa, km: {x:g}")
    print(f"To‘lov, so‘m: {y:.8g}")
    # Taqqoslash uchun grafikdagi yettita qiymat.
    print("\nMasofa, km  |  To‘lov, so‘m")
    for qiymat in [0, 2, 4, 6, 8, 10, 12]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.8g}")

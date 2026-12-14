"""4-amaliy mashg‘ulot. 4-misol. Qaytish nuqtasini tanlash.

Kirish kattaligi x — gorizontal masofa, m.
Hisoblanadigan y — nuqta koordinatasi, m.
Faqat Python 3 standart kutubxonasi kerak.
"""
from math import cos, sin, tan, exp, log, pi, sqrt, radians, acos, atan, ceil, floor


def hisobla(x):
    """Qaytish nuqtasini tanlash. Gorizontal masofa, m berilganda natijani hisoblaydi."""
    return 2*x/(2+6)


if __name__ == "__main__":
    # Avval qo‘llanmadagi qiymatni tekshiramiz.
    x = 8
    y = hisobla(x)
    print(f"Gorizontal masofa, m: {x:g}")
    print(f"Nuqta koordinatasi, m: {y:.8g}")
    # Taqqoslash uchun grafikdagi yettita qiymat.
    print("\nGorizontal masofa, m  |  Nuqta koordinatasi, m")
    for qiymat in [2, 4, 6, 8, 10, 12, 14]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.8g}")

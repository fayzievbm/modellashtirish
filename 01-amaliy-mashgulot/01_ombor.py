"""1-amaliy mashg‘ulot. 1-misol. Ombordagi un zaxirasi.

Kirish kattaligi x — vaqt, kun.
Hisoblanadigan y — qoldiq, kg.
Faqat Python 3 standart kutubxonasi kerak.
"""
from math import cos, sin, tan, exp, log, pi, sqrt, radians, acos, atan, ceil, floor


def hisobla(x):
    """Ombordagi un zaxirasi. Vaqt, kun berilganda natijani hisoblaydi."""
    return 360+(25-55)*x


if __name__ == "__main__":
    # Avval qo‘llanmadagi qiymatni tekshiramiz.
    x = 3
    y = hisobla(x)
    print(f"Vaqt, kun: {x:g}")
    print(f"Qoldiq, kg: {y:.8g}")
    # Taqqoslash uchun grafikdagi yettita qiymat.
    print("\nVaqt, kun  |  Qoldiq, kg")
    for qiymat in [0, 1, 2, 3, 4, 5, 6]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.8g}")

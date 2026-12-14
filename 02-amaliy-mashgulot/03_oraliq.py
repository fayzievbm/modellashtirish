"""2-amaliy mashg‘ulot. 3-misol. Datchik jadvalida yetishmagan qiymat.

Kirish kattaligi x — vaqt, min.
Hisoblanadigan y — harorat, °c.
Faqat Python 3 standart kutubxonasi kerak.
"""
from math import cos, sin, tan, exp, log, pi, sqrt, radians, acos, atan, ceil, floor


def hisobla(x):
    """Datchik jadvalida yetishmagan qiymat. Vaqt, min berilganda natijani hisoblaydi."""
    return 18+(42-18)*x/12


if __name__ == "__main__":
    # Avval qo‘llanmadagi qiymatni tekshiramiz.
    x = 6
    y = hisobla(x)
    print(f"Vaqt, min: {x:g}")
    print(f"Harorat, °C: {y:.8g}")
    # Taqqoslash uchun grafikdagi yettita qiymat.
    print("\nVaqt, min  |  Harorat, °C")
    for qiymat in [0, 2, 4, 6, 8, 10, 12]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.8g}")

"""5-amaliy mashg‘ulot. 1-misol. Idishdagi suv miqdori.

Kirish kattaligi x — vaqt, min.
Hisoblanadigan y — hajm, litr.
Faqat Python 3 standart kutubxonasi kerak.
"""
from math import cos, sin, tan, exp, log, pi, sqrt, radians, acos, atan, ceil, floor


def hisobla(x):
    """Idishdagi suv miqdori. Vaqt, min berilganda natijani hisoblaydi."""
    return 50+(9-4)*x


if __name__ == "__main__":
    # Avval qo‘llanmadagi qiymatni tekshiramiz.
    x = 6
    y = hisobla(x)
    print(f"Vaqt, min: {x:g}")
    print(f"Hajm, litr: {y:.8g}")
    # Taqqoslash uchun grafikdagi yettita qiymat.
    print("\nVaqt, min  |  Hajm, litr")
    for qiymat in [0, 2, 4, 6, 8, 10, 12]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.8g}")

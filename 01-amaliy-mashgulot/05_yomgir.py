"""1-amaliy mashg‘ulot. 5-misol. Yomg‘ir suvini yig‘ish.

Kirish kattaligi x — yog‘in, mm.
Hisoblanadigan y — yig‘ilgan suv, litr.
Faqat Python 3 standart kutubxonasi kerak.
"""
from math import cos, sin, tan, exp, log, pi, sqrt, radians, acos, atan, ceil, floor


def hisobla(x):
    """Yomg‘ir suvini yig‘ish. Yog‘in, mm berilganda natijani hisoblaydi."""
    return 0.75*80*x


if __name__ == "__main__":
    # Avval qo‘llanmadagi qiymatni tekshiramiz.
    x = 6
    y = hisobla(x)
    print(f"Yog‘in, mm: {x:g}")
    print(f"Yig‘ilgan suv, litr: {y:.8g}")
    # Taqqoslash uchun grafikdagi yettita qiymat.
    print("\nYog‘in, mm  |  Yig‘ilgan suv, litr")
    for qiymat in [0, 2, 4, 6, 8, 10, 12]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.8g}")

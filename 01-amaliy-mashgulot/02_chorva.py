"""1-amaliy mashg‘ulot. 2-misol. Chorva sonining yillik o‘sishi.

Kirish kattaligi x — vaqt, yil.
Hisoblanadigan y — kutiladigan son, bosh.
Faqat Python 3 standart kutubxonasi kerak.
"""
from math import cos, sin, tan, exp, log, pi, sqrt, radians, acos, atan, ceil, floor


def hisobla(x):
    """Chorva sonining yillik o‘sishi. Vaqt, yil berilganda natijani hisoblaydi."""
    son=500
    for _ in range(x):
        son*=1.1
    return son


if __name__ == "__main__":
    # Avval qo‘llanmadagi qiymatni tekshiramiz.
    x = 3
    y = hisobla(x)
    print(f"Vaqt, yil: {x:g}")
    print(f"Kutiladigan son, bosh: {y:.8g}")
    # Taqqoslash uchun grafikdagi yettita qiymat.
    print("\nVaqt, yil  |  Kutiladigan son, bosh")
    for qiymat in [0, 1, 2, 3, 4, 5, 6]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.8g}")

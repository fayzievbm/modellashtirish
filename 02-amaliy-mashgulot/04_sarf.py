"""2-amaliy mashg‘ulot. 4-misol. Pog‘onali to‘lov modeli.

Kirish kattaligi x — sarf, m³.
Hisoblanadigan y — to‘lov, so‘m.
Faqat Python 3 standart kutubxonasi kerak.
"""
from math import cos, sin, tan, exp, log, pi, sqrt, radians, acos, atan, ceil, floor


def hisobla(x):
    """Pog‘onali to‘lov modeli. Sarf, m³ berilganda natijani hisoblaydi."""
    return 1000*min(x,6)+1500*max(0,x-6)


if __name__ == "__main__":
    # Avval qo‘llanmadagi qiymatni tekshiramiz.
    x = 8
    y = hisobla(x)
    print(f"Sarf, m³: {x:g}")
    print(f"To‘lov, so‘m: {y:.8g}")
    # Taqqoslash uchun grafikdagi yettita qiymat.
    print("\nSarf, m³  |  To‘lov, so‘m")
    for qiymat in [2, 4, 6, 8, 10, 12, 14]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.8g}")

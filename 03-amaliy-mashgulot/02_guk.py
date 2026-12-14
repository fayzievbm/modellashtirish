"""3-amaliy mashg‘ulot. 2-misol. Guk qonuni bo‘yicha cho‘zilish.

Kirish kattaligi x — kuch, n.
Hisoblanadigan y — cho‘zilish, cm.
Faqat Python 3 standart kutubxonasi kerak.
"""
from math import cos, sin, tan, exp, log, pi, sqrt, radians, acos, atan, ceil, floor


def hisobla(x):
    """Guk qonuni bo‘yicha cho‘zilish. Kuch, N berilganda natijani hisoblaydi."""
    return 100*x/300


if __name__ == "__main__":
    # Avval qo‘llanmadagi qiymatni tekshiramiz.
    x = 6
    y = hisobla(x)
    print(f"Kuch, N: {x:g}")
    print(f"Cho‘zilish, cm: {y:.8g}")
    # Taqqoslash uchun grafikdagi yettita qiymat.
    print("\nKuch, N  |  Cho‘zilish, cm")
    for qiymat in [0, 2, 4, 6, 8, 10, 12]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.8g}")

"""4-amaliy mashg‘ulot. 2-misol. Eng kichik gradient energiyasi.

Kirish kattaligi x — oxirgi qiymat.
Hisoblanadigan y — minimum.
Faqat Python 3 standart kutubxonasi kerak.
"""
from math import cos, sin, tan, exp, log, pi, sqrt, radians, acos, atan, ceil, floor


def hisobla(x):
    """Eng kichik gradient energiyasi. Oxirgi qiymat berilganda natijani hisoblaydi."""
    return 2*(x/2)**2


if __name__ == "__main__":
    # Avval qo‘llanmadagi qiymatni tekshiramiz.
    x = 4
    y = hisobla(x)
    print(f"Oxirgi qiymat: {x:g}")
    print(f"Minimum: {y:.8g}")
    # Taqqoslash uchun grafikdagi yettita qiymat.
    print("\nOxirgi qiymat  |  Minimum")
    for qiymat in [1, 2, 3, 4, 5, 6, 7]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.8g}")

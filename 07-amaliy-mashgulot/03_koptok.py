"""7-amaliy mashg‘ulot. 3-misol. Koptokning devordan qaytishi.

Kirish kattaligi x — kelish tezligi, m/s.
Hisoblanadigan y — impuls o‘zgarishi, n·s.
Faqat Python 3 standart kutubxonasi kerak.
"""
from math import cos, sin, tan, exp, log, pi, sqrt, radians, acos, atan, ceil, floor


def hisobla(x):
    """Koptokning devordan qaytishi. Kelish tezligi, m/s berilganda natijani hisoblaydi."""
    return 0.25*(-0.8*x-x)


if __name__ == "__main__":
    # Avval qo‘llanmadagi qiymatni tekshiramiz.
    x = 4
    y = hisobla(x)
    print(f"Kelish tezligi, m/s: {x:g}")
    print(f"Impuls o‘zgarishi, N·s: {y:.8g}")
    # Taqqoslash uchun grafikdagi yettita qiymat.
    print("\nKelish tezligi, m/s  |  Impuls o‘zgarishi, N·s")
    for qiymat in [1, 2, 3, 4, 5, 6, 7]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.8g}")

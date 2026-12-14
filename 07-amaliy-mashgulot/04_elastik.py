"""7-amaliy mashg‘ulot. 4-misol. Elastik urilishda tezlik almashinuvi.

Kirish kattaligi x — kelish tezligi, m/s.
Hisoblanadigan y — ikkinchi tezlik, m/s.
Faqat Python 3 standart kutubxonasi kerak.
"""
from math import cos, sin, tan, exp, log, pi, sqrt, radians, acos, atan, ceil, floor


def hisobla(x):
    """Elastik urilishda tezlik almashinuvi. Kelish tezligi, m/s berilganda natijani hisoblaydi."""
    return 4*x/3


if __name__ == "__main__":
    # Avval qo‘llanmadagi qiymatni tekshiramiz.
    x = 3
    y = hisobla(x)
    print(f"Kelish tezligi, m/s: {x:g}")
    print(f"Ikkinchi tezlik, m/s: {y:.8g}")
    # Taqqoslash uchun grafikdagi yettita qiymat.
    print("\nKelish tezligi, m/s  |  Ikkinchi tezlik, m/s")
    for qiymat in [0, 1, 2, 3, 4, 5, 6]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.8g}")

"""4-amaliy mashg‘ulot. 3-misol. Rits usulida eng yaxshi parametr.

Kirish kattaligi x — yuk parametri.
Hisoblanadigan y — optimal amplituda.
Faqat Python 3 standart kutubxonasi kerak.
"""
from math import cos, sin, tan, exp, log, pi, sqrt, radians, acos, atan, ceil, floor


def hisobla(x):
    """Rits usulida eng yaxshi parametr. Yuk parametri berilganda natijani hisoblaydi."""
    return x/2


if __name__ == "__main__":
    # Avval qo‘llanmadagi qiymatni tekshiramiz.
    x = 3
    y = hisobla(x)
    print(f"Yuk parametri: {x:g}")
    print(f"Optimal amplituda: {y:.8g}")
    # Taqqoslash uchun grafikdagi yettita qiymat.
    print("\nYuk parametri  |  Optimal amplituda")
    for qiymat in [0, 1, 2, 3, 4, 5, 6]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.8g}")

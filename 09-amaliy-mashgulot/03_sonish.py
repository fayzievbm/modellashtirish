"""9-amaliy mashg‘ulot. 3-misol. So‘nuvchi tebranish amplitudasi.

Kirish kattaligi x — vaqt, s.
Hisoblanadigan y — amplituda, cm.
Faqat Python 3 standart kutubxonasi kerak.
"""
from math import cos, sin, tan, exp, log, pi, sqrt, radians, acos, atan, ceil, floor


def hisobla(x):
    """So‘nuvchi tebranish amplitudasi. Vaqt, s berilganda natijani hisoblaydi."""
    return 10*exp(-0.2*x)


if __name__ == "__main__":
    # Avval qo‘llanmadagi qiymatni tekshiramiz.
    x = 3
    y = hisobla(x)
    print(f"Vaqt, s: {x:g}")
    print(f"Amplituda, cm: {y:.8g}")
    # Taqqoslash uchun grafikdagi yettita qiymat.
    print("\nVaqt, s  |  Amplituda, cm")
    for qiymat in [0, 1, 2, 3, 4, 5, 6]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.8g}")

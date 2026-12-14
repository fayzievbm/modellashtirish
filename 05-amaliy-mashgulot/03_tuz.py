"""5-amaliy mashg‘ulot. 3-misol. Aralashtirgichdagi tuz massasi.

Kirish kattaligi x — vaqt, min.
Hisoblanadigan y — tuz massasi, g.
Faqat Python 3 standart kutubxonasi kerak.
"""
from math import cos, sin, tan, exp, log, pi, sqrt, radians, acos, atan, ceil, floor


def hisobla(x):
    """Aralashtirgichdagi tuz massasi. Vaqt, min berilganda natijani hisoblaydi."""
    return 200*exp(-x/20)


if __name__ == "__main__":
    # Avval qo‘llanmadagi qiymatni tekshiramiz.
    x = 15
    y = hisobla(x)
    print(f"Vaqt, min: {x:g}")
    print(f"Tuz massasi, g: {y:.8g}")
    # Taqqoslash uchun grafikdagi yettita qiymat.
    print("\nVaqt, min  |  Tuz massasi, g")
    for qiymat in [0, 5, 10, 15, 20, 25, 30]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.8g}")

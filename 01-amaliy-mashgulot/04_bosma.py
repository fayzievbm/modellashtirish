"""1-amaliy mashg‘ulot. 4-misol. Bosmaxonada bir nusxa tannarxi.

Kirish kattaligi x — adad, nusxa.
Hisoblanadigan y — bir nusxa narxi, so‘m.
Faqat Python 3 standart kutubxonasi kerak.
"""
from math import cos, sin, tan, exp, log, pi, sqrt, radians, acos, atan, ceil, floor


def hisobla(x):
    """Bosmaxonada bir nusxa tannarxi. Adad, nusxa berilganda natijani hisoblaydi."""
    return (120000+800*x)/x


if __name__ == "__main__":
    # Avval qo‘llanmadagi qiymatni tekshiramiz.
    x = 200
    y = hisobla(x)
    print(f"Adad, nusxa: {x:g}")
    print(f"Bir nusxa narxi, so‘m: {y:.8g}")
    # Taqqoslash uchun grafikdagi yettita qiymat.
    print("\nAdad, nusxa  |  Bir nusxa narxi, so‘m")
    for qiymat in [50, 100, 150, 200, 250, 300, 400]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.8g}")

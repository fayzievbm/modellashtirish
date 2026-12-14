"""5-amaliy mashg‘ulot. 2-misol. Quvurning toraygan qismidagi tezlik.

Kirish kattaligi x — chiqish yuzasi, cm².
Hisoblanadigan y — tezlik, m/s.
Faqat Python 3 standart kutubxonasi kerak.
"""
from math import cos, sin, tan, exp, log, pi, sqrt, radians, acos, atan, ceil, floor


def hisobla(x):
    """Quvurning toraygan qismidagi tezlik. Chiqish yuzasi, cm² berilganda natijani hisoblaydi."""
    return 20/x


if __name__ == "__main__":
    # Avval qo‘llanmadagi qiymatni tekshiramiz.
    x = 5
    y = hisobla(x)
    print(f"Chiqish yuzasi, cm²: {x:g}")
    print(f"Tezlik, m/s: {y:.8g}")
    # Taqqoslash uchun grafikdagi yettita qiymat.
    print("\nChiqish yuzasi, cm²  |  Tezlik, m/s")
    for qiymat in [2, 3, 4, 5, 6, 8, 10]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.8g}")

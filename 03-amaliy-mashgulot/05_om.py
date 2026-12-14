"""3-amaliy mashg‘ulot. 5-misol. Qarshilik va tok orasidagi bog‘lanish.

Kirish kattaligi x — qarshilik, ω.
Hisoblanadigan y — tok, a.
Faqat Python 3 standart kutubxonasi kerak.
"""
from math import cos, sin, tan, exp, log, pi, sqrt, radians, acos, atan, ceil, floor


def hisobla(x):
    """Qarshilik va tok orasidagi bog‘lanish. Qarshilik, Ω berilganda natijani hisoblaydi."""
    return 12/x


if __name__ == "__main__":
    # Avval qo‘llanmadagi qiymatni tekshiramiz.
    x = 6
    y = hisobla(x)
    print(f"Qarshilik, Ω: {x:g}")
    print(f"Tok, A: {y:.8g}")
    # Taqqoslash uchun grafikdagi yettita qiymat.
    print("\nQarshilik, Ω  |  Tok, A")
    for qiymat in [2, 3, 4, 6, 8, 10, 12]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.8g}")

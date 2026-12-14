"""16-amaliy mashg‘ulot, 5-misol. To‘r chastotalari va barqarorlik chegarasi.

Kirish x — diffuziya koeffitsiyenti. Natija — spektral abssissa.
Python 3 standart kutubxonasi yetarli.
"""
import cmath
from fractions import Fraction


def matritsa(x):
    if x <= 0:
        raise ValueError("Diffuziya koeffitsiyenti musbat bo‘lishi kerak.")
    return -2*x,x,x,-2*x


def spektr(x):
    a, b, c, d = matritsa(x)
    iz, det = a+d, a*d-b*c
    ildiz = cmath.sqrt(iz*iz - 4*det)
    return (iz + ildiz)/2, (iz - ildiz)/2


def hisobla(x):
    return max(z.real for z in spektr(x))


def tekshir(x):
    a, b, c, d = matritsa(x)
    z, w = spektr(x)
    iz, det = a+d, a*d-b*c
    diskr = iz**2 - 4*det
    print(f"Iz = {iz:.10g}, determinant = {det:.10g}, diskriminant = {diskr:.10g}")
    if diskr >= 0:
        print(f"Xos qiymatlar λ₁ = {z.real:.10g}, λ₂ = {w.real:.10g}")
    else:
        print(f"Xos qiymatlar λ₁,₂ = {z.real:.10g} ± {abs(z.imag):.10g}i")
    # Eyler uchun |1 + hλ| < 1. Nomanfiylik uchun 1 − 2xh ≥ 0.
    koeff = Fraction(str(x))
    print(f"Barqarorlik uchun 0 < h < {2 / (3*koeff)}")
    print(f"Nomanfiylik uchun 0 < h ≤ {1 / (2*koeff)}")
    print(f"Iz va determinant bo‘yicha xatolar = {abs(z+w-iz):.3g}, {abs(z*w-det):.3g}")


if __name__ == "__main__":
    x = 4
    print(f"Diffuziya koeffitsiyenti: {x:g}")
    print(f"Spektral abssissa: {hisobla(x):.10g}")
    tekshir(x)
    print("\nDiffuziya koeffitsiyenti  |  Spektral abssissa")
    for qiymat in [1, 2, 3, 4, 5, 6, 7]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")

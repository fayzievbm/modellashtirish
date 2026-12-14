"""8-amaliy mashg‘ulot, 5-misol. Teskari mayatnik muvozanatining spektri.

Kirish x — bikrlik. Natija — spektral abssissa.
Python 3 standart kutubxonasi yetarli.
"""
import cmath


def matritsa(x):
    return 0,1,9.81-x,-.6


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
    if det < 0:
        print("Egar nuqta. Muvozanat beqaror.")
    elif det > 0 and iz < 0:
        tur = "fokus" if diskr < 0 else "tugun"
        print(f"Asimptotik barqaror {tur}.")
    elif max(z.real, w.real) > 0:
        print("Muvozanat beqaror.")
    else:
        print("Eng katta haqiqiy qism nol. Alohida tahlil zarur.")
    print(f"Samarali bikrlik = {x - 9.81:.10g}")
    print(f"Iz va determinant bo‘yicha xatolar = {abs(z+w-iz):.3g}, {abs(z*w-det):.3g}")


if __name__ == "__main__":
    x = 10
    print(f"Bikrlik: {x:g}")
    print(f"Spektral abssissa: {hisobla(x):.10g}")
    tekshir(x)
    print("\nBikrlik  |  Spektral abssissa")
    for qiymat in [5, 7, 9, 10, 11, 13, 15]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")

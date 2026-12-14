"""9-amaliy mashg‘ulot, 3-misol. So‘nish rejimlari chegarasi.

Kirish x — qarshilik, kg/s. Natija — spektral abssissa, 1/s.
Python 3 standart kutubxonasi yetarli.
"""
import cmath


def matritsa(x):
    return 0,1,-4,-x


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
    if x == 4:
        print("Karrali ildiz. Kritik so‘nish. u(t) = (C₁ + C₂t) exp(−2t).")
    elif 0 < x < 4:
        print("So‘nuvchi tebranish.")
    elif x > 4:
        print("Tebranishsiz so‘nish. Ildizlar har xil.")
    print(f"Iz va determinant bo‘yicha xatolar = {abs(z+w-iz):.3g}, {abs(z*w-det):.3g}")


if __name__ == "__main__":
    x = 4
    print(f"Qarshilik, kg/s: {x:g}")
    print(f"Spektral abssissa, 1/s: {hisobla(x):.10g}")
    tekshir(x)
    print("\nQarshilik, kg/s  |  Spektral abssissa, 1/s")
    for qiymat in [1, 2, 3, 4, 5, 6, 7]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")

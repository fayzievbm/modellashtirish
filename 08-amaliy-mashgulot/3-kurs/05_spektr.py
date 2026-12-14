"""8-amaliy mashg‘ulot, 5-misol. Teskari mayatnik muvozanatining spektri.

Kirish x — bikrlik. Natija — spektral abssissa.
Python 3 standart kutubxonasi yetarli.
"""


def matritsa(x):
    return 0,1,9.81-x,-.6


def spektr(x):
    a, b, c, d = matritsa(x)
    iz, det = a+d, a*d-b*c
    ildiz = complex(iz*iz-4*det)**0.5
    return (iz + ildiz)/2, (iz - ildiz)/2


def hisobla(x):
    return max(z.real for z in spektr(x))


def tekshir(x):
    a, b, c, d = matritsa(x)
    z, w = spektr(x)
    print("Xos qiymatlar:", z, w)
    print("Iz va determinant bo‘yicha xatolar:", abs(z+w-a-d), abs(z*w-a*d+b*c))


if __name__ == "__main__":
    x = 10
    print(f"Bikrlik: {x:g}")
    print(f"Spektral abssissa: {hisobla(x):.10g}")
    tekshir(x)
    print("\nBikrlik  |  Spektral abssissa")
    for qiymat in [5, 7, 9, 10, 11, 13, 15]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")

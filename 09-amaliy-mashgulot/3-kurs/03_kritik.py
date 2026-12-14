"""9-amaliy mashg‘ulot, 3-misol. So‘nish rejimlari chegarasi.

Kirish x — qarshilik, kg/s. Natija — spektral abssissa, 1/s.
Python 3 standart kutubxonasi yetarli.
"""


def matritsa(x):
    return 0,1,-4,-x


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
    x = 4
    print(f"Qarshilik, kg/s: {x:g}")
    print(f"Spektral abssissa, 1/s: {hisobla(x):.10g}")
    tekshir(x)
    print("\nQarshilik, kg/s  |  Spektral abssissa, 1/s")
    for qiymat in [1, 2, 3, 4, 5, 6, 7]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")

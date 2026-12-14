"""13-amaliy mashg‘ulot, 2-misol. Bir vaqtda yangilanadigan javoblar.

Kirish x — moslashuv tezligi. Natija — spektral abssissa.
Python 3 standart kutubxonasi yetarli.
"""


def matritsa(x):
    return -x,-.5*x,-.5*x,-x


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
    x = 0.8
    print(f"Moslashuv tezligi: {x:g}")
    print(f"Spektral abssissa: {hisobla(x):.10g}")
    tekshir(x)
    print("\nMoslashuv tezligi  |  Spektral abssissa")
    for qiymat in [0.2, 0.4, 0.6, 0.8, 1, 1.2, 1.4]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")

"""13-amaliy mashg‘ulot, 3-misol. Nochiziqli xarajat va simmetrik muvozanat.

Kirish x — talab parametri. Natija — bitta korxona hajmi.
Python 3 standart kutubxonasi yetarli.
"""


def F(u, x):
    return .3*u*u+3*u+10-x


def tenglama(x, n=55):
    """Ishora almashadigan oraliqni ikkiga bo‘lish."""
    if not isinstance(n, int) or n < 0:
        raise ValueError("Ikkiga bo‘lishlar soni nomanfiy butun son bo‘lsin.")
    a, b = 0,35
    if F(a, x) * F(b, x) > 0:
        raise ValueError("Ildiz uchun boshqa oraliq tanlang")
    for _ in range(n):
        c = (a + b) / 2
        if F(a, x) * F(c, x) <= 0:
            b = c
        else:
            a = c
    return (a + b) / 2


def hisobla(x):
    return tenglama(x)


def tekshir(x):
    u = hisobla(x)
    print(f"Tenglama qoldig‘i F(u, x) = {F(u, x):.4g}")
    print(f"Ikkiga bo‘lish usuli, u₁₀ = {tenglama(x, 10):.10g}, u₂₀ = {tenglama(x, 20):.12g}")
    print(f"Simmetrik hajmlar u = v = {u:.10g}, foydaning ikkinchi hosilasi = {-2 - 0.6*u:.10g}")


if __name__ == "__main__":
    x = 70
    print(f"Talab parametri: {x:g}")
    print(f"Bitta korxona hajmi: {hisobla(x):.10g}")
    tekshir(x)
    print("\nTalab parametri  |  Bitta korxona hajmi")
    for qiymat in [40, 50, 60, 70, 80, 90, 100]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")

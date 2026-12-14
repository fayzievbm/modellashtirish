"""10-amaliy mashg‘ulot, 4-misol. Uch kuzatuvdan muhit sig‘imini tiklash.

Kirish x — oxirgi kuzatuv. Natija — sig‘im, bosh.
Python 3 standart kutubxonasi yetarli.
"""


def F(u, x):
    # 10 000 ga masshtablangan qoldiq. Ayirma oldindan soddalashtirilgan.
    return 10000 * ((x - 225) / (22500*x) + (300 - x) / (300*x*u))


def oraliq(x):
    if not 150 < x < 225:
        raise ValueError("Chekli musbat o‘sish sig‘imi uchun 150 < x < 225 zarur.")
    # Asosiy misolda [225, 1050]. Boshqa kuzatuvda ildizni qamrab olamiz.
    a, b = 225, 1050
    if F(a, x) < 0:
        a = 150
    while F(b, x) > 0:
        b *= 2
    return a, b


def tenglama(x, n=55):
    """Ishora almashadigan oraliqni ikkiga bo‘lish."""
    if not isinstance(n, int) or n < 0:
        raise ValueError("Ikkiga bo‘lishlar soni nomanfiy butun son bo‘lsin.")
    a, b = oraliq(x)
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
    # 20-mashq. F ning analitik hosilasi ayirmali hosiladagi yaxlitlashni chetlab o‘tadi.
    a, b = oraliq(x)
    u0 = (a + b) / 2
    fu = -10000 * (300 - x) / (300 * x * u0**2)
    u1 = u0 - F(u0, x) / fu
    print(f"Nyuton usuli, u₀ = {u0:.10g}, u₁ = {u1:.10g}, |F(u₁)| = {abs(F(u1, x)):.10g}")


if __name__ == "__main__":
    x = 210
    print(f"Oxirgi kuzatuv: {x:g}")
    print(f"Sig‘im, bosh: {hisobla(x):.10g}")
    tekshir(x)
    print("\nOxirgi kuzatuv  |  Sig‘im")
    for qiymat in [195, 200, 205, 210, 215, 217, 219]:
        print(f"{qiymat:12g}  {hisobla(qiymat):16.10g}")

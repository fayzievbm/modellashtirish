"""2-masala. Matematik mayatnik.
Ishga tushirish: python 02_mayatnik.py
"""

import math


def rk4(f, y, h):
    """y' = f(y) sistemasi uchun to‘rtinchi tartibli Runge–Kutta qadami."""
    def siljit(k, qadam):
        return tuple(yi + qadam * ki for yi, ki in zip(y, k))

    k1 = f(y)
    k2 = f(siljit(k1, h / 2))
    k3 = f(siljit(k2, h / 2))
    k4 = f(siljit(k3, h))
    return tuple(yi + h * (a + 2*b + 2*c + d) / 6
                 for yi, a, b, c, d in zip(y, k1, k2, k3, k4))


def yech(f, y0, dt, oxiri):
    """Boshlang‘ich qiymatdan boshlab (vaqt, holat) juftliklarini tuzadi."""
    if dt <= 0 or oxiri <= 0:
        raise ValueError("Vaqt qadami va yakuniy vaqt musbat bo‘lsin.")
    jadval = [(0.0, y0)]
    for i in range(1, math.ceil(oxiri / dt) + 1):
        t, y = jadval[-1]
        t1 = min(i * dt, oxiri)
        jadval.append((t1, rk4(f, y, t1 - t)))
    return jadval


def birinchi_otish(f, jadval, maqsad):
    """Birinchi o‘zgaruvchi maqsadga yetgan vaqtni oraliqni teng ikkiga bo‘lib topadi."""
    t0, y0 = jadval[0]
    if y0[0] == maqsad:
        return t0, y0
    for t1, y1 in jadval[1:]:
        if y1[0] == maqsad:
            return t1, y1
        if (y0[0] - maqsad) * (y1[0] - maqsad) < 0:
            # O‘tish shu qadam ichida. Har safar qadam boshidan hisoblaymiz.
            chap, ong = 0.0, t1 - t0
            for _ in range(40):
                h = (chap + ong) / 2
                y = rk4(f, y0, h)
                if (y0[0] - maqsad) * (y[0] - maqsad) <= 0:
                    ong = h
                else:
                    chap = h
            h = (chap + ong) / 2
            return t0 + h, rk4(f, y0, h)
        t0, y0 = t1, y1
    raise ValueError("O‘tish topilmadi. Vaqt oralig‘ini yoki qadamni tekshiring.")


def mayatnik(dt=0.005, boshlangich=60):
    m, L, g = 0.50, 1.20, 9.81     # kg, m, m/s^2
    if not 0 < boshlangich <= 90:
        raise ValueError("Boshlang‘ich burchak 0 dan katta, 90 dan oshmasin.")
    theta0 = math.radians(boshlangich)

    def f(y):
        theta, w = y               # burchak (rad), burchak tezligi (rad/s)
        return w, -g * math.sin(theta) / L

    jadval = yech(f, (theta0, 0.0), dt, 2.4)
    natijalar = []
    for gradus in (30, 0):
        if gradus > boshlangich:
            continue
        burchak = math.radians(gradus)
        t, (theta, w) = birinchi_otish(f, jadval, burchak)
        v = L * abs(w)
        E = m * v**2 / 2 + m * g * L * (1 - math.cos(theta))
        v_aniq = math.sqrt(2 * g * L * (math.cos(burchak) - math.cos(theta0)))
        natijalar.append(dict(gradus=gradus, t=t, v=v, E=E, v_aniq=v_aniq))
    # Quyi nuqtaga birinchi kelish vaqti davrning to‘rtdan biriga teng.
    davr = 4 * natijalar[-1]["t"]
    kichik = 2 * math.pi * math.sqrt(L / g)
    foiz = 100 * (davr - kichik) / davr
    return dict(natijalar=natijalar, jadval=jadval, davr=davr, kichik=kichik, foiz=foiz)


def mayatnik_natijasi(r):
    print("2. Matematik mayatnik")
    for a in r["natijalar"]:
        print(f"   {a['gradus']:2d} gradusda t = {a['t']:.6f} s, |v| = {a['v']:.6f} m/s, "
              f"E = {a['E']:.4f} J")
        print(f"   Analitik |v| = {a['v_aniq']:.6f} m/s, xato = {abs(a['v']-a['v_aniq']):.2e} m/s")
    print(f"   Davr = {r['davr']:.6f} s, kichik burchak formulasi = {r['kichik']:.6f} s")
    print(f"   Kichik burchak formulasi davrni {r['foiz']:.3f}% ga kam baholaydi.")


if __name__ == "__main__":
    mayatnik_natijasi(mayatnik())

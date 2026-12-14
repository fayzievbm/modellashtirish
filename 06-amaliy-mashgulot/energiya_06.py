"""6-amaliy mashg‘ulot. Energiya balansiga doir masalalarning sonli yechimlari.

Ishga tushirish: python energiya_06.py
Faqat Python 3 standart kutubxonasi kerak. Barcha hisoblar SI birliklarida.
Funksiyalar qaytargan lug‘atlarda natijalar va hisoblash jadvallari saqlanadi.
"""

import math


# %% Vaqtga bog‘liq modellar uchun umumiy algoritm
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


# %% 1-masala. Prujinaga biriktirilgan yuk
def prujina(dt=0.001):
    m, k = 0.50, 200.0             # kg, N/m
    A, x_nishon = 0.10, 0.06       # m

    def f(y):
        x, v = y
        return v, -k * x / m       # x' = v, v' = -kx/m

    jadval = yech(f, (A, 0.0), dt, 0.32)
    t, (x, v) = birinchi_otish(f, jadval, x_nishon)
    Ek = m * v**2 / 2
    Ep = k * x**2 / 2

    # Tekshiruv. Birinchi o‘tishda yuk chapga harakat qiladi.
    omega = math.sqrt(k / m)
    v_aniq = -omega * math.sqrt(A**2 - x_nishon**2)
    t_aniq = math.acos(x_nishon / A) / omega
    return dict(t=t, x=x, v=v, Ek=Ek, Ep=Ep, t_aniq=t_aniq, v_aniq=v_aniq,
                jadval=jadval)


def prujina_natijasi(r):
    print("1. Prujinaga biriktirilgan yuk")
    print(f"   x = {r['x']:.3f} m ga birinchi kelish vaqti = {r['t']:.8f} s")
    print(f"   v = {r['v']:.6f} m/s (chapga), tezlik moduli = {abs(r['v']):.4f} m/s")
    print(f"   Ek = {r['Ek']:.4f} J, Ep = {r['Ep']:.4f} J, E = {r['Ek']+r['Ep']:.4f} J")
    print(f"   Analitik v = {r['v_aniq']:.6f} m/s, xato = {abs(r['v']-r['v_aniq']):.2e} m/s")


# %% 2-masala. Matematik mayatnik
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


# %% 3-masala. Suvning 70 °C gacha isishi
def isish_modeli(H, m=1.50, c=4200.0, P=700.0, xona=20.0):
    """H (W/K) berilganda harorat va yo‘qotilgan energiya o‘zgarish tezliklari."""
    def f(y):
        T, Q = y                   # suv harorati va xonaga berilgan jami issiqlik
        yoqotish = H * (T - xona)  # joriy issiqlik yo‘qotish quvvati (W)
        return (P - yoqotish) / (m * c), yoqotish
    return f


def suv(dt=5.0):
    m, c = 1.50, 4200.0            # kg, J/(kg K)
    P, H = 700.0, 10.0             # W, W/K
    T0, xona, maqsad = 20.0, 20.0, 70.0
    T_limit = xona + P / H
    if not T0 <= maqsad < T_limit:
        raise ValueError("Isish jarayonida bu haroratga chekli vaqtda erishib bo‘lmaydi.")

    f = isish_modeli(H, m, c, P, xona)
    jadval = yech(f, (T0, 0.0), dt, 1800.0)
    t, (T, Q) = birinchi_otish(f, jadval, maqsad)
    kirim = P * t
    dU = m * c * (T - T0)
    t_aniq = m * c / H * math.log((T_limit - T0) / (T_limit - maqsad))
    return dict(t=t, T=T, Q=Q, kirim=kirim, dU=dU, t_aniq=t_aniq, jadval=jadval)


def suv_natijasi(r):
    print("3. Suvning isishi")
    daqiqa, sekund = divmod(r["t"], 60)
    print(f"   T = {r['T']:.1f} °C ga yetish vaqti = {r['t']:.6f} s "
          f"({int(daqiqa)} min {sekund:.2f} s)")
    print(f"   Isitgich energiyasi = {r['kirim']/1000:.3f} kJ")
    print(f"   Suvda saqlangan energiya ortishi = {r['dU']/1000:.3f} kJ")
    print(f"   Xonaga berilgan issiqlik = {r['Q']/1000:.3f} kJ")
    print(f"   Analitik vaqt = {r['t_aniq']:.6f} s, xato = {abs(r['t']-r['t_aniq']):.2e} s")


def H_ni_top(kuzatuv=62.99, vaqt=600.0, dt=5.0):
    """3-misoldagi shartli kuzatuvdan H ni ikkiga bo‘lish usuli bilan baholaydi."""
    def farq(H):
        jadval = yech(isish_modeli(H), (20.0, 0.0), dt, vaqt)
        T, Q = jadval[-1][1]
        return T - kuzatuv

    chap, ong = 0.0, 30.0
    if farq(chap) < 0 or farq(ong) > 0:
        raise ValueError("Kuzatuvga mos H qiymati [0, 30] oralig‘ida yo‘q.")
    for _ in range(36):
        orta = (chap + ong) / 2
        if farq(orta) > 0:         # suv juda issiq, yo‘qotishni oshiramiz
            chap = orta
        else:
            ong = orta
    return (chap + ong) / 2


# %% Statsionar issiqlik o‘tkazuvchanligi uchun umumiy algoritm
def statsionar(qatlamlar, T_chap, T_ong):
    """Har qatlam (qalinlik, issiqlik o‘tkazuvchanligi, bo‘laklar soni) bilan beriladi."""
    x = [0.0]                      # tugun koordinatalari (m)
    G = []                         # har bir oraliq uchun lambda/h
    for uzunlik, lam, n in qatlamlar:
        if uzunlik <= 0 or lam <= 0 or not isinstance(n, int) or n < 1:
            raise ValueError("Qatlam parametrlari musbat, bo‘laklar soni butun bo‘lsin.")
        h = uzunlik / n
        bosh = x[-1]
        for j in range(1, n + 1):
            x.append(bosh + j * h)
            G.append(lam / h)

    # a[i]*T[i-1] + b[i]*T[i] + c[i]*T[i+1] = d[i]
    N = len(G)
    if N == 0:
        raise ValueError("Kamida bitta qatlam kiriting.")
    a, b, c, d = [[0.0] * (N + 1) for _ in range(4)]
    b[0] = b[N] = 1.0
    d[0], d[N] = T_chap, T_ong
    for i in range(1, N):
        # Chapdan kelgan va o‘ngga ketgan issiqlik oqimlari teng.
        a[i] = -G[i-1]
        b[i] = G[i-1] + G[i]
        c[i] = -G[i]

    # Uch diagonalli sistemani progonka usuli bilan yechamiz.
    for i in range(1, N + 1):
        r = a[i] / b[i-1]
        b[i] -= r * c[i-1]
        d[i] -= r * d[i-1]
    T = [0.0] * (N + 1)
    T[N] = d[N] / b[N]
    for i in range(N - 1, -1, -1):
        T[i] = (d[i] - c[i] * T[i+1]) / b[i]

    # Furye qonuni. Musbat oqim chapdan o‘ngga yo‘nalgan.
    oqimlar = [G[i] * (T[i] - T[i+1]) for i in range(N)]
    return x, T, oqimlar


# %% 4-masala. Bir jinsli sterjen
def sterjen(n=50):
    L, lam = 0.50, 200.0           # m, W/(m K)
    S, vaqt = 4.0e-4, 10 * 60      # 4 cm^2, 10 minut
    T0, TL, nuqta = 90.0, 30.0, 0.20
    x, T, oqimlar = statsionar([(L, lam, n)], T0, TL)

    # Nuqta ikkita tugun orasiga tushsa, chiziqli interpolyatsiya qilamiz.
    i = min(int(n * nuqta / L), n - 1)
    ulush = (nuqta - x[i]) / (x[i+1] - x[i])
    T_nuqta = T[i] + ulush * (T[i+1] - T[i])
    q = sum(oqimlar) / n
    P = q * S
    Q = P * vaqt

    # Bir jinsli sterjenning analitik yechimi chiziqli.
    T_aniq = T0 + (TL - T0) * nuqta / L
    q_aniq = lam * (T0 - TL) / L
    return dict(x=x, T=T, nuqta=nuqta, T_nuqta=T_nuqta, q=q, P=P, Q=Q,
                T_aniq=T_aniq, q_aniq=q_aniq, Q_aniq=q_aniq*S*vaqt, oqimlar=oqimlar)


def sterjen_natijasi(r):
    print("4. Bir jinsli sterjen")
    print(f"   T({r['nuqta']:.2f} m) = {r['T_nuqta']:.4f} °C")
    print(f"   Oqim zichligi = {r['q']:.2f} W/m^2, quvvat = {r['P']:.2f} W")
    print(f"   10 minutda Q = {r['Q']:.2f} J = {r['Q']/1000:.3f} kJ")
    print(f"   Analitik T = {r['T_aniq']:.4f} °C, Q = {r['Q_aniq']:.2f} J")
    print(f"   Harorat xatosi = {abs(r['T_nuqta']-r['T_aniq']):.2e} °C")


# %% 5-masala. Ikki qatlamli devor
def devor(n1=24, n2=6, d2=0.06):
    d1, lam1 = 0.24, 0.80          # birinchi qatlam
    lam2 = 0.04                    # ikkinchi qatlam
    S, soat = 8.0, 24.0
    T_ich, T_tash = 22.0, -5.0
    qatlamlar = [(d1, lam1, n1), (d2, lam2, n2)]
    x, T, oqimlar = statsionar(qatlamlar, T_ich, T_tash)

    # n1-tugun aynan qatlamlar chegarasiga to‘g‘ri keladi.
    T_chegara = T[n1]
    q1, q2 = oqimlar[n1-1], oqimlar[n1]
    q = (q1 + q2) / 2
    P = S * q                      # W
    Q = P * soat / 1000            # kW h

    # Analitik tekshiruv uchun ikki qatlamning termik qarshiliklari qo‘shiladi.
    q_aniq = (T_ich - T_tash) / (d1/lam1 + d2/lam2)
    T_aniq = T_ich - q_aniq * d1 / lam1
    return dict(x=x, T=T, d2=d2, chegara=d1, T_chegara=T_chegara, q1=q1, q2=q2,
                q=q, P=P, Q=Q, q_aniq=q_aniq, T_aniq=T_aniq, oqimlar=oqimlar)


def devor_natijasi(r):
    print("5. Ikki qatlamli devor")
    print(f"   Tutashuvda q1 = {r['q1']:.5f} W/m^2, q2 = {r['q2']:.5f} W/m^2")
    print(f"   Tutashuv harorati = {r['T_chegara']:.4f} °C")
    print(f"   Quvvat = {r['P']:.2f} W, bir sutkada Q = {r['Q']:.3f} kW·h")
    print(f"   Analitik q = {r['q_aniq']:.4f} W/m^2, T = {r['T_aniq']:.4f} °C")
    print(f"   Oqim zichligi xatosi = {abs(r['q']-r['q_aniq']):.2e} W/m^2")


def qoplama_tahlili():
    print("   Izolyatsiya qalinligi va sutkalik energiya sarfi")
    for cm in (3, 6, 9):
        a = devor(n2=cm, d2=cm / 100)
        print(f"   {cm} cm: q = {a['q']:.3f} W/m^2, Q = {a['Q']:.4f} kW·h")


# %% Natijalarni chiqarish
if __name__ == "__main__":
    prujina_natijasi(prujina())
    print()
    mayatnik_natijasi(mayatnik())
    print()
    suv_natijasi(suv())
    print(f"   Shartli kuzatuvdan (600 s, 62.99 °C) H = {H_ni_top():.5f} W/K")
    print()
    sterjen_natijasi(sterjen())
    print()
    devor_natijasi(devor())
    qoplama_tahlili()

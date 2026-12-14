"""4-masala. Bir jinsli sterjen.
Ishga tushirish: python 04_sterjen.py
"""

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


if __name__ == "__main__":
    sterjen_natijasi(sterjen())

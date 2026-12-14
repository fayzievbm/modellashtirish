# 6-amaliy mashg‘ulot. Energiyaning saqlanish qonuni asosida matematik modellar tuzish

**Matematik modellashtirish, 1-qism · Amaliy matematika, 3-kurs**

[Word qo‘llanmasidagi kodni ochish](dars_06.py) · [Jupyter daftari](energiya_06.ipynb) · [Olti grafik](grafiklar/)

## Qanday boshlash mumkin?

1. Faqat bitta masala kerak bo‘lsa, quyidagi jadvaldan mos dasturni oching. Barcha misollar uchun [dars_06.py](dars_06.py) faylini tanlang.
2. Faylni **Download raw file** tugmasi orqali yuklab oling. Python 3 o‘rnatilgan kompyuterda uni IDLE muharririda ochib, **F5** tugmasini bosing. Yoki fayl saqlangan papkada quyidagi buyruqni bajaring.

```bash
python dars_06.py
```

Python fayllari mustaqil ishlaydi. Qo‘shimcha paketlar talab qilinmaydi. Sonli va analitik yechimlarni, shu jumladan xatolarini taqqoslash uchun [energiya_06.py](energiya_06.py) ni ishga tushiring.

## Masalalar va nazorat natijalari

| Misol | Alohida dastur | Asosiy natija | Grafik |
| --- | --- | --- | --- |
| 1 | [Prujinali yuk](alohida/01_prujina.py) | 6 cm da tezlik −1,60 m/s | [Siljish](grafiklar/01_prujina.png) |
| 2 | [Matematik mayatnik](alohida/02_mayatnik.py) | 30° da 2,936 m/s, quyi nuqtada 3,431 m/s | [Burchak](grafiklar/02_mayatnik.png), [faza portreti](grafiklar/03_faza.png) |
| 3 | [Suvning isishi](alohida/03_suv.py) | 70 °C ga yetish vaqti 13 min 9,24 s | [Isish](grafiklar/04_suv.png) |
| 4 | [Bir jinsli sterjen](alohida/04_sterjen.py) | 20 cm da 66 °C, 10 minutda 5,76 kJ | [Harorat](grafiklar/05_sterjen.png) |
| 5 | [Ikki qatlamli devor](alohida/05_devor.py) | 15 W/m², tutashuvda 17,5 °C, sutkasiga 2,88 kW·h | [Qatlamlar](grafiklar/06_devor.png) |

## Sonli tajribalar

[Daftar](energiya_06.ipynb) ichida masalalarning shartlari, formulalar, bajarilgan hisoblar, grafiklar va adabiyotlar berilgan. Jupyter muhitida **Run All** barcha kataklarni, **Shift + Enter** esa tanlangan katakni bajaradi.

- 1–3-misollarda to‘rtinchi tartibli Runge–Kutta usuli qo‘llanadi. Kerakli holatga birinchi kelish vaqti oraliqni teng ikkiga bo‘lish orqali aniqlanadi.
- 4–5-misollarda issiqlik oqimlari balansi asosida uch diagonalli sistema tuziladi va progonka usulida yechiladi.
- Mayatnikning boshlang‘ich burchagini, suvning shartli kuzatuv haroratini va devor izolyatsiyasi qalinligini o‘zgartirib ko‘ring. 600 sekunddagi 62,99 °C qiymat modeldan olingan va yaxlitlangan.

![Mayatnikning faza portreti](grafiklar/03_faza.png)

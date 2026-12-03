#H-1
try:
    yosh = int(input("Yoshingizni kiriting: "))
    print(f"Sizning yoshingiz: {yosh}")
except ValueError:
    print('Xatolik: Iltimos, yoshni faqat son bilan kiriting!')
```[span_4](start_span)[span_4](end_span)

---

#H-2
try:
    son1 = float(input("1-sonni kiriting: "))
    son2 = float(input("2-sonni kiriting: "))
    natija = son1 / son2
    print(f"Natija: {natija}")
except ZeroDivisionError:
    print('Xatolik: Sonni nolga bo\'lish mumkin emas!')
except ValueError:
    print("Xatolik: Iltimos, faqat son kiriting!")
    [span_5](start_span)[span_5](end_span)[span_6](start_span)[span_6](end_span)
#H-3
mevalar = ["olma", "banan", "anor", "uzum", "shaftoli"]

try:
    index = int(input("Index kiriting: "))
    print(f"Siz tanlagan meva: {mevalar[index]}")
except IndexError:
    print('Xatolik: Bunday index mavjud emas! 0 dan 4 gacha son kiriting.')
except ValueError:
    print("Xatolik: Iltimos, butun son kiriting!")
```[span_7](start_span)[span_7](end_span)[span_8](start_span)[span_8](end_span)
#H-4
joriy_yil = 2026

try:
    tugilgan_yil = int(input("Tug'ilgan yilingiz: "))
    if tugilgan_yil > joriy_yil:
        print("Tug'ilgan yil noto'g'ri!")
    else:
        yosh = joriy_yil - tugilgan_yil
        print(f"Sizning yoshingiz: {yosh}")
except ValueError:
    print("Xatolik: Yilni raqam bilan kiriting!")
```[span_9](start_span)[span_9](end_span)[span_10](start_span)[span_10](end_span)
#H-5
qiymatlar = ['a', '3', '4', '0', 'a']

for qiymat in qiymatlar:
    try:
        son = int(qiymat)
        natija = 100 // son
        print(f"100 // {son} = {natija}")
    except ValueError:
        print(f"'{qiymat}' - INT ga o'tkazib bo'lmaydi!")
    except ZeroDivisionError:
        print("0 - Nolga bo'lish mumkin emas!")
```[span_11](start_span)[span_11](end_span)


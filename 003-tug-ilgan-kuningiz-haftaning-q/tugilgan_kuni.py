import datetime
import random
# Hafta kunlari, dushanbadan
kunlar = [
    "Dushanba", "Seshanba",
    "Chorshanba", "Payshanba",
    "Juma", "Shanba",
    "Yakshanba",
]
def hafta_kuni(d):
    return kunlar[d.weekday()]
random.seed(2026)
for _ in range(5):
    y = random.randint(1970, 2010)
    m = random.randint(1, 12)
    k = random.randint(1, 28)
    d = datetime.date(y, m, k)
    print(d, "-", hafta_kuni(d))

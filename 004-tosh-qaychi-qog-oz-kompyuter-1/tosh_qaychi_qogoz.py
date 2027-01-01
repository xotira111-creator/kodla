import random
random.seed(7)
# 0=tosh 1=qaychi 2=qog'oz
nomlar = ["durang", "1-o'yinchi", "2-o'yinchi"]
natija = [0, 0, 0]
for _ in range(1000):
    a = random.randrange(3)
    b = random.randrange(3)
    if a == b:
        natija[0] += 1
    elif (a + 1) % 3 == b:
        natija[1] += 1
    else:
        natija[2] += 1
for n, s in zip(nomlar, natija):
    print(f"{n}: {s} ta")
top = natija.index(max(natija))
print("Eng ko'p:", nomlar[top])

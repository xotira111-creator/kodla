import random
random.seed(7)
sozlar = ["kompyuter", "dasturchi",
          "protsessor", "klaviatura"]
soz = random.choice(sozlar)
ochiq = set()
xato = 0
for harf in "aeioutrnslkmdpyvchgb":
    if harf not in soz:
        xato += 1  # adashdi
        continue
    ochiq.add(harf)
    k = [h if h in ochiq else "_"
         for h in soz]
    print(harf.upper(), "→", *k)
    if "_" not in k:
        break
print("Topildi! Xatolar:", xato)

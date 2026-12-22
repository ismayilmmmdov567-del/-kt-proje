import pandas as pd

ham = pd.read_csv("qrup4_banklar.csv")

print(ham.shape)                    # (sətir sayı, sütun sayı)
print(ham.dtypes)                   # sütunların tipləri
print(ham.isna().sum())             # hər sütunda neçə boş xana var
print(ham.duplicated().sum())       # neçə təkrar sətir var
print(ham["mehsul_tipi"].unique())  # məhsul tiplərinin yazılış variantları
print(ham["illik_faiz"].describe()) # faizin statistikası

for faiz in ham["illik_faiz"]:
    if faiz > 50:
        print("Qeyri-real faiz:", faiz)

duzgun = ["Kredit", "Əmanət"]
for tip in ham["mehsul_tipi"]:
    if tip not in duzgun:
        print("Səhv yazılış:", repr(tip))

def aylik_odenis(mebleg, illik_faiz, ay):
    r = illik_faiz / 100 / 12
    odenis = mebleg * r / (1 - (1 + r) ** (-ay))
    return odenis

print(aylik_odenis(5000, 12, 12))   # 444.24 çıxmalıdır


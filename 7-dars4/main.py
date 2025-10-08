x = float(input("Son kiriting: "))
if x > 0:
 print("Bu son musbat.")
elif x < 0:
 print("Bu son manfiy.")
else:
 print("Bu son 0 ga teng.")
 
 yosh = int(input("Yoshingizni kiriting (butun son): "))
if yosh < 0:
    print("Noto'g'ri yosh — salbiy qiymat qabul qilinmaydi.")
elif yosh <= 6:
    print("Siz bolalar yoshidasiz.")
elif yosh <= 18:
    print("Siz maktab yoshidasiz.")
elif yosh <= 25:
    print("Siz talaba yoki yoshsiz.")
elif yosh <= 60:
    print("Siz ishlash yoshidasiz.")
else:
    print("Siz nafaqadagi yoki kattaroq yoshdasiz.")

a = int(input("Birinchi sonni kiriting: "))
b = int(input("Ikkinchi sonni kiriting: "))

if a > b:
    print("Birinchi son katta")
elif b > a:
    print("Ikkinchi son katta")
else:
    print("Ikkalasi teng")

    baho = int(input("Baho kiriting (1-5): "))

if baho == 5:
    print("A'lo")
elif baho == 4:
    print("Yaxshi")
elif baho == 3:
    print("Qoniqarli")
elif baho == 2:
    print("Qoniqarsiz")
elif baho == 1:
    print("Yomon")
else:
    print("Noto‘g‘ri baho kiritildi")

    login = input("Login kiriting: ")
parol = input("Parol kiriting: ")

if login == "admin":
 if parol == "12345":
    print("Xush kelibsiz!")
 else:
    print("Parol noto'g'ri")
elif parol == "12345":
    print("Login noto'g'ri")
else:
    print("Login yoki parol noto'g'ri")
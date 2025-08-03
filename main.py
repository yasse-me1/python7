#1
son1=int(input("Sonni kiriting: "))
if son1>0:
    print("Siz musbat son kiritdingiz")
elif son1<0:
    print("Siz manfiy son kiritdingiz")
else:
    print("Bu son 0 ga teng")
#2
age=int(input("Yoshingizni kiriting: "))
if age>=18:
    print("Siz balog'atga yetgansiz")
else:
    print("Siz balog'atga yetmagansiz")
#3
son1=int(input("1- Sonni kiriting: "))
son2=int(input("2- Sonni kiriting: "))
if son1>son2:
    print(f'{son1} soni {son2} dan katta')
elif son1<son2:
    print(f'{son2} soni {son1} dan katta ')
else:
    print("Ikkala son teng")
#4
baho=int(input("Bahoni kiriting: "))
if baho==5:
    print("Barakalla")
elif baho==4:
    print("Yomon emas")
else:
    print("Pas baho!")
#5
login=(input("Loginni kiriting: "))
parol=(input("Parolni kiriting: "))
if login=="ali18" and parol=="2008":
    print("Hush kelibsiz Ali")
else:
    print("Login yoki parol notog'ri")
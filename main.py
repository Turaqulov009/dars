son1 = int(input("1-sonni kiriting"))
son2 = int(input("2-sonni kiriting"))
son3 = int(input("3-sonni kiriting"))
if son1>=son2 and son1>=son3:
    print(f"engkatta son {son1}")
elif son2>=son1 and son2>=son3:
        print(f"eng katta son {son2}")
else:
            print(f"eng katta son {son3}")

age = int(input("yoshingizni kiriting: "))
if  age>=5 and age<=17:
    print("siz balog'at yoshiga yetmagansiz")
elif age>=19 and age<=100: 
    print("siz kattasiz")
else:
    print("siz balog'at yoshiga yetgansiz ")      
num = int(input("son kiriting:  "))
if num>= +1 and num<= +10000000000:
    print("true son musbat")
else:      
    print("false son musbat emas")

name = input("ismingizni kiriting: ").lower().strip()
age = int(input("yoshingizni kiriting:  "))
if name=="ali" and age==18:
    print("Xush kelibsiz ali")
else:
    print("siz kiritgan malumotlar xato")    

urta = int(input("sonni kiriting:  "))
if urta>=1 or urta>=3 or urta>=5 or urta>=7 or urta<=100:
    print("bu tug'ri")
else:
    print("bu urta qiymat emas")    

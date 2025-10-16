import random
sayi=random.randint(1,100)
#print(sayi)
i=0
puan=110
while 3==3 and "ömür"=="ömür":

    tahmin=int(input("sayıyı tahmin et"))
    i+=1
    puan-=10
    if tahmin>sayi:
        print("sayıyı küçültünüz")
    elif tahmin<sayi:
        print("sayıyı büyültünüz")
    else:
     print("tebrikler sayıyı buldunuz")
     print(i,"denemede buldunuz")
     print(f"puanınız{puan}")



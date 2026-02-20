import math
gecmis = []

""" Basit İşlemler  """

def toplama():
    sayi1 = float(input(" Enter the number: "))
    sayi2 = float(input(" Enter the number: "))
    sonuc = sayi1 + sayi2
    print("Result: ", sonuc)
    gecmis.append(f"{sayi1} + {sayi2} = {sonuc}")
    
    while True:
        devam = input("continue: ").lower()
        if devam == "yes":
            sayi3 = float(input("new number: "))
            yeni_sonuc = sonuc + sayi3
            print("Result: ", yeni_sonuc)
            gecmis.append (f"{sonuc} + {sayi3} = {yeni_sonuc}")
            
        else:
            break

def çıkarma():
    sayi1 = float(input("Enter the number: "))
    sayi2 = float(input("Enter the number: "))
    sonuc = sayi1 - sayi2
    print("Result: ", sonuc)
    gecmis.append(f"{sayi1} - {sayi2} = {sonuc}")

    while True:
        devam = input("continue: ").lower()
        if devam == "yes":
            sayi3 = float(input("new number:"))
            yeni_sonuc = sonuc - sayi3
            print("Result: ", yeni_sonuc)
            gecmis.append(f"{sonuc} - {sayi3} = {sonuc}")
        else:
            break

def çarpma():
    sayi1 = float(input("Enter the number: "))
    sayi2 = float(input("Enter the number: "))
    sonuc = sayi1*sayi2
    print("Result: ", sonuc)
    gecmis.append(f"{sayi1} x {sayi2} = {sonuc}")

    while True:
        devam = input("Continue: ").lower()
        if devam == "yes":
            sayi3 = float(input("New number: "))
            yeni_sonuc = sonuc * sayi3
            print("Result: ",yeni_sonuc)
            gecmis.append(f"{sonuc} x {sayi3} = {yeni_sonuc}")
        else:
            break

def bölme():
    sayi1 = float(input("Enter the number: "))
    sayi2 = float(input("Enter the number: "))
    if sayi2 == 0:
        print("A number can not be divided by 0")
    sonuc = sayi1 / sayi2
    print("Result: ", sonuc)
    gecmis.append(f"{sayi1} / {sayi2} = {sonuc}")

    while True:
        devam = input("Continue: ").lower()
        if devam == "yes":
            sayi3 = float(input("New number: "))
            if sayi3 == 0:
                print("A number can not be divided by 0")
            yeni_sonuc = sonuc / sayi3
            print("Result: ",yeni_sonuc)
            gecmis.append(f"{sonuc} x {sayi3} = {yeni_sonuc}")
        else:
            break

def kalan_bulma():
    sayi1 = float(input("Enter the number: "))
    sayi2 = float(input("Enter the number: "))
    if sayi2 == 0:
        print("A number can not be divided by 0")
    sonuc = sayi1 % sayi2
    print("Result: ", sonuc)
    gecmis.append(f"{sayi1} % {sayi2} = {sonuc}")

    while True:
        devam = input("Continue: ").lower()
        if devam == "yes":
            sayi3 = float(input("New number: "))
            if sayi3 == 0:
                print("A number can not be divided by 0")
            yeni_sonuc = sonuc % sayi3
            print("Result: ",yeni_sonuc)
            gecmis.append(f"{sonuc} x {sayi3} = {yeni_sonuc}")
        else:
            break

def us_alma():
    sayi1 = float(input("Enter the number: "))
    sayi2 = float(input("Enter the number: "))
    sonuc = sayi1**sayi2
    print("Result: ", sonuc)
    gecmis.append(f"{sayi1} ** {sayi2} = {sonuc}")

    while True:
        devam = input("Continue: ").lower()
        if devam == "yes":
            sayi3 = float(input("New number: "))
            yeni_sonuc = sonuc**sayi3
            print("Result: ",yeni_sonuc)
            gecmis.append(f"{sonuc} ** {sayi3} = {yeni_sonuc}")
        else:
            break

def karekok():
    sayi = float(input("Enter the number: "))
    if sayi <= 0:
        print("Number can not be less or equal to 0")
    sonuc = math.sqrt(sayi)
    print(f"square root of {sayi} = {sonuc}")
    gecmis.append(f"square root of {sayi} = {sonuc}")

""" Çevre hesaplama """

def kare_cevre():
    kenar = float(input("Lenght: "))
    if kenar < 0:
        print("Lenght can not be less then 0")
    sonuc = kenar*4
    print("Result: ", sonuc)
    gecmis.append(f"perimeter of the square = {sonuc}")

def duzgun_dikdortgen_cevre():
    uzun_kenar = float(input("long edge: "))
    kısa_kenar = float(input("Short edge: "))
    if uzun_kenar < 0 or kısa_kenar < 0:
        print("Lenght can not be less then 0")
    sonuc = (uzun_kenar+kısa_kenar)*2
    print("Result: ", sonuc)
    gecmis.append(f"perimeter of the rectengular = {sonuc}")
    
def cember_cevre():
    yaricap = float(input("Radius: "))
    if yaricap < 0:
        print("Radius can not be less then 0")
    sonuc = yaricap*math.pi
    print("Result: ", sonuc)
    gecmis.append(f"circumference of the triangle = {sonuc}")

def duzgun_cokgen_cevre():
    kenar_sayisi = int(input("Edge count: "))
    kenar_uzunlugu = float(input("lenght: "))
    if kenar_uzunlugu < 0:
        print("lenght can not be less then 0")
    sonuc = kenar_sayisi*kenar_uzunlugu
    print("Result: ", sonuc)
    gecmis.append(f"perimeter of the regular polygon = {sonuc}")

def elips_cevre():
    kısa_yarıcap = float(input("Short radius: "))
    uzun_yarıcap = float(input("Long radius: "))
    if kısa_yarıcap < 0 or uzun_yarıcap < 0:
        print("Lenght can not be less then 0")
    sonuc = 2*math.pi*math.sqrt((kısa_yarıcap**2*uzun_yarıcap**2)/2)
    print("Result: ", sonuc)
    gecmis.append(f"circumference of the elips = {sonuc}")

""" Alan hesaplama  """

def kare_alan():
    kenar = float(input("Edge lenght: "))
    if kenar < 0:
        print("Lenght cannot be less then 0")
    sonuc = kenar**2
    print("Result: ", sonuc)
    gecmis.append(f"Area of the square = {sonuc}")

def duzgun_dikdortgen_alan():
    uzun_kenar = float(input("long edge: "))
    kısa_kenar = float(input("Short edge: "))
    if uzun_kenar < 0 or kısa_kenar < 0:
        print("Lenght cannot be less then 0")
    sonuc = uzun_kenar*kısa_kenar
    print("Result: ", sonuc)
    gecmis.append(f"Area of the rectengular = {sonuc}")

def cember_alanı():
    yaricap = float(input("Radius: "))
    if yaricap < 0:
        print("Lenght cannot be less then 0")
    sonuc = math.pi*(yaricap**2)
    print("Result: ", sonuc)
    gecmis.append(f"Area of the circle = {sonuc}")
    
def ucgen_alan():
    yükseklik = float(input("Height: "))
    taban = float(input("Base: "))
    if yükseklik < 0 or taban < 0:
        print("Lenght cannot be less then 0")
    sonuc = (yükseklik*taban)/2
    print("Result: ", sonuc)
    gecmis.append(f"Area of the triangle = {sonuc}")

def elips_alan():
    kısa_yarıcap = float(input("Short radius: "))
    uzun_yarıcap = float(input("Long radius: "))
    if uzun_yarıcap < 0 or kısa_yarıcap < 0:
        print("Lenght cannot be less then 0")
    sonuc = math.pi*kısa_yarıcap*uzun_yarıcap
    print("Result: ", sonuc)
    gecmis.append(f"Area of the elips = {sonuc}")
""" Bilimsel hesaplama """

def sin_hesapla():
    derece = float(input("Degree: "))
    if derece <= 0:
        print("Degree cannot be equal or less than zero!")
    sonuc = math.sin(math.radians(derece))
    print(f"Sin({derece}) = {sonuc}")
    gecmis.append(f"Sin({derece}) = {sonuc}")

def cos_hesapla():
    derece = float(input("Degree: "))
    if derece <= 0:
        print("Degree cannot be equal or less than zero!")
    sonuc = math.cos(math.radians(derece))
    print(f"Cos({derece}) = {sonuc}")
    gecmis.append(f"Cos({derece}) = {sonuc}")

def tan_hesapla():
    derece = float(input("Degree: "))
    if derece <= 0:
        print("Degree cannot be equal or less than zero!")
    sonuc = math.sin(math.radians(derece))
    print(f"Tan({derece}) = {sonuc}")
    gecmis.append(f"Tan({derece}) = {sonuc}")

def log10():
    sayi = float(input("Enter the number: "))

    if sayi <= 0:
        print("Logarithm undefined for zero or negative numbers!")
        return

    sonuc = math.log10(sayi)
    print(f"log10({sayi}) = {sonuc}")
    gecmis.append(f"log10({sayi}) = {sonuc}")

def ln():
    sayi = float(input("Enter number: "))
    
    if sayi <= 0:
        print("Natural log undefined for zero or negative numbers!")
        return
    
    sonuc = math.log(sayi)
    print(f"ln({sayi}) = {sonuc}")
    gecmis.append(f"ln({sayi}) = {sonuc}")

def logaritma():
    sayi = float(input("Enter number: "))
    taban = float(input("Enter base: "))
    
    if sayi <= 0 or taban <= 0 or taban == 1:
        print("Invalid input for logarithm!")
        return
    
    sonuc = math.log(sayi, taban)
    print(f"log base {taban} of {sayi} = {sonuc}")
    gecmis.append(f"log base {taban} of {sayi} = {sonuc}")

def faktoriyel():
    sayi = int(input("Enter a non-negative integer: "))
    
    if sayi < 0:
        print("Factorial undefined for negative numbers!")
        return
    
    sonuc = math.factorial(sayi)
    print(f"{sayi}! = {sonuc}")
    gecmis.append(f"{sayi}! = {sonuc}")

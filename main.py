from calculator import (
    toplama, çıkarma, çarpma, bölme, kalan_bulma, us_alma, kare_cevre, kare_alan,
    karekok, duzgun_cokgen_cevre, duzgun_dikdortgen_alan, duzgun_dikdortgen_cevre,
    cember_alanı, cember_cevre, elips_cevre, elips_alan, ucgen_alan, sin_hesapla,
    cos_hesapla, tan_hesapla, log10, ln, logaritma, faktoriyel, gecmis)
import math

while True:
    print("\n--- WELCOME TO THE CALCULATOR ---")
    print("1- addition")
    print("2- subtraction")
    print("3- multiplication")
    print("4- division")
    print("5- exponentiation")
    print("6- Squareroot")
    print("7- modulo (modulo is basically the remainder when a divided by b)")
    print("8- Perimeter calculators")
    print("9- Area Calculators")
    print("10- Scientific Calculator")
    print("11- Show history")
    print("12- Exit the calculator")

    secim = input("choice: ")

    if secim == "1":
        toplama()
    
    elif secim == "2":
        çıkarma()

    elif secim == "3":
        çarpma()

    elif secim == "4":
        bölme()

    elif secim == "5":
        us_alma()

    elif secim == "6":
        karekok()

    elif secim == "7":
        kalan_bulma()

    elif secim == "8":
        while True:
            print("\n--- PERIMETER CALCULATORS ---")
            print("1- Square")
            print("2- Regular rectengular")
            print("3- Circle")
            print("4- Regular polygon")
            print("5- Elips")
            print("6- Exit")

            secim1 = input("Choice: ")

            if secim1 == "1":
                kare_cevre()
            
            elif secim1 == "2":
                duzgun_dikdortgen_cevre()

            elif secim1 == "3":
                cember_cevre()
            
            elif secim1 == "4":
                duzgun_cokgen_cevre()

            elif secim1 == "5":
                elips_cevre()
            
            elif secim1 == "6":
                print ("Closed")
                break

            else:
                print("Invalid choice")

    elif secim == "9":
        while True:
            print("\n--- AREA CALCULATOR ---")
            print("1- Square")
            print("2- Regular rectengular")
            print("3- Circle")
            print("4- Triangle")
            print("5- Elips")
            print("6- Exit")

            secim2 = input("Choice: ")

            if secim2 == "1":
                kare_alan()
            
            elif secim2 == "2":
                duzgun_dikdortgen_alan()

            elif secim2 == "3":
                cember_alanı()
            
            elif secim2 == "4":
                ucgen_alan()

            elif secim2 == "5":
                elips_alan()
            
            elif secim2 == "6":
                print("Closed")
                break

            else:
                print("Invalid choice")

    elif secim == "10":
        while True:
            print("1- Sin(x)")
            print("2- Cos(x)")
            print("3- Tan(x)")
            print("4- log10")
            print("5- ln")
            print("6- Logarithm")
            print("7- Factorial")
            print("8- Close")

            secim3 = input("Choice: ")

            if secim3 == "1":
                sin_hesapla()
            
            elif secim3 == "2":
                cos_hesapla()
            
            elif secim3 == "3":
                tan_hesapla()

            elif secim3 == "4":
                log10()

            elif secim3 == "5":
                ln()

            elif secim3 == "6":
                logaritma()

            elif secim3 == "7":
                faktoriyel()
            
            elif secim3 == "8":
                print("Closed")
                break
            
            else:
                print("Invalid choice")
        
    elif secim == "11":
        print(gecmis)

    elif secim == "12":
        print("Closing...")
        break

    else:
        print("Invalid choice")
    
    
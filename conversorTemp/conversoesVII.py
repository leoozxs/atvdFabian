def DpN(d):
    n = (100 - d) * 1.5
    return n

def DpC(d):
    c = 100 - (d * 2 / 3)
    return c

def CpN(c):
    n = c * 0.33
    return n

def NpC(n):
    c = n * (100 / 33)
    return

def RpC(r):
    c = (r - 7.5) * 40 / 21
    return c

def CpR(c):
    r = (c * 21 / 40) + 7.5
    return r

def FpK(f):
    k = (f - 32) *- 5/9 + 273.15
    return k

def KpF(k):
    f = (k - 273.15) * 9/5 + 32
    return f

def KpC(k):
    c = k - 273.15
    return c

def CpK(c):
    k = c + 273.15
    return k

def FpC(f):
    c = (f - 32) * 5 / 9
    return c

def CpF(c):
    f = (c * 9 / 5) + 32
    return f

def conversores():
    
    while True:
        print("\nConversores disponíveis:\n")
        print("1 - Celcius para Fahrenheit")
        print("2 - Celsius para Kelvin")
        print("3 - Fahrenheit para Celsius")
        print("4 - Kelvin para Celsius")
        print("5 - Kelvin para Fahrenheit")
        print("6 - Fahrenheit para Kelvin")
        print("7 - Celcius para Romer")
        print("8 - Romer para Celsius")
        print("9 - Celsius para Newton")
        print("10 - Newton para Celsius")
        print("11 - Delisle para Newton")
        print("12 - Delisle para Celsius")
        print("13 - Sair")
         
        op = input("\nQual opção deseja? ")
        
        match(op):
            
            case "1":
                c = float(input("Insira o valor em Celsius que deseja saber em Fahrenheit: "))
                resultado = CpF(c)
                print(f"O valor em Fahrenheit é {resultado} °F")
                return
            
            case "2":
                c = float(input("Insira o valor em Celcius que deseja saber em Kelvin: "))
                resultado = CpK(c)
                print(f"O valor em Kelvin é {resultado} °K")
                return
            
            case "3":
                f = float(input("Insira o valor em Fahrenheit que deseja saber em Celsius: "))
                resultado = FpC(f)
                print(f"O valor em Celsius é {resultado} °C")
                return
            
            case "4":
                k = float(input("Insira o valor em Kelvin que deseja saber em Celsius: "))
                resultado = KpC(k)
                print(f"O valor em Celsius é {resultado} °C")
                return
            
            case "5":
                k = float(input("Insira o valor em Kelvin que deseja saber em Fahrenheit: "))
                resultado = KpF(k)
                print(f"O valor em Fahrenheit é {resultado} °F")
                return
            
            case "6":
                k = float(input("Insira o valor em Kelvin que deseja saber em Celsius: "))
                resultado = KpC(k)
                print(f"O valor em Celsius é {resultado} °C")
                return
            
            case "7":
                c = float(input("Insira o valor em Celsius que deseja saber em RØmer: "))
                resultado = CpR(c)
                print(f"O valor em Romer é {resultado} Rø")
                return
            
            case "8":
                r = float(input("Insira o valor em Romer que deseja saber em Celsius: "))
                resultado = RpC(r)
                print(f"O valor em Celcius é {resultado} °C")
                return
            
            case "9":
                c = float(input("Insira o valor em Celcius que deseja saber em Newton: "))
                resultado = CpN(c)
                print(f"O valor em Newton é {resultado}")
                return
            
            case "10":
                r = float(input("Insira o valor em Newton que deseja saber em Celsius: "))
                resultado = NpC(r)
                print(f"O valor em Celcius é {resultado} °C")
                return
            
            
            case "11":
                d = float(input("Insira o valor em Delisle que deseja saber em Newton: "))
                resultado = DpN(d)
                print(f"O valor em Newton é {resultado}")
                return
            
            case "12":
                r = float(input("Insira o valor em Delisle que deseja saber em Celsius: "))
                resultado = DpC(r)
                print(f"O valor em Celcius é {resultado} °C")
                return
            
            case "13":  
                exit()
            
            case _:
                print("Opção inválida")

conversores()
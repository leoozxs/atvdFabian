import conversores as conv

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
        print("13 - Celsius para Réaumur")
        print("14 - Réaumur para Celsius")
        print("15 - Celsius para Rankine")
        print("16 - Rankine para Celsius")
        print("17 - Sair")
         
        op = input("\nQual opção deseja? ")
        
        match(op):
            
            case "1":
                c = float(input("Insira o valor em Celsius que deseja saber em Fahrenheit: "))
                resultado = conv.CpF(c)
                print(f"O valor em Fahrenheit é {resultado} °F")
                return
            
            case "2":
                c = float(input("Insira o valor em Celcius que deseja saber em Kelvin: "))
                resultado = conv.CpK(c)
                print(f"O valor em Kelvin é {resultado} °K")
                return
            
            case "3":
                f = float(input("Insira o valor em Fahrenheit que deseja saber em Celsius: "))
                resultado = conv.FpC(f)
                print(f"O valor em Celsius é {resultado} °C")
                return
            
            case "4":
                k = float(input("Insira o valor em Kelvin que deseja saber em Celsius: "))
                resultado = conv.KpC(k)
                print(f"O valor em Celsius é {resultado} °C")
                return
            
            case "5":
                k = float(input("Insira o valor em Kelvin que deseja saber em Fahrenheit: "))
                resultado = conv.KpF(k)
                print(f"O valor em Fahrenheit é {resultado} °F")
                return
            
            case "6":
                k = float(input("Insira o valor em Kelvin que deseja saber em Celsius: "))
                resultado = conv.KpC(k)
                print(f"O valor em Celsius é {resultado} °C")
                return
            
            case "7":
                c = float(input("Insira o valor em Celsius que deseja saber em RØmer: "))
                resultado = conv.CpR(c)
                print(f"O valor em Romer é {resultado} Rø")
                return
            
            case "8":
                r = float(input("Insira o valor em Romer que deseja saber em Celsius: "))
                resultado = conv.RpC(r)
                print(f"O valor em Celcius é {resultado} °C")
                return
            
            case "9":
                c = float(input("Insira o valor em Celcius que deseja saber em Newton: "))
                resultado = conv.CpN(c)
                print(f"O valor em Newton é {resultado}")
                return
            
            case "10":
                r = float(input("Insira o valor em Newton que deseja saber em Celsius: "))
                resultado = conv.NpC(r)
                print(f"O valor em Celcius é {resultado} °C")
                return
            
            
            case "11":
                d = float(input("Insira o valor em Delisle que deseja saber em Newton: "))
                resultado = conv.DpN(d)
                print(f"O valor em Newton é {resultado}")
                return
            
            case "12":
                d = float(input("Insira o valor em Delisle que deseja saber em Celsius: "))
                resultado = conv.DpC(d)
                print(f"O valor em Celcius é {resultado} °C")
                return
            
            case "13":
                c = float(input("Insira o valor em Celcius que deseja saber em Réaumur: "))
                resultado = conv.CpRm(c)
                print(f"O valor em Réaumur é {resultado}")
                return
            
            case "14":
                r = float(input("Insira o valor em Réaumur que deseja saber em Celsius: "))
                resultado = conv.RmpC(r)
                print(f"O valor em Celcius é {resultado} °C")
                return
            
            case "15":
                c = float(input("Insira o valor em Celcius que deseja saber em Réaumur: "))
                resultado = conv.CpRm(c)
                print(f"O valor em Réaumur é {resultado}")
                return
            
            case "16":
                r = float(input("Insira o valor em Réaumur que deseja saber em Celsius: "))
                resultado = conv.RmpC(r)
                print(f"O valor em Celcius é {resultado} °C")
                return
                return
            
            case "17":  
                exit()
            
            case _:
                print("Opção inválida")

conversores()
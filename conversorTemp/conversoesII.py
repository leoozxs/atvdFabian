def FpC(f):
    c = (f - 32) * 5 / 9
    return c

def CpF(c):
    f = (c * 9 / 5) + 32
    return f

def conversores():
    
    while True:
        print("\nConversores disponíveis:")
        print("1 - Celcius para Fahrenheit")
        print("2 - Fahrenheit para Celsius")
        print("3 - Sair")
        
        op = input("Qual opção deseja? ")
        
        match(op):
            
            case "1":
                c = float(input("Insira o valor em Celsius que deseja saber em Fahrenheit: "))
                resultado = CpF(c)
                print(f"O valor em Fahrenheit é {resultado} °F")
                return
            
            case "2":
                f = float(input("Insira o valor em Fahrenheit que deseja saber em Celsius: "))
                resultado = FpC(f)
                print(f"O valor em Celsius é {resultado} °C")
                return
            
            case "3":
                exit()
            
            case _:
                print("Opção inválida")

conversores()
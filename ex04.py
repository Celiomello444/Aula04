print("calculadora\n")
numero1 = int(input("1º Número: "))
numero2 = int(input("2º Número"))
print("+ soma")
print("- subtração")
print("x multiplicação")
print("/ divisão")
op = input("Escolha uma opção: ")
match op:
    case "+":
        print(f"{numero1} + {numero2} = {numero1+numero2}")
    case "-":   
        print(f"{numero1} - {numero2} = {numero1-numero2}")
        
    case "x":   
        print(f"{numero1} x {numero2} = {numero1*numero2}")
    case "/":   
        print(f"{numero1} / {numero2} = {numero1/numero2}")
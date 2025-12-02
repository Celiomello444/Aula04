Nome = input("Nome: ").upper ()
salariobruto = float (input("Salario Bruto").replace(",","."))

#desconto do inss
if salariobruto >= 3000:
    insss = salariobruto * 0.11
elif salariobruto >= 2000:
    inss = salariobruto * 0.09
else:
    inss = salariobruto * 0.08
#desconto do vale
if salariobruto >= 2000:
    vale = salariobruto * 0.06
else:
    vale = salariobruto *0.05

    #Cálculo do bônus
if salariobruto >= 3000:
    bonus = 300
else:
    bonus = 200

 #mostrar o cargo
if salariobruto >= 3000:
    cargo = "acionista" 
elif salariobruto >= 2000:
    cargo = "Gerente"
else:
    cargo = "vendedor"                      
salarioliquido=salariobruto-(inss+vale)+bonus

#salarioliquido = salariobruto - inss - vale + bonus

print("sida das informações:")
print(f"nome: {Nome}")
print(f"Salario Bruto R$: {salariobruto:.2f}" .replace('.',','))
print(f"inss R$: {inss:.2f}".replace('.',','))
print(f"vale Transporte R$: {vale:.2f}".replace('.',','))
print(f"bônus R$: {bonus:.2f}".replace('.',','))
print(f"Cargo: {cargo}")
print(f"Salarioliquido R$: {salarioliquido:.2f}".replace('.',','))
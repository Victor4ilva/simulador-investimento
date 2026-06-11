deposito=float(input("Insira o valor do deposito: "))
taxa=float(input("Insira o valor do taxa de juros: "))
mes=1
saldo=deposito


while mes <= 24:
    saldo=saldo+((saldo*taxa)/100)
    print(f"mes {mes}: o Saldo é de = {saldo:5.2f} R$")
    mes+=1
print(f"Total de ganho com juros nesse periodo foi de {saldo-deposito:5.2f} R$")


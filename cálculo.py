
#PROJETO SISTEMA DE CÁLCULOS DE TARIFAS DE TRANSPORTES

print("SISTEMA DE TARIFA DE TRANSPORTE")
print("********************************")
print("")
print("Boas-vindas ao Sistema de Cálculo de Tarifas de Transportes!")
print("")
print("CATEGORIAS DE PASSAGEIROS:")
print("1.Estudante")
print("2.Trabalhador")
print("3.Idoso")
print("4.Comum")
print("5.SAIR")

print("")
t = 0
n = int(input("Digite o número de sua categoria: "))

match n:
    case 1:
        km = float(input("Informe a quantidade de quilomêtros rodados: "))
        t = (km * 2.50) * 0.5
    case 2:
        km = float(input("Informe a quantidade de quilomêtros rodados: "))
        t = (km * 2.50) * 0.2
        t = (km * 2.50) - t
    case 3:
        print("")
    case 4:
        km = float(input("Informe a quantidade de quilomêtros rodados: "))
        t = (km * 2.50)

    case 5:
        print("Obrigado! Volte Sempre!")
    case _:
        print("Categoria inválida.")

if n == 5:
    print("")
elif n != 1 and n !=2 and n !=3 and n !=4 and n !=5:
    print("")
elif n == 3:
    print("Sua passagem é gratuita.")
else:
    print(f"O valor de sua passagem é: R${t:.2f}.")

 
def calculo():
    while True:
        número = float(input("Digite um número (Para sair apenas aperte enter): "))
        calculador = input("forma de operar: ")
        numero = float(input("Digite o proximo número: "))
        if calculador == "+":
            print(número + numero)
        elif calculador == "x":
            print (número * numero)
        elif calculador == "-":
            print (número - numero)
        elif calculador == ":":
            divisão = número / numero
            print (f"{divisão:.2}")

while True:
    try:
        opção = int(input("\nOque deseja fazer?\n1.Fazer Operações\n2.Sair\n"))

        match opção:

            case 1:
                calculo()
            case 2:
                break
            case _:
                print ("Opção invalida")
    except ValueError:
        print ("Utilize apenas números")

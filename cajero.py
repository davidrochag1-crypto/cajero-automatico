saldo = 1000
operaciones = int(input("¿Cuántas operaciones desea realizar? "))

for i in range(operaciones):
    print("\n\t.:MENU:.")
    print("1. Ingresar dinero en la cuenta")
    print("2. Retirar dinero de la cuenta")
    print("3. Mostrar dinero disponible")
    print("4. Salir")
    
    opcion = int(input("Digite una opción del menú: "))
    print()
    
    if opcion == 1:
        extra = float(input("¿Cuánto dinero desea ingresar? -> "))
        if extra < 0:
            print("No puede ingresar una cantidad negativa.")
        else:
            saldo += extra
            print(f"Dinero en la cuenta: {saldo}")
    
    elif opcion == 2:
        retirar = float(input("¿Cuánto dinero desea retirar? -> "))
        if retirar < 0:
            print("No puede retirar una cantidad negativa.")
        elif retirar > saldo:
            print("No tiene esa cantidad de dinero.")
        else:
            saldo -= retirar
            print(f"Dinero en la cuenta: {saldo}")
    
    elif opcion == 3:
        print(f"Dinero disponible: {saldo}")
    
    elif opcion == 4:
        print("Gracias por utilizar su cajero.")
        break
    
    else:
        print("Se equivocó de opción de menú.")

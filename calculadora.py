while True:
    print("====================================")
    print("calculadora")
    print("====================================")
    print("opcion 1 +")
    print("opcion 2 -")
    print("opcion 3 x")
    print("opcion 4 /")
    print("opcion q salir")
    print("====================================")
    opcion = str(input("selecciona una obcion: "))

    if opcion == "q":
        break

    num1 = int(input("dime el primer numero "))
    num2 = int(input("dime el segundo numero "))

    suma = num1 + num2
    resta = num1 - num2
    multiplicaion = num1 * num2
    if num2 != 0:
        divicion = num1 / num2

    if opcion == "1":
        print("el resultado es: ", suma )
    elif opcion == "2":
        print("el resultado es: ", resta )
    elif opcion == "3":
        print("el resultado es: ", multiplicaion )
    elif opcion == "4":
        if num2 != 0:
            print("el resultado es: ", divicion)
        else:
            print("no se puede dividir entre 0")

    print
    input("preciona enter para continuar")
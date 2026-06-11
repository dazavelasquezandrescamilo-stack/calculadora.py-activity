while True:
    print("====================================")
    print("calculadora")
    print("====================================")
    print("opcion 1 +")
    print("opcion 2 -")
    print("opcion 3 x")
    print("opcion 4 /")
    print("opcion 5 potencia")
    print("opcion q salir")
    print("====================================")
    opcion = str(input("selecciona una obcion: "))

    if opcion == "q":
        break

    num1 = int(input("dime el primer numero "))
    num2 = int(input("dime el segundo numero "))

    if opcion == "1":
        resultado = num1 + num2
        print("el resultado es: ", resultado )
    elif opcion == "2":
        resultado = num1 - num2
        print("el resultado es: ", resultado )
    elif opcion == "3":
        resultado = num1 * num2
        print("el resultado es: ", resultado )
    elif opcion == "4":
        if num2 != 0:
            resultado = num1 / num2
            print("el resultado es: ", resultado)
        else:
            print("no se puede dividir entre 0")
    elif opcion == "5":
        resultado = num1 ** num2
        print("el resultado es:", resultado)

    print
    input("preciona enter para continuar")
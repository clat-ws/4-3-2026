saldo = 1000
opcion = 0 
while (opcion !=4):
    print("Bienvenido a tu banca digital!")
    print("1. Consultar saldo")
    print("2. Ingresar dinero")
    print("3. Retirar dinero")
    print("4. Salir")
    opcion = int(input("ingresa uno de los números en base a las opciones que ves en pantalla: "))
    if opcion == 1:
        print("Tu saldo actual es:", + saldo)
    elif opcion == 2:
        ingreso = int(input("Ingresa la suma que quisieras agregar"))
        saldo = saldo + ingreso
        print("Tu saldo actual es:", + saldo)
    elif opcion == 3:
         ingreso = int(input("Ingresa la cantidad que quisieras retirar"))
         saldo = saldo - ingreso
         print("Tu saldo actual es:", + saldo)
    elif opcion == 4:
        break
    
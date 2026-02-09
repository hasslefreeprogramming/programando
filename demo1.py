

edad =int(input("Ingresar edad: "))

opcion = 0

while(opcion < 1 or opcion > 3):
    print("Elija una opción para su edad \n");
    print("1 Es un número Perfecto");
    print("2 Es un número Defectivo");
    print("3 Es un número Abumdante");

    opcion =int(input("opcion: "))


suma = 0

if opcion == 1:
    # Evaluar número perfecto
    for i in range(edad - 1, 0, -1):
        if edad % i == 0:
            suma += i

    if edad == suma:
        print(f"Su edad {edad} es perfecto")
    else:
        print(f"Su edad {edad} NO es perfecto")

elif opcion == 2:
    # Evaluar número defectivo
    for i in range(edad - 1, 0, -1):
        if edad % i == 0:
            suma += i

    if edad > suma:
        print(f"Su edad {edad} es defectivo")
    else:
        print(f"Su edad {edad} NO es defectivo")

elif opcion == 3:
    # Evaluar número abundante
    for i in range(edad - 1, 0, -1):
        if edad % i == 0:
            suma += i

    if suma > 2 * edad:
        print(f"Su edad {edad} es abundante")
    else:
        print(f"ESu edad {edad} NO es abundante")

else:
    print("Opción no válida")

 
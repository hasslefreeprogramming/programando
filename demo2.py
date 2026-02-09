
def suma_divisores_propios(n: int) -> int:
    """Suma los divisores propios de n (excluye n)."""
    if n <= 1:
        return 0

    suma = 1  # 1 siempre es divisor propio para n>1
    # Recorremos hasta sqrt(n) para optimizar
    i = 2
    while i * i <= n:
        if n % i == 0:
            suma += i
            otro = n // i
            if otro != i:   # evitar sumar dos veces si es cuadrado perfecto
                suma += otro
        i += 1

    return suma



def clasificar_numero(n: int) -> str:
    """Clasifica n como perfecto, defectivo o abundante (definición estándar)."""
    s = suma_divisores_propios(n)
    if s == n:
        return "perfecto"
    elif s < n:
        return "defectivo"
    else:
        return "abundante"


def main():
    try:
        edad = int(input("Ingresar edad: "))

        if edad <= 0:
            print("Por favor ingresa un entero positivo.")
            return

        opcion = 0
            
        while(opcion < 1 or opcion > 3):
            print("Elija una opción para su edad \n");
            print("1 Es un número Perfecto");
            print("2 Es un número Defectivo");
            print("3 Es un número Abumdante");

            opcion =int(input("opcion: "))


        suma = suma_divisores_propios(edad)

        if opcion == 1:
            print(f"Su edad {edad} {'es' if suma == edad else 'NO es'} número perfecto")

        elif opcion == 2:
            print(f"Su edad {edad} {'es' if suma < edad else 'NO es'} número defectivo")

        elif opcion == 3:
            print(f"Su edad {edad} {'es' if suma > edad else 'NO es'} número abundante")

        else:
            print("Opción no válida")

        # Extra opcional: mostrar clasificación general
        if opcion < 3:
            print(f"\nSu edad {edad} es un número {clasificar_numero(edad)}")

    except ValueError:
        print("Entrada inválida. Asegúrate de escribir números enteros.")


main()


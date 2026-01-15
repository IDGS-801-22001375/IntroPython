'''
Crear un menu que tenga las siguientes opciones:
1. suma
2. resta
3. multiplicacion
4. division
5. Salir
'''

def suma(num1, num2):
    return num1 + num2
    
def resta(num1, num2):
    return num1 - num2

def multiplicacion(num1, num2):
    return num1 * num2

def division(num1, num2):
    return num1 / num2


def main():
    print("Calculadora...")
    num1 = int(input("Ingrese el primer numero: "))
    num2 = int(input("Ingrese el segundo numero: "))
    opcion = int(input("Ingrese la opcion, 1-sumar 2-restar 3-multiplicar 4-dividir 5-salir: "))

    if opcion == 1:
        print("La suma es: ", suma(num1, num2))
    elif opcion == 2:
        print("La resta es: ", resta(num1, num2))
    elif opcion == 3:
        print("La multiplicacion es: ", multiplicacion(num1, num2))
    elif opcion == 4:
        print("La division es: ", division(num1, num2))
    elif opcion == 5:
        print("Saliendo...")
    else:
        print("Opcion no valida")

if __name__ == "__main__":
    main()
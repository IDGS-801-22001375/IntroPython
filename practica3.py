'''
Tabla de multiplicar
'''

num1 = int(input("Ingrese el primer numero: "))
num2 = 0

for i in range(1, 11):
    num2 += 1
    print(f"{num1} x {num2} = {num1 * num2}")

'''
Practica, pedir 20 numeros y guardarlos en una lista, ordenarla de menor a mayor y mostrarla
tambien nos diga cuantos son repetidos y cuantas veces se repitieron, separarlos entre pares e impares
'''
lista = []

for i in range(20):
    val = int(input(f"Ingresa el valor {i+1}: "))
    lista.append(val)

lista.sort()
print(f"Lista ordenada: {lista}")

print("Repetidos:")
contados = []
for num in lista:
    cantidad = lista.count(num)
    if cantidad > 1 and not num in contados:
        print(f"El número {num} se repite {cantidad} veces")
        contados.append(num)


pares = []
impares = []
for num in lista:
    if num % 2 == 0:
        pares.append(num)
    else:
        impares.append(num)

print(f"Pares: {pares}")
print(f"Impares: {impares}")

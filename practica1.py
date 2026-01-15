'''
Operacion de multiplicación de a x b utilizando sumas
a=3
b=4
salida: 3+3+3+3=12
'''

a = 3
b = 4
suma = 0
tem = ""
i = 0

while i < b:
    suma += a 
    tem += str(a)
    
    if i < b - 1:
        tem += "+"
    
    i += 1

print(f"{tem}={suma}")
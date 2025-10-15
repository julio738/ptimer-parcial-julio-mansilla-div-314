# Carga aleatoria de un array de flotantes [30 %] 

# Enunciado: 
# Crear un algoritmo que realice la carga aleatoria de un arreglo unidimensional de números reales (flotantes). El tamaño del arreglo debe ser de 10 elementos. 

# Requisitos: 
# ● Mostrar el arreglo completo una vez cargado. 
# ● Validar que realmente se ingresen números, si se ingresan letras o cualquier otra cosa pedir un reingreso de datos. 
# ● Explicar brevemente cómo funciona el algoritmo: ¿qué hace cada parte?, ¿cómo funciona la carga aleatoria? 

# array_numeros_flotantes = [None] * 10
# respuesta = "si"

# print(f"Array antes de la carga: {array_numeros_flotantes}")
# contador = 0

# while respuesta == "si" and contador < 10:
#     entrada = input("Ingrese un número flotante: ")

#     # Validacion manual con ord() y for i in range
#     es_valido = True
#     for i in range(len(entrada)):
#         caracter = entrada[i]
#         if ord(caracter) < 48 or ord(caracter) > 57:
#             if caracter != ".":
#                 # print("Caracter inválido:", caracter)
#                 es_valido = False
#                 print(" ERROR! - Reingrese un caracter valido!")

#                 break

#     if  es_valido == False:
#         continue  # vuelve a pedir el numero

#     numero = float(entrada)

#     indice = int(input("Ingrese la posicion donde desea guardar el dato: "))

#     # Validacion del indice
#     while indice >= len(array_numeros_flotantes) or indice < 0:
#         indice = int(input("Posición inválida. Reingrese la posicion: "))

#     # Guardar el dato en la posicion valida
#     array_numeros_flotantes[indice] = numero
#     print(f"Dato guardado en índice {indice}.")
#     print(f"Estado actual del array: {array_numeros_flotantes}")

#     respuesta = input("¿Desea continuar? (si / no): ")
#     while respuesta != "si" and respuesta != "no":
#         respuesta = input("Reingrese su respuesta (si / no): ")

#     contador += 1

#     if contador == 10:
#         print("El array ya se llenó")

# for i in range(len(array_numeros_flotantes)):
#     if array_numeros_flotantes[i] != None:
#         print(f"{array_numeros_flotantes[i]} - Índice: {i}")





























# Enunciado: Implementar una de las siguientes funciones de manera recursiva
# : a) Factorial b) Fibonacci c) Potencia (base elevada al exponente) 
# Explicar el funcionamiento de la misma y además: ● Explicar cuál es el caso base de la recursión elegida. ● Responder
# : ¿Es realmente eficiente el uso de recursividad para resolver este problema? ¿Por qué sí o por qué no? 2 






# def calcular_factorial(numero:int) -> int: 
#     # n! = n * (n -1)!
#     if numero == 0 or numero == 1:# C  
#         resultado = 1
#     else:
#         if numero > 0:
#             resultado = numero * calcular_factorial(numero -1)
#         else:
          
#             resultado = print("No se puede calcular el factorial!.")
    
#     return resultado

# resultado = calcular_factorial(4)
# print(resultado)







# 3. Cadenas – Vocales duplicadas [40 %] Enunciado: 
# Crear una función que reciba una cadena de caracteres y retorne una nueva cadena, eliminando las vocales repetidas, conservando solo la primera aparición de cada una. El resultado debe mantener el orden original de los caracteres.
#🔸 Condiciones: ● Las vocales se consideran iguales sin importar si están en mayúsculas o minúsculas. Ejemplo: 'A' y 'a' cuentan como la misma vocal. ● Solo se eliminan las vocales repetidas. Las consonantes siempre se mantienen. ● Sólo debe utilizarse: ○ ord() y chr() para trabajar con caracteres. ○ Algoritmia básica vista en clase (estructuras de control como if, for, variables auxiliares, moverse entre posiciones, etc.). ○ No deben usarse métodos de cadenas como lower(), find(), count(), etc. 
# 🔸 Ejemplo: ● Entrada:  Hola Mundo Mariano Chau ● Salida:   Hola Mund Mrin Ch 
# 🔸 Además deben explicar: ● ¿Cómo identificaron si un carácter era una vocal? ● ¿Cómo evitaron agregar vocales repetidas? ● ¿Qué estrategia usaron para preservar el orden de la cadena? ● ¿Por qué debo retornar una nueva cadena y no puedo modificar la original? 







def eliminar_vocales_repetidas(cadena):
    cadena_auxiliar = ""
    # Bandera para cada vocal
    a_vista = False
    e_vista = False
    i_vista = False
    o_vista = False
    u_vista = False

    for i in range(len(cadena)):
        letra = cadena[i]
        ascii = ord(letra)
        if ascii == 65 or ascii == 97:  # A/a
            if a_vista == False:
                cadena_auxiliar += letra
                a_vista = True
        elif ascii == 69 or ascii == 101:  # E/e
            if e_vista == False:
                cadena_auxiliar += letra
                e_vista = True
        elif ascii == 73 or ascii == 105:  # I/i
            if i_vista == False:
                cadena_auxiliar += letra
                i_vista = True
        elif ascii == 79 or ascii == 111:  # O/o
            if o_vista == False:
                cadena_auxiliar += letra
                o_vista = True
        elif ascii == 85 or ascii == 117:  # U/u
            if u_vista == False:
                cadena_auxiliar += letra
                u_vista = True
        else:
            cadena_auxiliar += letra  # No es vocal, se conserva

    return cadena_auxiliar


cadena = "Hola julio como estas?"
resultado = eliminar_vocales_repetidas(cadena)
print("Texto sin vocales repetidas:")
print(resultado)
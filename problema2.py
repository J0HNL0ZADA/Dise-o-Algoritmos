# Algoritmo huffman
# valores de cada una de las palabras
frecuencia = {"ERROR":45, 
              "INFO":120,
              "WARN":30,
              "DEBUG":80,
              "TRACE":15
            }

nodos = []
for palabra in frecuencia:
    nodos.append((frecuencia[palabra],palabra))

print("nodos inciales: ")
print(nodos)

while len(nodos)> 1: #mientras halla un en la lista, se sigue uniendo
    nodos.sort(key=lambda x: x[0]) #ordenar de menor a mayor
    #lambda hace que tome la primera posicion de cada tupla, ordena por el valor de la palabra, mas no la palabra

    #toma los dos menores    
    izq = nodos.pop(0) #pop saca el elemento de la lista 
    der = nodos.pop(0)

    #hace un nuevo nodo
    print("\nse unen: ", izq, "y", der)

    #NUEVO nodo
    nuevo_valor = izq[0] + der[0]
    nuevo_nombre = (izq[1], der[1]) #guarda a quienes estan unidos

    nodos.append((nuevo_valor,nuevo_nombre))

    print("nuevo nodo",(nuevo_valor,nuevo_nombre))
    print("lista actual ",nodos)

arbol = nodos[0]
print("\nArbol final")
print(arbol)

# ------------------------------------------------------------------
# Cambio a codigos
#se asignan bits a las palabras
codigos = {
        "INFO":"0",
        "DEBUG":"10",
        "ERROR":"110",
        "TRACE":"1110",
        "WARN":"1111"
}

print("\nCódigos Huffman:")
for palabra in codigos:
    print(palabra, "=", codigos[palabra])


# Bits sin compresión
# 5 palabras distintas -> se necesitan 3 bits fijos
total_palabras = sum(frecuencia.values())
bits_sin = total_palabras * 3

# Bits con compresión
bits_con = 0

for palabra in frecuencia:
    frecuente = frecuencia[palabra]
    bits_codigo = len(codigos[palabra])
    bits_con += frecuente * bits_codigo

# Ahorro
ahorro = ((bits_sin - bits_con) / bits_sin) * 100  #compara bits normales con bits comprimidos 

print("\nRESULTADOS")
print("Bits sin compresión:", bits_sin)
print("Bits con compresión:", bits_con)
print("Ahorro:", round(ahorro, 2), "%")
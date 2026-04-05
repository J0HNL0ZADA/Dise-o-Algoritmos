import heapq

def dijkstra(grafo, inicio):
    """
    Encuentra la distancia mínima desde 'inicio'
    a todos los demás nodos del grafo ponderado.
    Complejidad: O((V + E) log V)
    """
    distancias = {nodo: float('inf') for nodo in grafo}
    distancias[inicio] = 0
    heap = [(0, inicio)]  # (costo, nodo)
    predecesores = {nodo: None for nodo in grafo}

    while heap:
        costo_actual, nodo_actual = heapq.heappop(heap)

        if costo_actual > distancias[nodo_actual]:
            continue

        for vecino, peso in grafo[nodo_actual]:
            nuevo_costo = costo_actual + peso
            if nuevo_costo < distancias[vecino]:
                distancias[vecino] = nuevo_costo
                predecesores[vecino] = nodo_actual
                heapq.heappush(heap, (nuevo_costo, vecino))

    return distancias, predecesores

def reconstruir_ruta(predecesores, inicio, fin):
    ruta = []
    actual = fin
    while actual is not None:
        ruta.append(actual)
        actual = predecesores[actual]
    return ruta[::-1]

metro = {
    "Portal Norte":   [("Toberín",1)],
    "Toberín":        [("Portal Norte",1),( "Calle 142",1)],
    "Calle 142":      [("Toberín",1), ("Calle 127",1)],
    "Calle 127":      [("Calle 142",1),( "Pepe Sierra",1), ("Alcalá",1)],
    "Pepe Sierra":    [("Calle 127",1), ("Niza",1)],
    "Alcalá":         [("Calle 127",1), ("Calle 100",1)],
    "Niza":           [("Pepe Sierra",1), ("Calle 100",1)],
    "Calle 100":      [("Alcalá",1), ("Niza",1), ("Virrey",1)],
    "Virrey":         [("Calle 100",1), ("Centro",1)],
    "Centro":         [("Virrey",1), ("Portal Sur",1)],
    "Portal Sur":     [("Centro",1)],
}

# -----------------------------------------------
# MENU

inicio = True
while inicio:
    print("""
          
        bienvenidos a la nueva estacion de bogotá
        
            |------------| MENÚ |------------|
            | 1.Realizar viaje               |
            | 3.Salir                        |
            |--------------------------------|
        """)
    
    select = input("Elige una opción: ")
    if select == "1":
        print("""      
        Estos son todos los destinos disponibles:
              
            |----------------|--------------|
            |  Portal Norte  |  Alcalá      |
            |  Toberín       |  Niza        |
            |  Calle 142     |  Calle 100   |
            |  Calle 127     |  Virrey      |
            |  Pepe Sierra   |  Centro      |
            |  Portal Sur    |              |
            |----------------|--------------|   
            """)
        print("digita el nombre de los lugares tal como aparece")
        origen = input("Escribe tu origen ")
        destino = input("Escribe tu destino ")

        distancias, pred = dijkstra(metro, origen)
        ruta = reconstruir_ruta(pred, origen, destino)

        print(f"Distancia origen     → destino: {distancias[f'{destino}']} paradas")
        # → Distancia origen     → destino: 442 km
        print(f"Ruta óptima: {' → '.join(ruta)}")
        # → Ruta óptima: origen  → Ibagué → destino

        input("Continuar...")

    elif select == "3":
        print("¡Hasta luego!")
        ejecutando = False

    else:
        print("Opción no válida, intenta de nuevo.")
        input("continuar..")


        

        
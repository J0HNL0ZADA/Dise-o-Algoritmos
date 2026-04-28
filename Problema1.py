# Algoritmo greedy

def cambio_greedy(monto,billetes):

    # ordena los billetes de mayor a menor
    billetes.sort(reverse = True) 
    resultado = []
    for billete in billetes:
        while monto >= billete:
            monto -= billete
            resultado.append(billete)
    return resultado

monto = 87500
# billetes disponibles
billetes = [50000,20000,10000,5000,1000]
# guarda lo que retorna
resultado = cambio_greedy(monto,billetes)
print(resultado)


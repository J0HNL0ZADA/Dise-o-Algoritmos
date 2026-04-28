# mochila
# ============================================================
# KNAPSACK 0/1 - Inversión en Startups
# ============================================================

# Datos de los proyectos
nombres  = ["HealthTech", "AI Startup", "GreenTech", "Fintech"]
roi      = [7, 9, 4, 6]   # valor que aporta cada uno (en millones)
costo    = [3, 5, 2, 4]   # cuánto cuesta cada uno   (en millones)
presupuesto = 10           # capacidad máxima de la mochila

n = len(nombres)           # cantidad de proyectos = 4

# -------------------------------------------------------
# la tabla dp llena de ceros
# filas    = proyectos (0 a n)
# columnas = presupuesto posible (0 a 10)
# -------------------------------------------------------
dp = []
for i in range(n + 1):          # una fila extra para el caso "sin proyectos"
    fila = [0] * (presupuesto + 1)
    dp.append(fila)

# -------------------------------------------------------
print("LLENANDO TABLA DP:")
print("=" * 50)

for i in range(1, n + 1):               # recorre cada proyecto
    for w in range(presupuesto + 1):    # recorre cada presupuesto posible

        # Opción a, no incluir este proyecto (tomar el valor de la fila anterior)
        sin_proyecto = dp[i-1][w]

        # Opción b, si incluir este proyecto (solo si alcanza el presupuesto)
        con_proyecto = 0
        if costo[i-1] <= w:
            con_proyecto = roi[i-1] + dp[i-1][w - costo[i-1]]

        # Me quedo con el mayor
        dp[i][w] = max(sin_proyecto, con_proyecto)

    print(f"  Fila {i} ({nombres[i-1]:10}): {dp[i]}")

# -------------------------------------------------------
print(f"\nROI MÁXIMO POSIBLE: ${dp[n][presupuesto]}M")

# -------------------------------------------------------
print("\nBACKTRACKING - Proyectos elegidos:")
print("=" * 50)

elegidos = []
w = presupuesto                  # empezamos desde el presupuesto máximo

for i in range(n, 0, -1):       # recorremos filas de abajo hacia arriba
    # Si el valor cambió respecto a la fila anterior, este proyecto fue incluido
    if dp[i][w] != dp[i-1][w]:
        elegidos.append(nombres[i-1])
        w -= costo[i-1]          # restamos su costo para seguir rastreando
        print(f" O {nombres[i-1]} incluido — presupuesto restante: ${w}M")
    else:
        print(f" X {nombres[i-1]} NO incluido")

costo_total = sum(costo[nombres.index(p)] for p in elegidos)
roi_total   = sum(roi[nombres.index(p)]   for p in elegidos)

print("\nRESUMEN DE INVERSIÓN:")
print("=" * 50)
print(f"  Proyectos elegidos: {elegidos}")
print(f"  Costo total:        ${costo_total}M de ${presupuesto}M")
print(f"  ROI total:          ${roi_total}M")
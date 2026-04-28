# LCS
v1 = "DEPLOY-PROD-DB-01"
v2 = "DEVELOP-DEBUG-01"

def lcs(x, y):
    m = len(x) 
    n = len(y)

    dp = [[0]*(n+1) for i in range(m+1)] #se crea la tabla dp

    # se encarga de llenar la tabla 
    for i in range(1, m+1):
        for j in range(1, n+1):
            if x[i-1]== y[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1 #valores iguales, sumar 1 en diagonal
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1]) #toma el valor mayor mas cercano
                
    print("TABLA DP:")
    print("=" * 50)
    print(f"     {'  '.join(f'{c:>2}' for c in '-' + y)}")  # encabezado v2
    for i in range(m + 1):
        etiqueta = '-' if i == 0 else x[i-1]               # etiqueta v1
        print(f"  {etiqueta}  {'  '.join(f'{dp[i][j]:>2}' for j in range(n + 1))}")

# PASO 4: Backtracking — reconstruir la subsecuencia
    print("\nBACKTRACKING:")
    print("=" * 50)
    resultado = ""
    i = m
    j = n
    while i > 0 and j > 0:
        if x[i-1] == y[j-1]:              # si los caracteres son iguales, pertenecen a la LCS
            resultado = x[i-1] + resultado # agregamos al inicio
            i -= 1
            j -= 1
            print(f"  ✅ '{x[i]}' coincide — lo agregamos a la LCS")
        elif dp[i-1][j] > dp[i][j-1]:     # subir
            i -= 1
        else:                              # ir a la izquierda
            j -= 1

    return dp[m][n], resultado

# ============================================================
# EJECUTAR
# ============================================================
longitud, subsecuencia = lcs(v1, v2)

print(f"\nRESUMEN FINAL:")
print("=" * 50)
print(f"  v1:  {v1}  (largo: {len(v1)})")
print(f"  v2:  {v2}  (largo: {len(v2)})")
print(f"  LCS: {subsecuencia}")
print(f"  Longitud LCS: {longitud} caracteres")
print(f"\n¿QUÉ SIGNIFICA EN VERSIONADO?")
print("=" * 50)
print(f"  Los {longitud} caracteres '{subsecuencia}' son la parte")
print(f"  en común entre ambas versiones del archivo.")
print(f"  Todo lo demás fue modificado entre v1 y v2.")
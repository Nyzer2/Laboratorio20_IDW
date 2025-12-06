def generar_espiral(N):
    matriz = [[0 for _ in range(N)] for _ in range(N)]
    num = 1
    top, bottom = 0, N - 1
    left, right = 0, N - 1  
    while num <= N * N:
        for i in range(left, right + 1):
            matriz[top][i] = num
            num += 1
        top += 1
        for i in range(top, bottom + 1):
            matriz[i][right] = num
            num += 1
        right -= 1
        for i in range(right, left - 1, -1):
            matriz[bottom][i] = num
            num += 1
        bottom -= 1
        for i in range(bottom, top - 1, -1):
            matriz[i][left] = num
            num += 1
        left += 1
    return matriz 
def imprimir_matriz(matriz):
    for fila in matriz:
        print(" ".join(f"{num:2d}" for num in fila))

def main():
    while True:
        while True:
            entrada = input("Ingresa un número N mayor o igual a 3: ")
            if entrada.isdigit():
                N = int(entrada)
                if N >= 3:
                    break
                else:
                    print("N debe ser mayor o igual a 3.")
            else:
                print("Ingresa un número entero válido.")
        matriz = generar_espiral(N)
        imprimir_matriz(matriz)
        continuar = input("\n¿Quieres generar otra matriz? (s/n): ").strip().lower()
        if continuar != 's':
            break
main()

import math
def normalizar_puro(lista, modo):
    if not lista:
        return []
    if modo not in ["minmax", "zscore", "unit"]:
        raise ValueError("Modo inválido. Usa 'minmax', 'zscore' o 'unit'.")
    nueva_lista = lista.copy()
    if modo == "minmax":
        min_val = min(nueva_lista)
        max_val = max(nueva_lista)
        if max_val == min_val:
            return [0.0] * len(nueva_lista)
        for i in range(len(nueva_lista)):
            nueva_lista[i] = (nueva_lista[i] - min_val) / (max_val - min_val)
    
    elif modo == "zscore":
        n = len(nueva_lista)
        media = sum(nueva_lista) / n
        suma_cuadrados = sum((x - media) ** 2 for x in nueva_lista)
        desviacion = math.sqrt(suma_cuadrados / n)
        if desviacion == 0:
            return [0.0] * len(nueva_lista)
        for i in range(len(nueva_lista)):
            nueva_lista[i] = (nueva_lista[i] - media) / desviacion
    
    elif modo == "unit":
        norma = math.sqrt(sum(x ** 2 for x in nueva_lista))
        if norma == 0:
            return [0.0] * len(nueva_lista)
        for i in range(len(nueva_lista)):
            nueva_lista[i] = nueva_lista[i] / norma
    
    return nueva_lista

def main():
    while True:

        entrada_lista = input("Ingresa una lista de números reales separados por comas (ej. 10,20,30): ")
        try:
            lista = [float(x.strip()) for x in entrada_lista.split(',') if x.strip()]
        except ValueError:
            print("Entrada inválida. Ingresa números separados por comas.")
            continue
        if not lista:
            print("La lista no puede estar vacía.")
            continue
        modo = input("Ingresa el modo de normalización ('minmax', 'zscore' o 'unit'): ").strip().lower()
        if modo not in ["minmax", "zscore", "unit"]:
            print("Modo inválido. Usa 'minmax', 'zscore' o 'unit'.")
            continue
        try:
            resultado = normalizar_puro(lista, modo)
            print(f"Original: {lista}")
            print(f"Normalizado ({modo}): {resultado}")
        except ValueError as e:
            print(e)
        continuar = input("\n¿Quieres normalizar otra lista? (s/n): ").strip().lower()
        if continuar != 's':
            break

if __name__ == "__main__":
    main()
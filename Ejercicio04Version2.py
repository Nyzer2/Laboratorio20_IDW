import numpy as np
def normalizar_numpy(lista, modo):
    if not lista:
        return []
    if modo not in ["minmax", "zscore", "unit"]:
        raise ValueError("Modo inválido. Usa 'minmax', 'zscore' o 'unit'.")
    arr = np.array(lista, dtype=float)
    if modo == "minmax":
        min_val = np.min(arr)
        max_val = np.max(arr)
        if max_val == min_val:
            return [0.0] * len(arr)
        return ((arr - min_val) / (max_val - min_val)).tolist()
    elif modo == "zscore":
        if np.std(arr, ddof=0) == 0:  
            return [0.0] * len(arr)
        return ((arr - np.mean(arr)) / np.std(arr, ddof=0)).tolist()
    
    elif modo == "unit":
        norma = np.linalg.norm(arr)
        if norma == 0:
            return [0.0] * len(arr)
        return (arr / norma).tolist()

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
            resultado = normalizar_numpy(lista, modo)
            print(f"Original: {lista}")
            print(f"Normalizado ({modo}): {resultado}")
        except ValueError as e:
            print(e)
        continuar = input("\n¿Quieres normalizar otra lista? (s/n): ").strip().lower()
        if continuar != 's':
            break
if __name__ == "__main__":
    main()
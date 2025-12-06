def calcular_impuesto_progresivo(ingreso_anual):
    tramos = [
        (0, 20000, 0.0),
        (20000, 50000, 0.10),
        (50000, 100000, 0.20),
        (100000, float('inf'), 0.30)
    ]
    impuesto_total = 0.0
    impuestos_por_tramo = []
    for limite_inferior, limite_superior, tasa in tramos:
        if ingreso_anual > limite_inferior:
            tramo_ingreso = min(ingreso_anual, limite_superior) - limite_inferior
            impuesto_tramo = tramo_ingreso * tasa
            impuesto_total += impuesto_tramo
            impuestos_por_tramo.append((f"[{limite_inferior} - {limite_superior if limite_superior != float('inf') else 'más'}]", impuesto_tramo))
        else:
            break
    return impuestos_por_tramo, impuesto_total

def main():
     while True:
        ingreso_mensual = float(input("Ingresa el ingreso mensual: "))
        ingreso_anual = 12 * ingreso_mensual + 2 * ingreso_mensual
        print(f"Ingreso anual calculado: {ingreso_anual}")
        impuestos_por_tramo, impuesto_total = calcular_impuesto_progresivo(ingreso_anual)
        tasa_efectiva = (impuesto_total / ingreso_anual) * 100 if ingreso_anual > 0 else 0
        print("\nImpuesto por tramo:")
        for tramo, impuesto in impuestos_por_tramo:
            print(f"  {tramo}: {impuesto:.2f}")
        print(f"\nTotal de impuestos: {impuesto_total:.2f}")
        print(f"Tasa efectiva real: {tasa_efectiva:.2f}%")
        continuar = input("\n¿Quieres calcular otro ingreso? (s/n): ").strip().lower()
        if continuar != 's':
            break
if __name__ == "__main__":
    main()

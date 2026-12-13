"""Práctica D4 · Gestor de la caja de un comercio."""



import math

FORMAS_PAGO = ("Efectivo", "Tarjeta", "Bizum")


# ------------------------------------------------------------ entradas
def pedir_importe(mensaje):
    """Pide un importe mayor que cero hasta que sea válido (admite coma)."""
    while True:
        try:
            importe = float(input(mensaje).replace(",", "."))
        except ValueError:
            print("Importe no válido: escribe un número (por ejemplo 12,50).")
            continue
        if not math.isfinite(importe):
            print("Importe no válido.")
            continue
        if importe <= 0:
            print("El importe debe ser mayor que cero.")
            continue
        return round(importe, 2)


def pedir_opcion(mensaje, minimo, maximo):
    """Pide un entero entre minimo y maximo hasta que sea válido."""
    while True:
        try:
            opcion = int(input(mensaje))
        except ValueError:
            print("Escribe un número entero, por favor.")
            continue
        if minimo <= opcion <= maximo:
            return opcion
        print(f"Elige un número entre {minimo} y {maximo}.")


# ------------------------------------------------------------ operaciones
def registrar_venta(ventas):
    """Pide importe y forma de pago y añade la venta a la lista."""
    importe = pedir_importe("Importe de la venta (€): ")
    print("Forma de pago:")
    for numero, forma in enumerate(FORMAS_PAGO, start=1):
        print(f"  {numero}. {forma}")
    eleccion = pedir_opcion("Elige forma de pago: ", 1, len(FORMAS_PAGO))
    forma = FORMAS_PAGO[eleccion - 1]
    ventas.append((importe, forma))
    print(f"Venta registrada: {importe:.2f} € ({forma})")


def anular_ultima(ventas):
    """Anula la última venta registrada, si la hay."""
    if len(ventas) == 0:
        print("No hay ventas que anular.")
        return
    importe, forma = ventas.pop()
    print(f"Venta anulada: {importe:.2f} € ({forma})")


def calcular_resumen(ventas):
    """Devuelve (operaciones, total, media, mayor) recorriendo las ventas.

    Con la lista vacía devuelve (0, 0.0, 0.0, None).
    """
    operaciones = 0                    # contador
    total = 0.0                        # acumulador
    mayor = None                       # extremo: se parte del primer dato
    for importe, _ in ventas:
        operaciones += 1
        total += importe
        if mayor is None or importe > mayor:
            mayor = importe
    media = total / operaciones if operaciones > 0 else 0.0
    return operaciones, total, media, mayor


def total_por_forma(ventas, forma):
    """Total cobrado con una forma de pago concreta."""
    total = 0.0
    for importe, forma_venta in ventas:
        if forma_venta == forma:
            total += importe
    return total


def mostrar_resumen(ventas):
    """Resumen completo del día (se usa al cerrar la caja)."""
    operaciones, total, media, mayor = calcular_resumen(ventas)
    print("=" * 34)
    print("       CIERRE DE CAJA")
    print("=" * 34)
    print(f"Operaciones:     {operaciones}")
    print(f"Total del día:   {total:.2f} €")
    if operaciones > 0:
        print(f"Importe medio:   {media:.2f} €")
        print(f"Venta mayor:     {mayor:.2f} €")
        for forma in FORMAS_PAGO:
            print(f"  {forma:<9}: {total_por_forma(ventas, forma):.2f} €")
    else:
        print("No se ha registrado ninguna venta.")
    print("=" * 34)


def mostrar_menu():
    """Imprime el menú principal."""
    print("\n--- CAJA ---")
    print("1. Registrar venta")
    print("2. Anular última venta")
    print("3. Total del día")
    print("4. Número de operaciones")
    print("5. Importe medio")
    print("6. Venta mayor")
    print("7. Cerrar caja")


def main():
    """Bucle principal del menú."""
    ventas = []
    salir = False                                  # interruptor
    while not salir:
        mostrar_menu()
        opcion = pedir_opcion("Opción: ", 1, 7)
        operaciones, total, media, mayor = calcular_resumen(ventas)

        if opcion == 1:
            registrar_venta(ventas)
        elif opcion == 2:
            anular_ultima(ventas)
        elif opcion == 3:
            print(f"Total del día: {total:.2f} €")
        elif opcion == 4:
            print(f"Operaciones: {operaciones}")
        elif opcion == 5:
            if operaciones == 0:
                print("Todavía no hay ventas: no se puede calcular la media.")
            else:
                print(f"Importe medio: {media:.2f} €")
        elif opcion == 6:
            if operaciones == 0:
                print("Todavía no hay ventas.")
            else:
                print(f"Venta mayor: {mayor:.2f} €")
        else:                                      # opción 7
            mostrar_resumen(ventas)
            salir = True


if __name__ == "__main__":
    main()
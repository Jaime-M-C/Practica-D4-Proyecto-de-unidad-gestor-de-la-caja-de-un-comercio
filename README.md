# Practica-D4-Proyecto-de-unidad-gestor-de-la-caja-de-un-comercio
Aplicación de consola con menú que permite registrar ventas, anular la última,
consultar total, número de operaciones, importe medio y venta mayor, y cerrar
la caja mostrando un resumen.

Patrones usados: contador, acumulador, extremo (venta mayor) e interruptor
(variable 'salir' que controla el menú).
Las ventas se guardan en una lista de tuplas (importe, forma_de_pago) porque
anular la última exige recordar las anteriores.

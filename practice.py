nombre = "Afagh"
edad = 31
print("Hola, me llamo ", nombre, " y tengo ",edad, " anos")

servicio = "Limpieza de datos"
horas = 4
tarifa = 25.0
urgente = True
total = horas * tarifa
print(f"servicio: {servicio} | Total: {total} | urgente: {urgente}")
#f para reemplazo lo que hay entre {} por el valor real de cada variable

clients = ["Ana","Luis","Marta"]
print(clients)      #imprime toda la lista
print(clients[0])   #primer elemento - empieza de cero
print(clients[1])   #segundo elemento
print(len(clients)) #cuentas elemetos tiene la lista
clients.append("Carlos") #para anadir elemento nuevo al final
print(clients[-1]) #el ultimo elemento el primero se empieza de [0] y el ultimo [-1], penultimo [-2]
print(clients[-2]) #el penultimo como he explicado antes

tarea = {
    "titulo": "Limpieza CSV de clientes",
    "horas": 2.5,
    "completada": False,
}
print(tarea["titulo"])
print(tarea["horas"])
tarea["completada"] = True #cambiar el valor de un clave existente
tarea["prioridad"] = "alta" #Anadir un clave nuevo
print(tarea)

horas = float(input("Horas estimadas: "))
tarifa_hora = float(input("Tarifa por hora: "))
gastos = float(input("Gastos por el proyecto: ")) 
impuestos_pct = float(input("Impuestos (%): "))
#input para escribir los datos
#float conviertie lo que escribiste en numero decimal
#int numero entero
bruto = horas * tarifa_hora
base_imponible = bruto - gastos
impuestos = base_imponible * (impuestos_pct/100)
neto = base_imponible - impuestos
print(f"Bruto: {bruto:.2f} | Impuestos: {impuestos:.2f} | Margin neto: {neto:.2f}" )
# :.2f numero redondeado a 2 decimales
print(f"Bruto: {bruto:.2f}")
print(f"Gastos: {gastos:.2f}")
print(f"Impuestos: {impuestos:.2f}")
print(f"Margin neto estimado: {neto:.2f}")
#shift alt flecha abajo se usa para duplicar


# Taller de Python - Guia desarrollada

import math


def leer_entero(mensaje):
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Ingresa un numero entero valido.")


def leer_decimal(mensaje):
    while True:
        try:
            return float(input(mensaje))
        except ValueError:
            print("Ingresa un numero valido.")


def formato_pesos(valor):
    return f"${valor:,.0f}".replace(",", ".")


# PARTE 1 - Variables, tipos de datos y operaciones

def ejercicio_1():
    print("\nEjercicio 1 - Perfil de usuario")
    nombre = input("Nombre de usuario: ")
    edad = leer_entero("Edad: ")
    seguidores = leer_entero("Numero de seguidores: ")
    verificada_texto = input("Cuenta verificada (True o False): ")
    verificada = verificada_texto == "True"

    print("\n--- Perfil ---")
    print("Usuario:", nombre, "| Tipo:", type(nombre))
    print("Edad:", edad, "| Tipo:", type(edad))
    print("Seguidores:", seguidores, "| Tipo:", type(seguidores))
    print("Verificada:", verificada, "| Tipo:", type(verificada))


def ejercicio_2():
    print("\nEjercicio 2 - Factura de una tienda de ropa")
    prenda = input("Nombre de la prenda: ")
    precio = leer_decimal("Precio de la prenda: ")
    cantidad = leer_entero("Cantidad: ")

    subtotal = precio * cantidad
    iva = subtotal * 0.19
    total = subtotal + iva

    print("\n--- Factura ---")
    print("Prenda:", prenda)
    print("Subtotal:", formato_pesos(subtotal))
    print("IVA 19%:", formato_pesos(iva))
    print("Total a pagar:", formato_pesos(total))


def ejercicio_3():
    print("\nEjercicio 3 - Conversor de unidades para un robot")
    metros = leer_decimal("Distancia en metros: ")

    centimetros = metros * 100
    kilometros = metros / 1000
    milimetros = metros * 1000

    print("\n--- Conversiones ---")
    print("Centimetros:", centimetros)
    print("Kilometros:", kilometros)
    print("Milimetros:", milimetros)


def ejercicio_4():
    print("\nEjercicio 4 - Costo de una publicacion en redes")
    fotos = leer_entero("Cantidad de fotos simples: ")
    reels = leer_entero("Cantidad de reels: ")
    stories = leer_entero("Cantidad de stories: ")

    total = fotos * 15000 + reels * 35000 + stories * 8000
    print("Total de la inversion mensual:", formato_pesos(total))


def ejercicio_5():
    print("\nEjercicio 5 - Consumo de datos de streaming")
    horas = leer_decimal("Horas al dia viendo series: ")

    consumo_diario = horas * 1.5
    consumo_semanal = consumo_diario * 7
    consumo_mensual = consumo_diario * 30

    print("Consumo diario:", consumo_diario, "GB")
    print("Consumo semanal:", consumo_semanal, "GB")
    print("Consumo mensual:", consumo_mensual, "GB")


def ejercicio_6():
    print("\nEjercicio 6 - Precio de una pizza")
    personas = leer_entero("Numero de personas: ")
    porciones_por_persona = leer_entero("Porciones que quiere cada persona: ")

    porciones_totales = personas * porciones_por_persona
    pizzas = math.ceil(porciones_totales / 8)
    costo_total = pizzas * 25000

    print("Porciones necesarias:", porciones_totales)
    print("Pizzas completas necesarias:", pizzas)
    print("Costo total:", formato_pesos(costo_total))


# PARTE 2 - Condicionales

def ejercicio_7():
    print("\nEjercicio 7 - Clasificador de canciones")
    duracion = leer_entero("Duracion de la cancion en segundos: ")

    if duracion < 120:
        clasificacion = "Interludio"
    elif duracion <= 210:
        clasificacion = "Cancion corta"
    elif duracion <= 300:
        clasificacion = "Cancion estandar"
    else:
        clasificacion = "Cancion extendida"

    print("Clasificacion:", clasificacion)


def ejercicio_8():
    print("\nEjercicio 8 - Aprobacion de credito para emprendimiento")
    ingresos = leer_decimal("Ingresos mensuales: ")
    credito = leer_decimal("Monto del credito solicitado: ")
    meses = leer_entero("Meses de antiguedad laboral: ")

    cumple_ingresos = ingresos > 2000000
    cumple_monto = credito <= ingresos * 3
    cumple_antiguedad = meses > 6

    if cumple_ingresos and cumple_monto and cumple_antiguedad:
        print("Credito aprobado.")
    else:
        print("Credito rechazado.")
        if not cumple_ingresos:
            print("- No cumple: ingresos mayores a $2.000.000")
        if not cumple_monto:
            print("- No cumple: el credito no debe superar 3 veces los ingresos")
        if not cumple_antiguedad:
            print("- No cumple: debe tener mas de 6 meses de antiguedad")


def ejercicio_9():
    print("\nEjercicio 9 - Sistema de categorias de jugador")
    puntuacion = leer_entero("Puntuacion del jugador: ")

    if puntuacion < 1000:
        categoria = "Bronce"
    elif puntuacion <= 4999:
        categoria = "Plata"
    elif puntuacion <= 9999:
        categoria = "Oro"
    else:
        categoria = "Diamante"

    print("Categoria:", categoria)
    if categoria == "Oro" or categoria == "Diamante":
        print("Eres elegible para el torneo nacional.")


def ejercicio_10():
    print("\nEjercicio 10 - Validador de contrasena")
    contrasena = input("Ingresa una contrasena: ")

    longitud_valida = len(contrasena) > 6
    no_es_comun = contrasena != "123456" and contrasena != "password"

    if longitud_valida and no_es_comun:
        print("Contrasena segura.")
    else:
        print("Contrasena insegura.")
        if not longitud_valida:
            print("- Debe tener mas de 6 caracteres.")
        if not no_es_comun:
            print("- No puede ser '123456' ni 'password'.")


def ejercicio_11():
    print("\nEjercicio 11 - Calculadora de envios")
    distancia = leer_decimal("Distancia en kilometros: ")
    valor_pedido = leer_decimal("Valor del pedido: ")

    if valor_pedido > 50000:
        costo_envio = 0
    elif distancia < 2:
        costo_envio = 2500
    elif distancia <= 5:
        costo_envio = 4000
    elif distancia <= 10:
        costo_envio = 6500
    else:
        costo_envio = 10000

    print("Costo del envio:", formato_pesos(costo_envio))


def ejercicio_12():
    print("\nEjercicio 12 - Recomendador de serie")
    estado = input("Estado de animo: ").lower()

    if estado == "feliz":
        print("Te recomiendo 'Brooklyn Nine-Nine' en Netflix.")
    elif estado == "triste":
        print("Te recomiendo 'This Is Us' en Star+.")
    elif estado == "aburrido":
        print("Te recomiendo 'Nuestro Planeta' en Netflix.")
    elif estado == "emocionado":
        print("Te recomiendo 'The Boys' en Prime Video.")
    else:
        print("No tengo recomendacion para ese estado.")


# PARTE 3 - Ciclos

def ejercicio_13():
    print("\nEjercicio 13 - Lista de reproduccion")
    cantidad = leer_entero("Cuantas canciones tiene la lista: ")

    for posicion in range(1, cantidad + 1):
        cancion = input(f"Nombre de la cancion {posicion}: ")
        print(posicion, "-", cancion)

    print("Total de canciones:", cantidad)


def ejercicio_14():
    print("\nEjercicio 14 - Contador de likes")
    publicaciones = leer_entero("Cuantas publicaciones tiene la cuenta: ")

    total_likes = 0
    max_likes = -1
    publicacion_mayor = 0

    for numero in range(1, publicaciones + 1):
        likes = leer_entero(f"Likes de la publicacion {numero}: ")
        total_likes += likes
        if likes > max_likes:
            max_likes = likes
            publicacion_mayor = numero

    if publicaciones > 0:
        promedio = total_likes / publicaciones
    else:
        promedio = 0

    print("Total de likes:", total_likes)
    print("Promedio de likes por publicacion:", promedio)
    print("Publicacion con mas likes:", publicacion_mayor)


def ejercicio_15():
    print("\nEjercicio 15 - Menu de una tienda de mascotas")
    consultas = 0
    opcion = ""

    while opcion != "4":
        print("\n1. Ver precio de comida para perro")
        print("2. Ver precio de comida para gato")
        print("3. Ver precio de juguetes")
        print("4. Salir")
        opcion = input("Elige una opcion: ")

        if opcion == "1":
            print("Comida para perro:", formato_pesos(45000))
            consultas += 1
        elif opcion == "2":
            print("Comida para gato:", formato_pesos(38000))
            consultas += 1
        elif opcion == "3":
            print("Juguetes:", formato_pesos(22000))
            consultas += 1
        elif opcion == "4":
            print("Saliendo...")
        else:
            print("Opcion invalida.")

    print("Consultas realizadas antes de salir:", consultas)


def ejercicio_16():
    print("\nEjercicio 16 - Simulador de carga de bateria")
    bateria = leer_entero("Porcentaje inicial de bateria (0 a 100): ")

    if bateria < 0:
        bateria = 0
    elif bateria > 100:
        bateria = 100

    while bateria < 100:
        print("Bateria:", bateria, "%")
        bateria += 10
        if bateria > 100:
            bateria = 100

    print("Bateria:", bateria, "%")
    print("Bateria completamente cargada.")


def ejercicio_17():
    print("\nEjercicio 17 - Control de inventario basico")
    producto_1 = "Cuaderno"
    producto_2 = "Lapicero"
    producto_3 = "Morral"
    precio_1 = 6000
    precio_2 = 2500
    precio_3 = 55000
    inventario_1 = 5
    inventario_2 = 8
    inventario_3 = 3
    opcion = ""

    while opcion != "4":
        print("\n--- Inventario ---")
        print("1.", producto_1, "-", formato_pesos(precio_1), "- Stock:", inventario_1)
        print("2.", producto_2, "-", formato_pesos(precio_2), "- Stock:", inventario_2)
        print("3.", producto_3, "-", formato_pesos(precio_3), "- Stock:", inventario_3)
        print("4. Salir")
        opcion = input("Producto vendido: ")

        if opcion == "1":
            if inventario_1 > 0:
                inventario_1 -= 1
                print("Venta realizada:", producto_1)
            else:
                print("Producto agotado.")
        elif opcion == "2":
            if inventario_2 > 0:
                inventario_2 -= 1
                print("Venta realizada:", producto_2)
            else:
                print("Producto agotado.")
        elif opcion == "3":
            if inventario_3 > 0:
                inventario_3 -= 1
                print("Venta realizada:", producto_3)
            else:
                print("Producto agotado.")
        elif opcion == "4":
            print("Fin del inventario.")
        else:
            print("Opcion invalida.")


def ejercicio_18():
    print("\nEjercicio 18 - Tabla de propinas")
    cuenta = leer_decimal("Valor de la cuenta: ")

    for porcentaje in range(5, 26, 5):
        propina = cuenta * porcentaje / 100
        print(f"Propina del {porcentaje}% -> {formato_pesos(propina)}")


def ejercicio_19():
    print("\nEjercicio 19 - Adivina el numero")
    numero_secreto = 42
    intentos = 0
    numero = None

    while numero != numero_secreto:
        numero = leer_entero("Adivina el numero: ")
        intentos += 1

        if numero > numero_secreto:
            print("Muy alto.")
        elif numero < numero_secreto:
            print("Muy bajo.")
        else:
            print("Correcto.")

    print("Lo lograste en", intentos, "intentos.")


def ejercicio_20():
    print("\nEjercicio 20 - Simulador de reproducciones")
    meta = 1000000
    reproducciones = leer_entero("Reproducciones actuales: ")
    crecimiento_diario = leer_entero("Reproducciones nuevas por dia: ")
    dias = 0

    if crecimiento_diario <= 0:
        print("El crecimiento diario debe ser mayor que cero.")
        return

    while reproducciones < meta:
        dias += 1
        reproducciones += crecimiento_diario
        print("Dia", dias, "- Reproducciones:", reproducciones)

    print("Tardo", dias, "dias en llegar a la meta.")


# PARTE 4 - Funciones y modularizacion

def calcular_imc(peso, altura):
    return peso / (altura ** 2)


def clasificar_imc(imc):
    if imc < 18.5:
        return "Bajo peso"
    if imc < 25:
        return "Normal"
    if imc < 30:
        return "Sobrepeso"
    return "Obesidad"


def mostrar_resultado_imc(nombre, imc, clasificacion):
    print("\n--- Reporte de IMC ---")
    print("Nombre:", nombre)
    print("IMC:", round(imc, 2))
    print("Clasificacion:", clasificacion)


def ejercicio_21():
    print("\nEjercicio 21 - Funciones para una app de fitness")
    nombre = input("Nombre: ")
    peso = leer_decimal("Peso en kg: ")
    altura = leer_decimal("Altura en metros: ")

    if altura <= 0:
        print("La altura debe ser mayor que cero.")
        return

    imc = calcular_imc(peso, altura)
    clasificacion = clasificar_imc(imc)
    mostrar_resultado_imc(nombre, imc, clasificacion)


def pedir_datos_proyecto():
    nombre = input("Nombre del proyecto: ")
    inversion = leer_decimal("Inversion solicitada: ")
    innovacion = leer_entero("Puntaje de innovacion (1 a 10): ")
    return nombre, inversion, innovacion


def evaluar_proyecto(inversion, innovacion):
    if innovacion >= 8 and inversion <= 50000000:
        return "Financiado"
    if innovacion >= 5 and inversion <= 100000000:
        return "En revision"
    return "Rechazado"


def mostrar_resultado_proyecto(nombre, decision):
    print("Proyecto:", nombre)
    print("Decision:", decision)


def ejercicio_22():
    print("\nEjercicio 22 - Sistema de evaluacion para un concurso")
    continuar = "si"

    while continuar == "si":
        nombre, inversion, innovacion = pedir_datos_proyecto()
        decision = evaluar_proyecto(inversion, innovacion)
        mostrar_resultado_proyecto(nombre, decision)
        continuar = input("Desea evaluar otro proyecto? (si/no): ").lower()


def consumo_streaming(horas):
    return horas * 1.5


def consumo_redes(publicaciones):
    return publicaciones * 0.05


def consumo_videollamadas(horas):
    return horas * 0.8


def resumen_total(streaming, redes, videollamadas):
    total = streaming + redes + videollamadas
    print("\n--- Resumen de datos moviles ---")
    print("Streaming:", streaming, "GB")
    print("Redes:", redes, "GB")
    print("Videollamadas:", videollamadas, "GB")
    print("Total:", total, "GB")


def ejercicio_23():
    print("\nEjercicio 23 - Calculadora de datos moviles")
    horas_streaming = leer_decimal("Horas de streaming: ")
    publicaciones = leer_entero("Publicaciones en redes: ")
    horas_videollamadas = leer_decimal("Horas de videollamadas: ")

    datos_streaming = consumo_streaming(horas_streaming)
    datos_redes = consumo_redes(publicaciones)
    datos_videollamadas = consumo_videollamadas(horas_videollamadas)
    resumen_total(datos_streaming, datos_redes, datos_videollamadas)


def mostrar_menu_foodtruck():
    print("\n--- Menu Food Truck ---")
    print("1. Hamburguesa - $18.000")
    print("2. Perro caliente - $12.000")
    print("3. Papas - $8.000")
    print("4. Gaseosa - $4.000")
    print("5. Salir")


def calcular_subtotal_foodtruck(producto, cantidad):
    if producto == "1":
        return "Hamburguesa", 18000 * cantidad
    if producto == "2":
        return "Perro caliente", 12000 * cantidad
    if producto == "3":
        return "Papas", 8000 * cantidad
    if producto == "4":
        return "Gaseosa", 4000 * cantidad
    return "Producto invalido", 0


def mostrar_resumen_pedido(nombre_producto, subtotal):
    iva = subtotal * 0.19
    total = subtotal + iva
    print("\n--- Resumen del pedido ---")
    print("Producto:", nombre_producto)
    print("Subtotal:", formato_pesos(subtotal))
    print("IVA:", formato_pesos(iva))
    print("Total:", formato_pesos(total))
    return total


def ejercicio_24():
    print("\nEjercicio 24 - Sistema de pedidos para un food truck")
    total_ventas = 0
    opcion = ""

    while opcion != "5":
        mostrar_menu_foodtruck()
        opcion = input("Elige un producto: ")

        if opcion in ["1", "2", "3", "4"]:
            cantidad = leer_entero("Cantidad: ")
            nombre_producto, subtotal = calcular_subtotal_foodtruck(opcion, cantidad)
            total = mostrar_resumen_pedido(nombre_producto, subtotal)
            total_ventas += total
        elif opcion == "5":
            print("Cerrando ventas del dia...")
        else:
            print("Opcion invalida.")

    print("Total acumulado de ventas:", formato_pesos(total_ventas))


def mostrar_destinos():
    print("\n--- Agencia de viajes ---")
    print("1. Cartagena - $850.000 por persona")
    print("2. Medellin - $620.000 por persona")
    print("3. San Andres - $1.200.000 por persona")
    print("4. Salir")


def precio_destino(opcion):
    if opcion == "1":
        return "Cartagena", 850000
    if opcion == "2":
        return "Medellin", 620000
    if opcion == "3":
        return "San Andres", 1200000
    return "Destino invalido", 0


def calcular_total_viaje(precio_base, personas, codigo):
    subtotal = precio_base * personas
    descuento_grupo = 0
    descuento_codigo = 0

    if personas > 4:
        descuento_grupo = subtotal * 0.10

    total_despues_grupo = subtotal - descuento_grupo

    if codigo == "VIAJA2024":
        descuento_codigo = total_despues_grupo * 0.15

    total = total_despues_grupo - descuento_codigo
    return subtotal, descuento_grupo, descuento_codigo, total


def mostrar_cotizacion(destino, personas, subtotal, descuento_grupo, descuento_codigo, total):
    print("\n--- Cotizacion del viaje ---")
    print("Destino:", destino)
    print("Personas:", personas)
    print("Subtotal:", formato_pesos(subtotal))
    print("Descuento por grupo:", formato_pesos(descuento_grupo))
    print("Descuento por codigo:", formato_pesos(descuento_codigo))
    print("Total a pagar:", formato_pesos(total))


def ejercicio_25():
    print("\nEjercicio 25 - Reto final: App de viajes")
    opcion = ""
    cotizaciones = 0

    while opcion != "4":
        mostrar_destinos()
        opcion = input("Elige un destino: ")

        if opcion in ["1", "2", "3"]:
            destino, precio = precio_destino(opcion)
            personas = leer_entero("Cuantas personas viajan: ")
            codigo = input("Codigo de descuento (si no tiene, presiona Enter): ")
            subtotal, desc_grupo, desc_codigo, total = calcular_total_viaje(
                precio, personas, codigo
            )
            mostrar_cotizacion(destino, personas, subtotal, desc_grupo, desc_codigo, total)
            cotizaciones += 1
        elif opcion == "4":
            print("Saliendo de la app de viajes...")
        else:
            print("Opcion invalida.")

    print("Cotizaciones realizadas:", cotizaciones)


def mostrar_menu_principal():
    print("\n========== TALLER DE PYTHON ==========")
    print("Elige un ejercicio del 1 al 25.")
    print("Escribe 0 para salir.")


def main():
    ejercicios = {
        "1": ejercicio_1,
        "2": ejercicio_2,
        "3": ejercicio_3,
        "4": ejercicio_4,
        "5": ejercicio_5,
        "6": ejercicio_6,
        "7": ejercicio_7,
        "8": ejercicio_8,
        "9": ejercicio_9,
        "10": ejercicio_10,
        "11": ejercicio_11,
        "12": ejercicio_12,
        "13": ejercicio_13,
        "14": ejercicio_14,
        "15": ejercicio_15,
        "16": ejercicio_16,
        "17": ejercicio_17,
        "18": ejercicio_18,
        "19": ejercicio_19,
        "20": ejercicio_20,
        "21": ejercicio_21,
        "22": ejercicio_22,
        "23": ejercicio_23,
        "24": ejercicio_24,
        "25": ejercicio_25,
    }

    opcion = ""
    while opcion != "0":
        mostrar_menu_principal()
        opcion = input("Opcion: ")

        if opcion == "0":
            print("Programa finalizado.")
        elif opcion in ejercicios:
            ejercicios[opcion]()
        else:
            print("Opcion invalida.")


if __name__ == "__main__":
    main()

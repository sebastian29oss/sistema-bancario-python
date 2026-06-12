"""
Simulador de Sistema Bancario Automatizado (Cajero Automático)
Autor: Sebastian (sebastian29oss)
Fecha: Junio 2026

Este módulo simula las operaciones esenciales de un cajero automático mediante una 
interfaz de línea de comandos (CLI). Está diseñado aplicando principios de modularidad, 
control de excepciones y optimización de estructuras de datos en memoria.
"""

def mostrar_menu_principal():
    """
    Despliega el menú de acceso general en la consola.
    
    Por qué se usa: Centraliza la interfaz de bienvenida para mantener el flujo limpio.
    Retorna:
        str: La opción seleccionada por el usuario eliminando espacios en blanco.
    """
    print("\n--- CAJERO AUTOMÁTICO ---")
    print("1. Ingresar")
    print("2. Salir")
    return input("Elige una opción: ").strip()


def mostrar_menu_usuario():
    """
    Despliega las opciones transaccionales para un usuario autenticado.
    
    Por qué se usa: Aísla la lógica de operaciones bancarias de la lógica de autenticación.
    Retorna:
        str: La opción transaccional elegida.
    """
    print("\n--- MENÚ DE USUARIO ---")
    print("1. Consultar saldo")
    print("2. Retirar dinero")
    print("3. Consignar dinero")
    print("4. Cerrar sesión")
    return input("¿Qué te gustaría hacer? ").strip()


def solicitar_monto(mensaje):
    """
    Solicita y valida que las entradas monetarias sean valores numéricos reales positivos.
    
    Por qué es la mejor opción: El uso de un bloque try-except (Manejo de Excepciones) 
    evita que el programa falle críticamente (runtime crash) si el usuario ingresa 
    caracteres alfabéticos o símbolos en lugar de números.
    
    Parámetros:
        mensaje (str): Texto personalizado que se le muestra al usuario en consola.
    Retorna:
        float: El monto numérico validado y listo para operaciones aritméticas.
    """
    while True:
        try:
            monto = float(input(mensaje))
            if monto < 0:
                print("Error: El monto no puede ser un valor negativo.")
                continue
            return monto
        except ValueError:
            # Captura el error de conversión de tipo si ingresan texto
            print("Error de tipo: Por favor, ingresa un valor numérico válido (Ej: 50000 o 150.50).")


def ejecutar_cajero():
    """
    Función principal que administra el estado global del cajero y la sesión.
    
    Justificación de Estructura de Datos (Diccionarios Anidados):
    Se utiliza un diccionario para la base de datos simulada en memoria. Es la mejor 
    opción porque la búsqueda de llaves (usuarios) tiene una complejidad temporal de O(1) 
    en promedio (tiempo constante). Esto garantiza que la validación de credenciales 
    sea instantánea sin importar si existen 2 o millones de usuarios, simulando el 
    comportamiento indexado de una base de datos relacional real.
    """
    # Simulación de Base de Datos relacional usando Tablas Hash (Diccionarios en Python)
    usuarios = {
        "sebas": {"contraseña": "1234", "saldo": 89999.0},
        "maria": {"contraseña": "456", "saldo": 33939.0}
    }

    while True:
        opcion_principal = mostrar_menu_principal()
        
        if opcion_principal == "1":
            # .strip() remueve espacios accidentales y .lower() estandariza la búsqueda
            usuario = input("Usuario: ").strip().lower()
            password = input("Contraseña: ")
            
            # Validación O(1) de existencia de usuario y coincidencia de clave
            if usuario in usuarios and usuarios[usuario]["contraseña"] == password:
                print(f"\n¡Bienvenido de nuevo, {usuario}!")
                
                # Ciclo anidado que mantiene activa la sesión exclusiva del usuario
                while True:
                    opcion_usuario = mostrar_menu_usuario()
                    saldo_actual = usuarios[usuario]["saldo"]
                    
                    if opcion_usuario == "1":
                        # Formateo de cadenas (f-strings) con separador de miles y dos decimales
                        print(f"Tu saldo actual es: ${saldo_actual:,.2f}")
                        
                    elif opcion_usuario == "2":
                        retiro = solicitar_monto("¿Cuánto deseas retirar? ")
                        # Lógica de control para prevención de saldos en descubierto
                        if retiro > saldo_actual:
                            print("Transacción rechazada: Saldo insuficiente.")
                        else:
                            # Operador de asignación compuesta para actualizar el estado directamente
                            usuarios[usuario]["saldo"] -= retiro
                            print(f"Retiro exitoso. Nuevo saldo: ${usuarios[usuario]['saldo']:,.2f}")
                            
                    elif opcion_usuario == "3":
                        consignar = solicitar_monto("¿Cuánto quieres consignar? ")
                        usuarios[usuario]["saldo"] += consignar
                        print(f"Consignación exitosa. Nuevo saldo: ${usuarios[usuario]['saldo']:,.2f}")
                        
                    elif opcion_usuario == "4":
                        print("Cerrando sesión de manera segura. Volviendo al menú principal...")
                        break
                    else:
                        print("Opción no válida en el menú de usuario.")
            else:
                print("Acceso denegado: Usuario o contraseña incorrectos.")
                
        elif opcion_principal == "2":
            print("Conexión finalizada. Gracias por usar nuestro sistema financiero.")
            break
        else:
            print("Opción no válida. Intente de nuevo.")


# Bloque protector estándar de Python (Entry Point)
# Por qué se usa: Asegura que el script solo corra si es ejecutado directamente 
# y no si es importado como un módulo desde otro archivo de software.
if _name_ == "_main_":
    ejecutar_cajero()

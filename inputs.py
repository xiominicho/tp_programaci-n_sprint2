# Módulo inputs
import validaciones

def recolectar_datos():
    """Llama a las validaciones específicas para cada dato del servidor."""
    # Listas de opciones permitidas
    opciones_so = ["linux", "windows server"]
    opciones_firewall = ["activo", "inactivo"]
    opciones_servidor = ["web", "Web", "base de datos", "archivos"]

    # Introducción de datos con validaciones numéricas
    cpu = validaciones.validar_numero("Ingrese % de uso de CPU (0-100): ", 0, 100)
    ram = validaciones.validar_numero("Ingrese % de memoria RAM (0-100): ", 0, 100)
    espacio_libre_gb = validaciones.validar_numero("Ingrese espacio libre en disco en GB (0-10000): ", 0, 10000)
    us_conectados = validaciones.validar_numero("Ingrese cantidad de usuarios conectados: ", 0, 100000)
    procesos_activos = validaciones.validar_numero("Ingrese cantidad de procesos activos: ", 0, 50000)
    
    # Introducción de opciones según las opciones de las listas
    sistema_operativo = validaciones.validar_opcion_cerrada("Ingrese sistema operativo (linux / windows server): ", opciones_so)
    estado_firewall = validaciones.validar_opcion_cerrada("Ingrese estado del firewall (activo / inactivo): ", opciones_firewall)
    servidor = validaciones.validar_opcion_cerrada("Ingrese tipo de servidor (web / base de datos / archivos): ", opciones_servidor)
    
    # Introducción de datos con validación de cadenas de texto
    nombre_servidor = validaciones.validar_texto("Ingrese el nombre del servidor: ", "servidor")
    nombre_administrador = validaciones.validar_texto("Ingrese el nombre del administrador responsable: ", "admin")
    
    return cpu, ram, espacio_libre_gb, us_conectados, procesos_activos, estado_firewall, servidor, nombre_servidor, nombre_administrador
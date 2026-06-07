# Módulo main
import inputs
import calculos
import reglas
import output

def ejecutar_sistema():
    # Solicitud y validación de datos
    cpu, ram, espacio_libre, usuarios, procesos, firewall, tipo_srv, nom_srv, admin = inputs.recolectar_datos()
    
    # Cálculos
    carga, presion, recursos = calculos.calcular_indicadores(cpu, ram, usuarios, procesos, espacio_libre)
    
    # Evaluación de reglas
    estado = reglas.evaluar_sistema(cpu, ram, espacio_libre, usuarios, procesos, firewall, tipo_srv, carga, presion, recursos)
    
    # Generación de alertas y visualización del diagnóstico
    output.mostrar_diagnostico(nom_srv, admin, estado, cpu, ram, espacio_libre, firewall, usuarios, procesos)
ejecutar_sistema()
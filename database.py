# En esta función vamos a hacer dos cosas,
# la primera es cargar los usuarios del archivo CSV
# la segunda es agregar nuevos usuarios al archivo csv
# Vamos a utilizar el metodo natico de Python para usar los csv

import csv
import os

# Nombres de los archivos que actuarán como bases de datos
ARCHIVO_USUARIOS = 'usuarios.csv'
ARCHIVO_RESULTADOS = 'resultados_poker.csv'

def inicializar_archivos():
    """Crea los archivos CSV con sus cabeceras si no existen."""
    if not os.path.exists(ARCHIVO_USUARIOS):
        with open(ARCHIVO_USUARIOS, mode='w', newline='', encoding='utf-8') as f:
            escritor = csv.writer(f)
            escritor.writerow(['username', 'password', 'perfil', 'estado'])
            
    if not os.path.exists(ARCHIVO_RESULTADOS):
        with open(ARCHIVO_RESULTS, mode='w', newline='', encoding='utf-8') as f:
            escritor = csv.writer(f)
            escritor.writerow(['fecha', 'username', 'puntos_ganados', 'mano_final', 'resultado'])

def cargar_usuarios():
    """Lee el CSV y retorna una lista de diccionarios con los usuarios."""
    usuarios = []
    if not os.path.exists(ARCHIVO_USUARIOS):
        return usuarios
    
    with open(ARCHIVO_USUARIOS, mode='r', encoding='utf-8') as f:
        lector = csv.DictReader(f)
        for fila in lector:
            usuarios.append(fila)
    return usuarios

def guardar_usuarios_completo(lista_usuarios):
    """Sobrescribe el archivo CSV con la lista actualizada de usuarios."""
    with open(ARCHIVO_USUARIOS, mode='w', newline='', encoding='utf-8') as f:
        campos = ['username', 'password', 'perfil', 'estado']
        escritor = csv.DictWriter(f, fieldnames=campos)
        escritor.writeheader()
        escritor.writerows(lista_usuarios)

def registrar_nuevo_usuario(username, password):
    """Añade un usuario nuevo al final del archivo en modo 'append'."""
    with open(ARCHIVO_USUARIOS, mode='a', newline='', encoding='utf-8') as f:
        campos = ['username', 'password', 'perfil', 'estado']
        escritor = csv.DictWriter(f, fieldnames=campos)
        escritor.writerow({
            'username': username,
            'password': password,
            'perfil': 'lector',   # Rol inicial por defecto
            'estado': 'activo'    # Estado inicial por defecto
        })

def guardar_resultado_poker(fecha, username, puntos_ganados, mano_final, resultado):
    """Registra el resultado de una partida de poker en el archivo correspondiente."""
    with open(ARCHIVO_RESULTADOS, mode='a', newline='', encoding='utf-8') as f:
        campos = ['fecha', 'username', 'puntos_ganados', 'mano_final', 'resultado']
        escritor = csv.DictWriter(f, fieldnames=campos)
        escritor.writerow({
            'fecha': fecha,
            'username': username,
            'puntos_ganados': puntos_ganados,
            'mano_final': mano_final,
            'resultado': resultado
        })

def cargar_resultados():
    """Lee y retorna el historial de partidas del archivo CSV."""
    resultados = []
    if not os.path.exists(ARCHIVO_RESULTADOS):
        return resultados
    with open(ARCHIVO_RESULTADOS, mode='r', encoding='utf-8') as f:
        lector = csv.DictReader(f)
        for fila in lector:
            resultados.append(fila)
    return resultados
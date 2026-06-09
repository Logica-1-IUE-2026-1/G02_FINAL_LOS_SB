import logging
import database
import auth
import admin
import gameplay

# Configuración inicial del sistema de Logs (Se guardará en 'sistema.log')
logging.basicConfig(
    filename='sistema.log',
    level=logging.INFO,
    format='%(asctime)s - [%(levelname)s] - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

def despliega_menu_lector(user):
    while True:
        print(f"\n=== MENÚ LECTOR (Usuario: {user['username']}) ===")
        print("1. Consultar Historial de Resultados")
        print("2. Cerrar Sesión")
        opc = input("Seleccione una opción: ").strip()
        
        if opc == "1":
            admin.ver_todos_los_resultados()
        elif opc == "2":
            print("Sesión cerrada.")
            break
        else:
            print("Opción inválida.")

def despliega_menu_jugador(user):
    while True:
        print(f"\n=== MENÚ JUGADOR (Usuario: {user['username']}) ===")
        print("1. Consultar Historial de Resultados")
        print("2. Jugar Partida de Poker")
        print("3. Cerrar Sesión")
        opc = input("Seleccione una opción: ").strip()
        
        if opc == "1":
            admin.ver_todos_los_resultados()
        elif opc == "2":
            gameplay.jugar_partida(user)
        elif opc == "3":
            print("Sesión cerrada.")
            break
        else:
            print("Opción inválida.")

def despliega_menu_admin(user):
    while True:
        print(f"\n=== PANEL DE CONTROL ADMINISTRADOR ===")
        print("1. Consultar Historial de Resultados")
        print("2. Jugar Partida de Poker")
        print("3. Modificar Perfiles y Jugadores")
        print("4. Cerrar Sesión")
        opc = input("Seleccione una opción: ").strip()
        
        if opc == "1":
            admin.ver_todos_los_resultados()
        elif opc == "2":
            gameplay.jugar_partida(user)
        elif opc == "3":
            admin.modificar_jugadores()
        elif opc == "4":
            print("Sesión cerrada.")
            break
        else:
            print("Opción inválida.")

def main():
    # Asegurar que existan las bases de datos antes de arrancar
    database.inicializar_archivos()
    logging.info("--- Sistema de Poker Inicializado Correctamente ---")
    
    while True:
        print("\n=====================================")
        print("      SISTEMA DE AUTENTICACIÓN       ")
        print("=====================================")
        print("1. Iniciar Sesión")
        print("2. Registrarse como Lector")
        print("3. Salir del Programa")
        opc = input("Seleccione una opción: ").strip()
        
        if opc == "1":
            usuario_logueado = auth.iniciar_sesion()
            if usuario_logueado:
                if usuario_logueado['perfil'] == 'admin':
                    despliega_menu_admin(usuario_logueado)
                elif usuario_logueado['perfil'] == 'jugador':
                    despliega_menu_jugador(usuario_logueado)
                elif usuario_logueado['perfil'] == 'lector':
                    despliega_menu_lector(usuario_logueado)
        elif opc == "2":
            auth.registrar_usuario()
        elif opc == "3":
            print("¡Gracias por utilizar el sistema!")
            logging.info("--- Sistema Cerrado por el Usuario ---")
            break
        else:
            print("Opción incorrecta. Intente de nuevo.")

if __name__ == "__main__":
    main()

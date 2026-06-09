import database
import logging

def ver_todos_los_resultados():
    """Despliega en pantalla de forma ordenada los resultados del CSV."""
    resultados = database.cargar_resultados()
    if not resultados:
        print("\nNo hay registros de partidas de Poker aún.")
        return

    print("\n=================== HISTORIAL DE PARTIDAS DE POKER ===================")
    print(f"{'Fecha':<20} | {'Usuario':<15} | {'Puntos':<8} | {'Mano Final':<20} | {'Resultado':<10}")
    print("-" * 80)
    for r in resultados:
        print(f"{r['fecha']:<20} | {r['username']:<15} | {r['puntos_ganados']:<8} | {r['mano_final']:<20} | {r['resultado']:<10}")
    print("=======================================================================")

def modificar_jugadores():
    """Submenú administrativo para buscar, bloquear y editar perfiles."""
    print("\n--- GESTIÓN DE JUGADORES / PERFILES ---")
    target_username = input("Ingrese el username del usuario a modificar: ").strip()

    usuarios = database.cargar_usuarios()
    usuario_target = None

    # Buscar el usuario objetivo
    for u in usuarios:
        if u['username'].lower() == target_username.lower():
            usuario_target = u
            break

    if not usuario_target:
        print("El usuario especificado no existe.")
        return

    while True:
        print(f"\nUsuario Seleccionado: [{usuario_target['username']}]")
        print(f"Perfil Actual: [{usuario_target['perfil']}] | Estado Actual: [{usuario_target['estado']}]")
        print("1. Bloquear Perfil")
        print("2. Desbloquear Perfil")
        print("3. Cambiar Contraseña")
        print("4. Cambiar Perfil / Rol")
        print("5. Volver al Menú Anterior")
        
        opc = input("Seleccione una opción: ").strip()
        
        if opc == "1":
            usuario_target['estado'] = 'bloqueado'
            print("Estado cambiado a: BLOQUEADO.")
            logging.info(f"Admin bloqueó al usuario: {usuario_target['username']}")
        elif opc == "2":
            usuario_target['estado'] = 'activo'
            print("Estado cambiado a: ACTIVO.")
            logging.info(f"Admin desbloqueó al usuario: {usuario_target['username']}")
        elif opc == "3":
            nueva_pass = input("Ingrese la nueva contraseña: ").strip()
            if nueva_pass:
                usuario_target['password'] = nueva_pass
                print("Contraseña actualizada con éxito.")
                logging.info(f"Admin cambió la contraseña de: {usuario_target['username']}")
            else:
                print("Operación cancelada. Contraseña vacía.")
        elif opc == "4":
            print("Seleccione el nuevo perfil:")
            print("1. lector\n2. jugador\n3. admin")
            p_opc = input("Opción: ").strip()
            if p_opc == "1":
                usuario_target['perfil'] = 'lector'
            elif p_opc == "2":
                usuario_target['perfil'] = 'jugador'
            elif p_opc == "3":
                usuario_target['perfil'] = 'admin'
            print(f"Perfil actualizado a: {usuario_target['perfil']}")
            logging.info(f"Admin cambió el rol de {usuario_target['username']} a {usuario_target['perfil']}")
        elif opc == "5":
            # Al salir del submenú guardamos todos los cambios hechos en memoria hacia el CSV
            database.guardar_usuarios_completo(usuarios)
            print("Cambios guardados en la base de datos.")
            break
        else:
            print("Opción inválida.")
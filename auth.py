import logging
import database

def registrar_usuario():
    """Gestiona el registro de un nuevo usuario en el sistema."""
    print("\n--- REGISTRO DE NUEVO USUARIO ---")
    username = input("Ingrese un nombre de usuario: ").strip()
    
    if not username:
        print("El usuario no puede estar vacío.")
        return

    usuarios = database.cargar_usuarios()
    # Verificar si el usuario ya existe (insensible a mayúsculas/minúsculas)
    for u in usuarios:
        if u['username'].lower() == username.lower():
            print("Error: El nombre de usuario ya se encuentra registrado.")
            return

    password = input("Ingrese su contraseña: ").strip()
    if not password:
        print("La contraseña no puede estar vacía.")
        return

    database.registrar_nuevo_usuario(username, password)
    print(f"¡Usuario '{username}' registrado exitosamente como LECTOR!")
    logging.info(f"Nuevo usuario registrado: {username} (Rol: lector)")

def iniciar_sesion():
    """Controla el flujo de login con un límite estricto de 3 intentos."""
    print("\n--- INICIO DE SESIÓN ---")
    
    # Intentos dinámicos en base a un único usuario ingresado en la corrida
    username = input("Username: ").strip()
    
    for intento in range(1, 4):
        usuarios = database.cargar_usuarios()
        usuario_encontrado = None
        
        # Buscar si el usuario existe
        for u in usuarios:
            if u['username'].lower() == username.lower():
                usuario_encontrado = u
                break
                
        password = input(f"Contraseña (Intento {intento}/3): ").strip()
        
        if usuario_encontrado:
            # Validar si la cuenta está bloqueada primeramente
            if usuario_encontrado['estado'] == 'bloqueado':
                print("Esta cuenta se encuentra BLOQUEADA. Contacte al administrador.")
                logging.error(f"Intento de login denegado: Cuenta '{username}' está bloqueada.")
                return None
            
            # Validar credenciales
            if usuario_encontrado['password'] == password:
                print(f"\n¡Bienvenido de nuevo, {usuario_encontrado['username']}!")
                logging.info(f"Inicio de sesión exitoso: {usuario_encontrado['username']}")
                return usuario_encontrado
        
        print("Usuario o contraseña incorrectos.")
        logging.warning(f"Intento fallido de inicio de sesión para el usuario: '{username}' (Intento {intento}/3)")
        
        # Si llega al tercer intento fallido y el usuario existe, se bloquea automáticamente
        if intento == 3 and usuario_encontrado:
            usuario_encontrado['estado'] = 'bloqueado'
            database.guardar_usuarios_completo(usuarios)
            print("Has superado los 3 intentos. Tu perfil ha sido BLOQUEADO.")
            logging.error(f"El usuario '{username}' ha sido bloqueado automáticamente por exceder intentos.")
            
    return None
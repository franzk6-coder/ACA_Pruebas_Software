import re

usuarios = {}

def validar_correo(correo):
    patron = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(patron, correo) is not None

def registrar_usuario(nombre, correo, contrasena):
    if not nombre or not correo or not contrasena:
        return "Error: todos los campos son obligatorios"

    if not validar_correo(correo):
        return "Error: correo inválido"

    if correo in usuarios:
        return "Error: el usuario ya está registrado"

    usuarios[correo] = {
        "nombre": nombre,
        "contrasena": contrasena
    }

    return "Usuario registrado correctamente"

def iniciar_sesion(correo, contrasena):
    if correo not in usuarios:
        return "Error: usuario no encontrado"

    if usuarios[correo]["contrasena"] != contrasena:
        return "Error: contraseña incorrecta"

    return "Inicio de sesión exitoso"
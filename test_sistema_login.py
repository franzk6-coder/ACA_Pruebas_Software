import unittest
from sistema_login import validar_correo, registrar_usuario, iniciar_sesion, usuarios

class TestSistemaLogin(unittest.TestCase):

    def setUp(self):
        usuarios.clear()

    def test_validar_correo(self):
        self.assertTrue(validar_correo("usuario@gmail.com"))
        self.assertFalse(validar_correo("usuariogmail.com"))

    def test_registrar_usuario(self):
        resultado = registrar_usuario("Carlos Pérez", "carlos@gmail.com", "12345")
        self.assertEqual(resultado, "Usuario registrado correctamente")

        resultado_repetido = registrar_usuario("Carlos Pérez", "carlos@gmail.com", "12345")
        self.assertEqual(resultado_repetido, "Error: el usuario ya está registrado")

    def test_iniciar_sesion(self):
        registrar_usuario("Carlos Pérez", "carlos@gmail.com", "12345")

        resultado_correcto = iniciar_sesion("carlos@gmail.com", "12345")
        self.assertEqual(resultado_correcto, "Inicio de sesión exitoso")

        resultado_incorrecto = iniciar_sesion("carlos@gmail.com", "00000")
        self.assertEqual(resultado_incorrecto, "Error: contraseña incorrecta")

if __name__ == "__main__":
    unittest.main()
usuario_valido = "admin"

pass_valido = "1234"

user_introducido = input("Introduce tu usuario: ")

pass_introducido = input("Introduce tu contraseña: ")

if user_introducido == usuario_valido and pass_introducido == pass_valido:
    print("Usuario y Contraseña correctos, Acceso Concedido")
else:
    print("Usuario o contraseña incorrectos, Acceso denegado")
    
    
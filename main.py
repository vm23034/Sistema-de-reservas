import mysql.connector 

conexion = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="sistema_reservas"
)

cursor = conexion.cursor()

def registrar_cliente():

    nombre = input("Ingrese nombre: ")
    telefono = input("Ingrese telefono: ")
    correo = input("Ingrese correo: ")

    sql = "INSERT INTO clientes(nombre, telefono, correo) VALUES(%s,%s,%s)"
    valores = (nombre, telefono, correo)

    cursor.execute(sql, valores)
    conexion.commit()

    print("Cliente registrado correctamente")


def mostrar_clientes():

    cursor.execute("SELECT * FROM clientes")

    datos = cursor.fetchall()

    print("\nLista de clientes")

    for cliente in datos:
        print(cliente)

while True:

    print("\n===== MENU =====")
    print("1. Registrar cliente")
    print("2. Mostrar clientes")
    print("3. Salir")

    opcion = input("Seleccione una opcion: ")

    if opcion == "1":
        registrar_cliente()

    elif opcion == "2":
        mostrar_clientes()

    elif opcion == "3":
        print("Sistema finalizado")
        break

    else:Usabilidad
        print("Opcion incorrecta")
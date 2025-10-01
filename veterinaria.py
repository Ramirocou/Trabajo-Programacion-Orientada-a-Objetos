from datetime import datetime

# -------------------
# CLASES BASE

class Persona:
    def __init__(self, dni, nombre, direccion, telefono):
        self.__dni = dni
        self.__nombre = nombre
        self.__direccion = direccion        
        self.__telefono = telefono

    def __str__(self):
        return f"{self.__nombre} - {self.__telefono}"

    def getDni(self):
        return self.__dni

    def getNombre(self):
        return self.__nombre

    def setDireccion(self, direccion):
        self.__direccion = direccion

    def setTelefono(self, telefono):
        self.__telefono = telefono

class Cliente(Persona):
    def __init__(self, dni, nombre, direccion, telefono):
        super().__init__(dni, nombre, direccion, telefono)
        self.__mascotas = []

    def agregar_mascota(self, mascota):
        self.__mascotas.append(mascota)

    def eliminar_mascota(self, id_mascota):
        self.__mascotas = [m for m in self.__mascotas if m.getId() != id_mascota]

    def listado_mascotas(self):
        if not self.__mascotas:
            print("No tiene mascotas registradas.")
        else:
            for m in self.__mascotas:
                print(m)

    def getMascotas(self):
        return self.__mascotas

class Veterinario(Persona):
    def __init__(self, dni, nombre, direccion, telefono, matricula, especialidad, disponibilidad=True):
        super().__init__(dni, nombre, direccion, telefono)
        self.__matricula = matricula
        self.__especialidad = especialidad
        self.__disponibilidad = disponibilidad

    def __str__(self):
        estado = "Disponible" if self.__disponibilidad else "No disponible"
        return f"{self.getNombre()} - Matrícula: {self.__matricula} - Especialidad: {self.__especialidad} - {estado}"

    def getDisponibilidad(self):
        return self.__disponibilidad

    def setDisponibilidad(self, disponibilidad):
        self.__disponibilidad = disponibilidad

class Mascota:
    __contador_id = 1
    def __init__(self, nombre, especie, raza, edad):
        if edad < 0:
            raise ValueError("Edad no puede ser negativa.")
        self.__id = Mascota.__contador_id
        Mascota.__contador_id += 1
        self.__nombre = nombre
        self.__especie = especie
        self.__raza = raza
        self.__edad = edad
        self.__historia_clinica = []

    def getNombre(self):
        return self.__nombre

    def getId(self):
        return self.__id

    def agregar_historia(self, consulta):
        self.__historia_clinica.append(consulta)

    def getHistoriaClinica(self):
        if not self.__historia_clinica:
            return "Sin historia clínica."
        return "\n".join(self.__historia_clinica)

    def __str__(self):
        return f"{self.__id} - {self.__nombre} ({self.__especie}, {self.__raza}, {self.__edad} años)"

class Producto:
    def __init__(self, nombre, precio, cantStock=0):
        self.__nombre = nombre
        self.__precio = precio
        self.__cantStock = cantStock

    def __str__(self):
        return f"{self.__nombre} - ${self.__precio} - Stock: {self.__cantStock}"

    def getNombre(self):
        return self.__nombre

    def getStock(self):
        return self.__cantStock

    def vender(self, cantidad):
        if cantidad <= self.__cantStock:
            self.__cantStock -= cantidad
            return True
        return False

class Turno:
    def __init__(self, cliente, mascota, veterinario, fecha):
        self.__cliente = cliente
        self.__mascota = mascota
        self.__veterinario = veterinario
        self.__fecha = fecha

    def __str__(self):
        return f"{self.__fecha} - {self.__mascota.getNombre()} con {self.__veterinario.getNombre()} (Cliente: {self.__cliente.getNombre()})"

    def getVeterinario(self):
        return self.__veterinario

    def getMascota(self):
        return self.__mascota

class Venta:
    def __init__(self, cliente, producto, cantidad):
        self.__cliente = cliente
        self.__producto = producto
        self.__cantidad = cantidad
        self.__fecha = datetime.now()
        self.__total = producto._Producto__precio * cantidad

    def __str__(self):
        return f"{self.__fecha} - Cliente: {self.__cliente.getNombre()} - Producto: {self.__producto.getNombre()} x{self.__cantidad} - Total: ${self.__total}"

# -------------------
# CLASE PRINCIPAL CLINICA

class Clinica:
    def __init__(self):
        self.__clientes = []
        self.__veterinarios = []
        self.__mascotas = []
        self.__productos = []
        self.__turnos = []
        self.__ventas = []

    # ----- CLIENTES -----
    def agregar_cliente(self, cliente):
        self.__clientes.append(cliente)

    def baja_cliente(self, dni):
        cliente = self.busca_cliente(dni)
        if cliente:
            self.__clientes.remove(cliente)
            print("Cliente eliminado.")
        else:
            print("Cliente no encontrado.")

    def modificar_cliente(self, dni, direccion, telefono):
        cliente = self.busca_cliente(dni)
        if cliente:
            cliente.setDireccion(direccion)
            cliente.setTelefono(telefono)
            print("Cliente modificado.")
        else:
            print("Cliente no encontrado.")

    def busca_cliente(self, dni):
        for c in self.__clientes:
            if c.getDni() == dni:
                return c
        return None

    def listado_clientes(self):
        if not self.__clientes:
            print("No hay clientes registrados.")
            return
        for c in self.__clientes:
            print(c)
            c.listado_mascotas()

    # ----- MASCOTAS -----
    def agregar_mascota(self, cliente, mascota):
        cliente.agregar_mascota(mascota)
        self.__mascotas.append(mascota)
        print(f"Mascota registrada con ID: {mascota.getId()}")

    def modificar_mascota(self, id_mascota, nombre=None, especie=None, raza=None, edad=None):
        mascota = self.busca_mascota(id_mascota)
        if mascota:
            if nombre: mascota._Mascota__nombre = nombre
            if especie: mascota._Mascota__especie = especie
            if raza: mascota._Mascota__raza = raza
            if edad is not None:
                if edad >= 0:
                    mascota._Mascota__edad = edad
                else:
                    print("Edad no puede ser negativa.")
            print("Mascota modificada.")
        else:
            print("Mascota no encontrada.")

    def eliminar_mascota(self, cliente, id_mascota):
        mascota = self.busca_mascota(id_mascota)
        if mascota:
            cliente.eliminar_mascota(id_mascota)
            self.__mascotas.remove(mascota)
            print("Mascota eliminada.")
        else:
            print("Mascota no encontrada.")

    def busca_mascota(self, id_mascota):
        for m in self.__mascotas:
            if m.getId() == id_mascota:
                return m
        return None

    # ----- VETERINARIOS -----
    def agregar_veterinario(self, vet):
        self.__veterinarios.append(vet)

    def busca_veterinario(self, dni):
        for v in self.__veterinarios:
            if v.getDni() == dni:
                return v
        return None

    def listado_veterinarios(self):
        if not self.__veterinarios:
            print("No hay veterinarios registrados.")
            return
        for v in self.__veterinarios:
            print(v)

    def modificar_disponibilidad_veterinario(self, dni, disponibilidad):
        vet = self.busca_veterinario(dni)
        if vet:
            vet.setDisponibilidad(disponibilidad)
            print("Disponibilidad actualizada.")
        else:
            print("Veterinario no encontrado.")

    # ----- TURNOS -----
    def agendar_turno(self, turno):
        self.__turnos.append(turno)
        print("Turno agendado.")

    def listado_turnos_por_veterinario(self, dni):
        vet = self.busca_veterinario(dni)
        if vet:
            encontrados = False
            for t in self.__turnos:
                if t.getVeterinario() == vet:
                    print(t)
                    encontrados = True
            if not encontrados:
                print("No hay turnos para ese veterinario.")
        else:
            print("Veterinario no encontrado.")

    def listado_turnos_por_mascota(self, id_mascota):
        m = self.busca_mascota(id_mascota)
        if m:
            encontrados = False
            for t in self.__turnos:
                if t.getMascota() == m:
                    print(t)
                    encontrados = True
            if not encontrados:
                print("No hay turnos para esa mascota.")
        else:
            print("Mascota no encontrada.")

    # ----- PRODUCTOS -----
    def agregar_producto(self, producto):
        self.__productos.append(producto)
        print("Producto agregado.")

    def listado_productos(self):
        if not self.__productos:
            print("No hay productos.")
            return
        for p in self.__productos:
            print(p)

    def busca_producto(self, nombre):
        for p in self.__productos:
            if p.getNombre() == nombre:
                return p
        return None

    # ----- VENTAS -----
    def registrar_venta(self, cliente, producto, cantidad):
        if producto.vender(cantidad):
            venta = Venta(cliente, producto, cantidad)
            self.__ventas.append(venta)
            print("Venta registrada.")
        else:
            print("No hay stock suficiente.")

    def listado_ventas(self):
        if not self.__ventas:
            print("No hay ventas registradas.")
            return
        for v in self.__ventas:
            print(v)

# -------------------
# MENÚ INTERACTIVO

clinica = Clinica()

while True:
    print("\n--- Menú Veterinaria ---")
    print("1 - Registrar Cliente")
    print("2 - Modificar Cliente")
    print("3 - Eliminar Cliente")
    print("4 - Registrar Mascota")
    print("5 - Modificar Mascota")
    print("6 - Eliminar Mascota")
    print("7 - Registrar Veterinario")
    print("8 - Listado Veterinarios")
    print("9 - Modificar disponibilidad de Veterinario")
    print("10 - Agendar Turno")
    print("11 - Listado Turnos por Veterinario")
    print("12 - Listado Turnos por Mascota")
    print("13 - Registrar Producto")
    print("14 - Listado Productos")
    print("15 - Registrar Venta")
    print("16 - Listado Ventas")
    print("0 - Salir")

    opcion = input("Ingrese opción: ")

    if opcion == "1":
        dni = input("DNI: ")
        nombre = input("Nombre: ")
        direccion = input("Dirección: ")
        telefono = input("Teléfono: ")
        cliente = Cliente(dni, nombre, direccion, telefono)
        clinica.agregar_cliente(cliente)

    elif opcion == "2":
        dni = input("DNI: ")
        direccion = input("Nueva dirección: ")
        telefono = input("Nuevo teléfono: ")
        clinica.modificar_cliente(dni, direccion, telefono)

    elif opcion == "3":
        dni = input("DNI: ")
        clinica.baja_cliente(dni)

    elif opcion == "4":
        dni = input("DNI cliente: ")
        cliente = clinica.busca_cliente(dni)
        if cliente:
            nombre = input("Nombre mascota: ")
            especie = input("Especie: ")
            raza = input("Raza: ")
            try:
                edad = int(input("Edad: "))
                mascota = Mascota(nombre, especie, raza, edad)
                clinica.agregar_mascota(cliente, mascota)
            except ValueError as e:
                print(e)
        else:
            print("Cliente no encontrado.")

    elif opcion == "5":
        try:
            id_mascota = int(input("ID Mascota: "))
        except ValueError:
            print("ID inválido.")
            continue
        nombre = input("Nuevo nombre (opcional): ")
        especie = input("Nueva especie (opcional): ")
        raza = input("Nueva raza (opcional): ")
        edad_str = input("Nueva edad (opcional): ")
        edad = int(edad_str) if edad_str else None
        clinica.modificar_mascota(id_mascota, nombre or None, especie or None, raza or None, edad)

    elif opcion == "6":
        dni = input("DNI cliente: ")
        cliente = clinica.busca_cliente(dni)
        if cliente:
            try:
                id_mascota = int(input("ID Mascota: "))
            except ValueError:
                print("ID inválido.")
                continue
            clinica.eliminar_mascota(cliente, id_mascota)
        else:
            print("Cliente no encontrado.")

    elif opcion == "7":
        dni = input("DNI veterinario: ")
        nombre = input("Nombre: ")
        direccion = input("Dirección: ")
        telefono = input("Teléfono: ")
        matricula = input("Matrícula: ")
        especialidad = input("Especialidad: ")
        vet = Veterinario(dni, nombre, direccion, telefono, matricula, especialidad)
        clinica.agregar_veterinario(vet)

    elif opcion == "8":
        clinica.listado_veterinarios()

    elif opcion == "9":
        dni_vet = input("DNI Veterinario: ")
        disponibilidad_str = input("Disponible? (si/no): ").strip().lower()
        if disponibilidad_str in ("si", "s", "sí"):
            disponibilidad = True
        elif disponibilidad_str in ("no", "n"):
            disponibilidad = False
        else:
            print("Entrada inválida. Use 'si' o 'no'.")
            continue
        clinica.modificar_disponibilidad_veterinario(dni_vet, disponibilidad)

    elif opcion == "10":
        dni = input("DNI cliente: ")
        cliente = clinica.busca_cliente(dni)
        if not cliente:
            print("Cliente no encontrado.")
            continue

        try:
            id_mascota = int(input("ID Mascota: "))
        except ValueError:
            print("ID inválido.")
            continue
        mascota = clinica.busca_mascota(id_mascota)
        if not mascota:
            print("Mascota no encontrada.")
            continue

        dni_vet = input("DNI Veterinario: ")
        vet = clinica.busca_veterinario(dni_vet)
        if not vet:
            print("Veterinario no encontrado.")
            continue

        if not vet.getDisponibilidad():
            print("El veterinario NO está disponible, no se pueden asignar turnos.")
            continue

        fecha_str = input("Fecha y hora (YYYY-MM-DD HH:MM): ")
        try:
            fecha = datetime.strptime(fecha_str, "%Y-%m-%d %H:%M")
            turno = Turno(cliente, mascota, vet, fecha)
            clinica.agendar_turno(turno)
        except ValueError:
            print("Formato de fecha incorrecto. Use YYYY-MM-DD HH:MM.")

    elif opcion == "11":
        dni_vet = input("DNI Veterinario: ")
        clinica.listado_turnos_por_veterinario(dni_vet)

    elif opcion == "12":
        try:
            id_mascota = int(input("ID Mascota: "))
        except ValueError:
            print("ID inválido.")
            continue
        clinica.listado_turnos_por_mascota(id_mascota)

    elif opcion == "13":
        nombre = input("Nombre producto: ")
        try:
            precio = float(input("Precio: "))
            stock = int(input("Cantidad en stock: "))
        except ValueError:
            print("Precio o stock inválido.")
            continue
        producto = Producto(nombre, precio, stock)
        clinica.agregar_producto(producto)

    elif opcion == "14":
        clinica.listado_productos()

    elif opcion == "15":
        dni = input("DNI cliente: ")
        cliente = clinica.busca_cliente(dni)
        if cliente:
            nombre_prod = input("Nombre producto: ")
            producto = clinica.busca_producto(nombre_prod)
            if producto:
                try:
                    cantidad = int(input("Cantidad: "))
                except ValueError:
                    print("Cantidad inválida.")
                    continue
                clinica.registrar_venta(cliente, producto, cantidad)
            else:
                print("Producto no encontrado.")
        else:
            print("Cliente no encontrado.")

    elif opcion == "16":
        clinica.listado_ventas()

    elif opcion == "0":
        print("Saliendo...")
        break
    else:
        print("Opción inválida.")
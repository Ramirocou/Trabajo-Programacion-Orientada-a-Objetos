class Libro: 
    def __init__(self, titulo, autor, isbn):
        self.__titulo = titulo
        self.__autor = autor
        self.__isbn = isbn
        self.__estadoDisponible = True
        self.__prestado_a = None

    def prestar(self, id_miembro=None):
        if self.__estadoDisponible:
            self.__estadoDisponible = False
            self.__prestado_a = id_miembro
            return True
        return False
    
    def devolver(self):
        self.__estadoDisponible = True
        self.__prestado_a = None
        
    def get_isbn(self):
        return self.__isbn
    
    def get_estado(self):
        return self.__estadoDisponible
    
    def get_autor(self):
        return self.__autor    

    def get_titulo(self):
        return self.__titulo
    
    def get_prestado_a(self):
        return self.__prestado_a
    
    def __str__(self):
        if self.__estadoDisponible:
            return f"Titulo: {self.__titulo} - Autor: {self.__autor} - ISBN: {self.__isbn} Estado: Disponible"
        else:
            return f"Titulo: {self.__titulo} - Autor: {self.__autor} - ISBN: {self.__isbn} Estado: Prestado a {self.__prestado_a}"

class Miembro:
    def __init__(self, nombre, id_miembro):
        self.__nombre = nombre
        self.__id = id_miembro
        self.__libros_prestados = []
        
    def get_id(self):
        return self.__id
    
    def get_nombre(self):
        return self.__nombre
        
    def pedir_prestado(self, libro):
        if libro.prestar(self.__id):
            self.__libros_prestados.append(libro)
            print(f"{self.__nombre} ha tomado prestado '{libro.get_titulo()}'")
        else:
            print(f"El libro '{libro.get_titulo()}' no está disponible")
    
    def devolver_libro(self, libro):
        if libro in self.__libros_prestados:
            libro.devolver()
            self.__libros_prestados.remove(libro)
            print(f"{self.__nombre} ha devuelto '{libro.get_titulo()}'")
        else:
            print(f"{self.__nombre} no tiene prestado el libro '{libro.get_titulo()}'")
        
    def libros_prestados(self):
        return [libro.get_titulo() for libro in self.__libros_prestados]
        
    def __str__(self):
        libros = ", ".join(self.libros_prestados()) if self.__libros_prestados else "Ninguno"
        return f"Id: {self.__id} -- Nombre: {self.__nombre} -- Libros prestados: {libros}"

class Biblioteca: 
    def __init__(self):
        self.miembros = []
        self.libros = []
    
    def agregar_libro(self, libro):
        self.libros.append(libro)
        print(f"Libro '{libro.get_titulo()}' agregado a la biblioteca")
        
    def agregar_miembro(self, miembro):
        self.miembros.append(miembro)
        print(f"Miembro '{miembro.get_nombre()}' agregado a la biblioteca")
    
    def eliminar_libro(self, isbn):
        for libro in self.libros:
            if libro.get_isbn() == isbn:
                self.libros.remove(libro)
                print(f"Libro '{libro.get_titulo()}' eliminado de la biblioteca")
                return
        print("Libro no encontrado")
        
    def eliminar_miembro(self, id_miembro):
        for miembro in self.miembros:
            if miembro.get_id() == id_miembro:
                self.miembros.remove(miembro)
                print(f"Miembro '{miembro.get_nombre()}' eliminado de la biblioteca")
                return
        print("Miembro no encontrado")
    
    def consultar_libros_disponibles(self):
        return [libro for libro in self.libros if libro.get_estado()]
    
    def consultar_libros_prestados(self):
        return [libro for libro in self.libros if not libro.get_estado()]
    
    def consultar_libros_por_autor(self, autor):
        return [libro for libro in self.libros if libro.get_autor().lower() == autor.lower()]
    
    def buscar_libro_por_isbn(self, isbn):
        for libro in self.libros:
            if libro.get_isbn() == isbn:
                return libro
        return None
    
    def buscar_miembro_por_id(self, id_miembro):
        for miembro in self.miembros:
            if miembro.get_id() == id_miembro:
                return miembro
        return None

# ---------------------
# Menú interactivo
biblioteca = Biblioteca()

while True:
    print("\n---- Menú Biblioteca ----")
    print("1 - Agregar libro")
    print("2 - Agregar miembro")
    print("3 - Consultar libros prestados")
    print("4 - Consultar libros disponibles")
    print("5 - Consultar libros por autor")
    print("6 - Dar de baja miembro")
    print("7 - Dar de baja libro")
    print("8 - Prestar libro")
    print("9 - Devolver libro")
    print("0 - Salir")
    
    opcion = input("Seleccione una opción: ")
    
    if opcion == "1":
        titulo = input("Título: ")
        autor = input("Autor: ")
        isbn = input("ISBN: ")
        libro = Libro(titulo, autor, isbn)
        biblioteca.agregar_libro(libro)
    
    elif opcion == "2":
        nombre = input("Nombre: ")
        id_miembro = input("ID: ")
        miembro = Miembro(nombre, id_miembro)
        biblioteca.agregar_miembro(miembro)
    
    elif opcion == "3":
        prestados = biblioteca.consultar_libros_prestados()
        if prestados:
            for libro in prestados:
                print(libro)
        else:
            print("No hay libros prestados")
    
    elif opcion == "4":
        disponibles = biblioteca.consultar_libros_disponibles()
        if disponibles:
            for libro in disponibles:
                print(libro)
        else:
            print("No hay libros disponibles")
    
    elif opcion == "5":
        autor = input("Ingrese autor: ")
        libros_autor = biblioteca.consultar_libros_por_autor(autor)
        if libros_autor:
            for libro in libros_autor:
                print(libro)
        else:
            print("No se encontraron libros de ese autor")
    
    elif opcion == "6":
        id_miembro = input("Ingrese ID del miembro a eliminar: ")
        biblioteca.eliminar_miembro(id_miembro)
    
    elif opcion == "7":
        isbn = input("Ingrese ISBN del libro a eliminar: ")
        biblioteca.eliminar_libro(isbn)
    
    elif opcion == "8":
        id_miembro = input("ID del miembro: ")
        isbn = input("ISBN del libro: ")
        miembro = biblioteca.buscar_miembro_por_id(id_miembro)
        libro = biblioteca.buscar_libro_por_isbn(isbn)
        if miembro and libro:
            miembro.pedir_prestado(libro)
        else:
            print("Miembro o libro no encontrado")
    
    elif opcion == "9":
        id_miembro = input("ID del miembro: ")
        isbn = input("ISBN del libro: ")
        miembro = biblioteca.buscar_miembro_por_id(id_miembro)
        libro = biblioteca.buscar_libro_por_isbn(isbn)
        if miembro and libro:
            miembro.devolver_libro(libro)
        else:
            print("Miembro o libro no encontrado")
    
    elif opcion == "0":
        print("Saliendo del programa...")
        break
    else:
        print("Opción inválida, intente de nuevo")

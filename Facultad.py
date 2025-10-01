class Curso:
    def __init__(self, nombre, codigo, profesor, capacidad):
        self.__nombre = nombre
        self.__codigo = codigo
        self.__profesor = profesor
        self.__capacidad = int(capacidad)
        self.__estudiantesInscriptos = []

    def getCodigo(self):
        return self.__codigo

    def agregarEstudiante(self, estudiante):
        if self.cuposDisponibles() and estudiante not in self.__estudiantesInscriptos:
            self.__estudiantesInscriptos.append(estudiante)
            return True
        return False
    
    def cuposDisponibles(self):
        return len(self.__estudiantesInscriptos) < self.__capacidad

    def bajaEstudiante(self, estudiante):
        if estudiante in self.__estudiantesInscriptos:
            self.__estudiantesInscriptos.remove(estudiante)

    def listadoEstudiantes(self):
        if not self.__estudiantesInscriptos:
            print("No hay estudiantes inscriptos.")
        else:
            for est in self.__estudiantesInscriptos:
                print(est)

    def __str__(self):
        return f"Codigo: {self.__codigo} - Nombre: {self.__nombre} - Profesor: {self.__profesor} - Inscriptos: {len(self.__estudiantesInscriptos)} - Cupos disponibles: {self.__capacidad - len(self.__estudiantesInscriptos)}"

class Estudiante:
    def __init__(self, nombre, apellido, matricula, carrera):
        self.__nombre = nombre
        self.__apellido = apellido
        self.__matricula = matricula
        self.__carrera = carrera
        self.__cursos = []

    def getMatricula(self):
        return self.__matricula

    def inscribeCurso(self, curso):
        if curso not in self.__cursos:
            self.__cursos.append(curso)

    def bajaCurso(self, curso):
        if curso in self.__cursos:
            self.__cursos.remove(curso)

    def listadoCursos(self):
        if not self.__cursos:
            print("No está inscripto a ningún curso.")
        else:
            for curso in self.__cursos:
                print(curso)

    def __str__(self):
        return f"{self.__matricula} - {self.__apellido}, {self.__nombre} - Carrera: {self.__carrera}"

class Facultad:
    def __init__(self):
        self.__estudiantes = []
        self.__cursos = []

    def altaEstudiante(self, nombre, apellido, matricula, carrera):
        if self.getEstudiante(matricula) is None:
            estudiante = Estudiante(nombre, apellido, matricula, carrera)
            self.__estudiantes.append(estudiante)
            print("Estudiante agregado correctamente.")
        else:
            print("Ya existe un estudiante con esa matrícula.")

    def altaCurso(self, nombre, codigo, profesor, capacidad):
        if self.getCurso(codigo) is None:
            curso = Curso(nombre, codigo, profesor, capacidad)
            self.__cursos.append(curso)
            print("Curso agregado correctamente.")
        else:
            print("Ya existe un curso con ese código.")

    def bajaEstudiante(self, matricula):
        estudiante = self.getEstudiante(matricula)
        if estudiante:
            # Dar de baja en todos los cursos
            for curso in self.__cursos:
                curso.bajaEstudiante(estudiante)
            self.__estudiantes.remove(estudiante)
            print("Estudiante eliminado.")
        else:
            print("Estudiante no encontrado.")

    def bajaCurso(self, codigo):
        curso = self.getCurso(codigo)
        if curso:
            # Quitar curso de todos los estudiantes
            for est in self.__estudiantes:
                est.bajaCurso(curso)
            self.__cursos.remove(curso)
            print("Curso eliminado.")
        else:
            print("Curso no encontrado.")

    def getEstudiante(self, matricula):
        for estudiante in self.__estudiantes:
            if estudiante.getMatricula() == matricula:
                return estudiante
        return None

    def getCurso(self, codigo):
        for curso in self.__cursos:
            if curso.getCodigo() == codigo:
                return curso
        return None

    def inscribeEstudianteCurso(self, matricula, codigo):
        estudiante = self.getEstudiante(matricula)
        curso = self.getCurso(codigo)
        if estudiante and curso:
            if curso.agregarEstudiante(estudiante):
                estudiante.inscribeCurso(curso)
                print("Inscripción realizada.")
            else:
                print("No se puede inscribir: curso lleno o estudiante ya inscripto.")
        else:
            print("Estudiante o curso no encontrado.")

    def bajaEstudianteCurso(self, matricula, codigo):
        estudiante = self.getEstudiante(matricula)
        curso = self.getCurso(codigo)
        if estudiante and curso:
            curso.bajaEstudiante(estudiante)
            estudiante.bajaCurso(curso)
            print("Baja realizada.")
        else:
            print("Estudiante o curso no encontrado.")

    def listadoEstudiantes(self):
        if not self.__estudiantes:
            print("No hay estudiantes.")
        else:
            for est in self.__estudiantes:
                print(est)
                est.listadoCursos()

    def listadoCursos(self):
        if not self.__cursos:
            print("No hay cursos.")
        else:
            for curso in self.__cursos:
                print(curso)

# ---------------------
# Menú interactivo
facultad = Facultad()

while True:
    print("\n---- Menú Facultad ----")
    print("1 - Crear un estudiante")
    print("2 - Dar de baja estudiante")
    print("3 - Inscribir estudiante a curso")
    print("4 - Dar de baja estudiante de curso")
    print("5 - Consultar estudiantes y cursos")
    print("6 - Consultar estudiantes de un curso")
    print("7 - Agregar un curso")
    print("8 - Eliminar un curso")
    print("9 - Consultar cursos")
    print("0 - Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        nombre = input("Nombre: ")
        apellido = input("Apellido: ")
        matricula = input("Matrícula: ")
        carrera = input("Carrera: ")
        facultad.altaEstudiante(nombre, apellido, matricula, carrera)

    elif opcion == "2":
        matricula = input("Matrícula: ")
        facultad.bajaEstudiante(matricula)

    elif opcion == "3":
        matricula = input("Matrícula: ")
        codigo = input("Código curso: ")
        facultad.inscribeEstudianteCurso(matricula, codigo)

    elif opcion == "4":
        matricula = input("Matrícula: ")
        codigo = input("Código curso: ")
        facultad.bajaEstudianteCurso(matricula, codigo)

    elif opcion == "5":
        facultad.listadoEstudiantes()

    elif opcion == "6":
        codigo = input("Código curso: ")
        curso = facultad.getCurso(codigo)
        if curso:
            curso.listadoEstudiantes()
        else:
            print("Curso no encontrado.")

    elif opcion == "7":
        nombre = input("Nombre curso: ")
        codigo = input("Código: ")
        profesor = input("Profesor: ")
        capacidad = input("Capacidad: ")
        facultad.altaCurso(nombre, codigo, profesor, capacidad)

    elif opcion == "8":
        codigo = input("Código: ")
        facultad.bajaCurso(codigo)

    elif opcion == "9":
        facultad.listadoCursos()

    elif opcion == "0":
        print("Saliendo del sistema...")
        break
    else:
        print("Opción inválida, intente de nuevo.")

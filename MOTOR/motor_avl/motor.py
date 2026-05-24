from avl import ArbolAVL
from database import DatabaseManager, ValidationError


class MotorDatos:
    def __init__(self, db_path='motor_academico.db'):
        self.db = DatabaseManager(db_path)
        self.avl_estudiantes = ArbolAVL()
        self.avl_cursos = ArbolAVL()
        self._cargar_datos_iniciales()

    def _cargar_datos_iniciales(self):
        estudiantes = self.db.obtener_todos_estudiantes()
        for e in estudiantes:
            self.avl_estudiantes.insertar(e['id_estudiante'])
        cursos = self.db.obtener_todos_cursos()
        for c in cursos:
            self.avl_cursos.insertar(c['id_curso'])

    # --- Estudiantes ---

    def insertar_estudiante(self, nombre, edad, carrera):
        if not isinstance(edad, int) or edad <= 0:
            raise ValidationError("La edad debe ser un entero positivo")
        if edad > 150:
            raise ValidationError("La edad debe estar entre 1 y 150")
        id_ = self.db.insertar_estudiante(nombre, edad, carrera)
        self.avl_estudiantes.insertar(id_)
        return id_

    def eliminar_estudiante(self, id_estudiante):
        if not isinstance(id_estudiante, int) or id_estudiante <= 0:
            return False
        ok = self.db.eliminar_estudiante(id_estudiante)
        if ok:
            self.avl_estudiantes.eliminar(id_estudiante)
        return ok

    def actualizar_estudiante(self, id_estudiante, nombre=None, edad=None, carrera=None):
        if edad is not None:
            if not isinstance(edad, int) or edad <= 0:
                raise ValidationError("La edad debe ser un entero positivo")
            if edad > 150:
                raise ValidationError("La edad debe estar entre 1 y 150")
        return self.db.actualizar_estudiante(id_estudiante, nombre, edad, carrera)

    def obtener_estudiante(self, id_estudiante):
        return self.db.obtener_estudiante(id_estudiante)

    def buscar_estudiante_avl(self, id_estudiante):
        encontrado = self.avl_estudiantes.buscar(id_estudiante)
        if encontrado is not None:
            return self.db.obtener_estudiante(encontrado)
        return None

    def listar_estudiantes(self):
        return self.db.obtener_todos_estudiantes()

    # --- Cursos ---

    def insertar_curso(self, nombre_curso, creditos, profesor):
        if not isinstance(creditos, int) or creditos <= 0:
            raise ValidationError("Los creditos deben ser un entero positivo")
        if creditos > 30:
            raise ValidationError("Los creditos deben estar entre 1 y 30")
        id_ = self.db.insertar_curso(nombre_curso, creditos, profesor)
        self.avl_cursos.insertar(id_)
        return id_

    def eliminar_curso(self, id_curso):
        if not isinstance(id_curso, int) or id_curso <= 0:
            return False
        ok = self.db.eliminar_curso(id_curso)
        if ok:
            self.avl_cursos.eliminar(id_curso)
        return ok

    def actualizar_curso(self, id_curso, nombre_curso=None, creditos=None, profesor=None):
        if creditos is not None:
            if not isinstance(creditos, int) or creditos <= 0:
                raise ValidationError("Los creditos deben ser un entero positivo")
            if creditos > 30:
                raise ValidationError("Los creditos deben estar entre 1 y 30")
        return self.db.actualizar_curso(id_curso, nombre_curso, creditos, profesor)

    def obtener_curso(self, id_curso):
        return self.db.obtener_curso(id_curso)

    def buscar_curso_avl(self, id_curso):
        encontrado = self.avl_cursos.buscar(id_curso)
        if encontrado is not None:
            return self.db.obtener_curso(encontrado)
        return None

    def listar_cursos(self):
        return self.db.obtener_todos_cursos()

    # --- Relaciones ---

    def matricular(self, id_estudiante, id_curso):
        if not isinstance(id_estudiante, int) or id_estudiante <= 0:
            return False
        if not isinstance(id_curso, int) or id_curso <= 0:
            return False
        return self.db.matricular(id_estudiante, id_curso)

    def retirar(self, id_estudiante, id_curso):
        if not isinstance(id_estudiante, int) or id_estudiante <= 0:
            return False
        if not isinstance(id_curso, int) or id_curso <= 0:
            return False
        return self.db.retirar(id_estudiante, id_curso)

    def cursos_de_estudiante(self, id_estudiante):
        return self.db.cursos_de_estudiante(id_estudiante)

    def estudiantes_de_curso(self, id_curso):
        return self.db.estudiantes_de_curso(id_curso)

    # --- Estadisticas ---

    def estadisticas(self):
        return {
            'altura_estudiantes': self.avl_estudiantes.obtener_altura(),
            'altura_cursos': self.avl_cursos.obtener_altura(),
            'balance_estudiantes': self.avl_estudiantes.obtener_factor_balance(),
            'balance_cursos': self.avl_cursos.obtener_factor_balance(),
            'total_estudiantes': self.avl_estudiantes.total_nodos(),
            'total_cursos': self.avl_cursos.total_nodos(),
            'total_matriculas': self.db.total_matriculas(),
            'profundidad_max_estudiantes': self.avl_estudiantes.obtener_profundidad_maxima(),
            'profundidad_max_cursos': self.avl_cursos.obtener_profundidad_maxima(),
        }

    def get_avl_info(self, tipo):
        avl = self.avl_estudiantes if tipo == 'estudiantes' else self.avl_cursos
        return {
            'recorrido': avl.get_ultima_busqueda_recorrido(),
            'comparaciones': avl.get_ultima_busqueda_comparaciones(),
            'nodos_visitados': avl.get_ultima_busqueda_nodos()
        }

    def get_avl_arbol(self, tipo):
        return self.avl_estudiantes if tipo == 'estudiantes' else self.avl_cursos

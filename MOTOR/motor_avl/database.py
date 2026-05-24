import json
import os


class ValidationError(Exception):
    pass


def _validar_string_no_vacio(valor, nombre_campo):
    if not isinstance(valor, str) or not valor.strip():
        raise ValidationError(f"{nombre_campo} no puede estar vacio")


def _validar_entero_positivo(valor, nombre_campo):
    if not isinstance(valor, int) or valor <= 0:
        raise ValidationError(f"{nombre_campo} debe ser un entero positivo")


def _leer_json(filepath):
    with open(filepath, 'r', encoding='utf-8') as f:
        return json.load(f)


def _escribir_json(filepath, data):
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


def _init_file(filepath):
    if not os.path.exists(filepath):
        _escribir_json(filepath, [])


class DatabaseManager:
    def __init__(self, db_path='motor_academico.db'):
        base = db_path.replace('.db', '')
        self.estudiantes_file = f'{base}_estudiantes.json'
        self.cursos_file = f'{base}_cursos.json'
        self.matriculas_file = f'{base}_matriculas.json'
        _init_file(self.estudiantes_file)
        _init_file(self.cursos_file)
        _init_file(self.matriculas_file)

    # --- Estudiante CRUD ---

    def insertar_estudiante(self, nombre, edad, carrera):
        _validar_string_no_vacio(nombre, "El nombre")
        _validar_entero_positivo(edad, "La edad")
        _validar_string_no_vacio(carrera, "La carrera")
        estudiantes = _leer_json(self.estudiantes_file)
        nuevo_id = max((e['id_estudiante'] for e in estudiantes), default=0) + 1
        estudiante = {
            'id_estudiante': nuevo_id,
            'nombre': nombre,
            'edad': edad,
            'carrera': carrera
        }
        estudiantes.append(estudiante)
        _escribir_json(self.estudiantes_file, estudiantes)
        return nuevo_id

    def eliminar_estudiante(self, id_estudiante):
        estudiantes = _leer_json(self.estudiantes_file)
        for i, e in enumerate(estudiantes):
            if e['id_estudiante'] == id_estudiante:
                estudiantes.pop(i)
                _escribir_json(self.estudiantes_file, estudiantes)
                self._retirar_de_todos_cursos(id_estudiante)
                return True
        return False

    def actualizar_estudiante(self, id_estudiante, nombre=None, edad=None, carrera=None):
        if nombre is not None:
            _validar_string_no_vacio(nombre, "El nombre")
        if edad is not None:
            _validar_entero_positivo(edad, "La edad")
        if carrera is not None:
            _validar_string_no_vacio(carrera, "La carrera")
        estudiantes = _leer_json(self.estudiantes_file)
        for e in estudiantes:
            if e['id_estudiante'] == id_estudiante:
                if nombre is not None:
                    e['nombre'] = nombre
                if edad is not None:
                    e['edad'] = edad
                if carrera is not None:
                    e['carrera'] = carrera
                _escribir_json(self.estudiantes_file, estudiantes)
                return True
        return False

    def obtener_estudiante(self, id_estudiante):
        estudiantes = _leer_json(self.estudiantes_file)
        for e in estudiantes:
            if e['id_estudiante'] == id_estudiante:
                return dict(e)
        return None

    def obtener_todos_estudiantes(self):
        return _leer_json(self.estudiantes_file)

    # --- Curso CRUD ---

    def insertar_curso(self, nombre_curso, creditos, profesor):
        _validar_string_no_vacio(nombre_curso, "El nombre del curso")
        _validar_entero_positivo(creditos, "Los creditos")
        _validar_string_no_vacio(profesor, "El profesor")
        cursos = _leer_json(self.cursos_file)
        nuevo_id = max((c['id_curso'] for c in cursos), default=0) + 1
        curso = {
            'id_curso': nuevo_id,
            'nombre_curso': nombre_curso,
            'creditos': creditos,
            'profesor': profesor
        }
        cursos.append(curso)
        _escribir_json(self.cursos_file, cursos)
        return nuevo_id

    def eliminar_curso(self, id_curso):
        cursos = _leer_json(self.cursos_file)
        for i, c in enumerate(cursos):
            if c['id_curso'] == id_curso:
                cursos.pop(i)
                _escribir_json(self.cursos_file, cursos)
                self._retirar_todos_estudiantes(id_curso)
                return True
        return False

    def actualizar_curso(self, id_curso, nombre_curso=None, creditos=None, profesor=None):
        if nombre_curso is not None:
            _validar_string_no_vacio(nombre_curso, "El nombre del curso")
        if creditos is not None:
            _validar_entero_positivo(creditos, "Los creditos")
        if profesor is not None:
            _validar_string_no_vacio(profesor, "El profesor")
        cursos = _leer_json(self.cursos_file)
        for c in cursos:
            if c['id_curso'] == id_curso:
                if nombre_curso is not None:
                    c['nombre_curso'] = nombre_curso
                if creditos is not None:
                    c['creditos'] = creditos
                if profesor is not None:
                    c['profesor'] = profesor
                _escribir_json(self.cursos_file, cursos)
                return True
        return False

    def obtener_curso(self, id_curso):
        cursos = _leer_json(self.cursos_file)
        for c in cursos:
            if c['id_curso'] == id_curso:
                return dict(c)
        return None

    def obtener_todos_cursos(self):
        return _leer_json(self.cursos_file)

    # --- Relaciones ---

    def _retirar_de_todos_cursos(self, id_estudiante):
        matriculas = _leer_json(self.matriculas_file)
        matriculas = [m for m in matriculas if m['estudiante_id'] != id_estudiante]
        _escribir_json(self.matriculas_file, matriculas)

    def _retirar_todos_estudiantes(self, id_curso):
        matriculas = _leer_json(self.matriculas_file)
        matriculas = [m for m in matriculas if m['curso_id'] != id_curso]
        _escribir_json(self.matriculas_file, matriculas)

    def matricular(self, id_estudiante, id_curso):
        estudiantes = _leer_json(self.estudiantes_file)
        cursos = _leer_json(self.cursos_file)
        est_exists = any(e['id_estudiante'] == id_estudiante for e in estudiantes)
        cur_exists = any(c['id_curso'] == id_curso for c in cursos)
        if not (est_exists and cur_exists):
            return False
        matriculas = _leer_json(self.matriculas_file)
        for m in matriculas:
            if m['estudiante_id'] == id_estudiante and m['curso_id'] == id_curso:
                return False
        matriculas.append({'estudiante_id': id_estudiante, 'curso_id': id_curso})
        _escribir_json(self.matriculas_file, matriculas)
        return True

    def retirar(self, id_estudiante, id_curso):
        matriculas = _leer_json(self.matriculas_file)
        for i, m in enumerate(matriculas):
            if m['estudiante_id'] == id_estudiante and m['curso_id'] == id_curso:
                matriculas.pop(i)
                _escribir_json(self.matriculas_file, matriculas)
                return True
        return False

    def cursos_de_estudiante(self, id_estudiante):
        cursos = _leer_json(self.cursos_file)
        matriculas = _leer_json(self.matriculas_file)
        ids_cursos = [m['curso_id'] for m in matriculas if m['estudiante_id'] == id_estudiante]
        return [dict(c) for c in cursos if c['id_curso'] in ids_cursos]

    def estudiantes_de_curso(self, id_curso):
        estudiantes = _leer_json(self.estudiantes_file)
        matriculas = _leer_json(self.matriculas_file)
        ids_estudiantes = [m['estudiante_id'] for m in matriculas if m['curso_id'] == id_curso]
        return [dict(e) for e in estudiantes if e['id_estudiante'] in ids_estudiantes]

    def total_matriculas(self):
        matriculas = _leer_json(self.matriculas_file)
        return len(matriculas)

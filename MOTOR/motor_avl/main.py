import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from motor import MotorDatos, ValidationError
from visualizacion import (
    mostrar_arbol,
    mostrar_recorridos,
    mostrar_busqueda,
    mostrar_estadisticas
)


def limpiar_pantalla():
    os.system('cls' if os.name == 'nt' else 'clear')


def pausa():
    input("\nPresione Enter para continuar...")


def menu_principal():
    motor = MotorDatos()
    while True:
        limpiar_pantalla()
        print("=" * 60)
        print("   MOTOR DE DATOS ACADEMICO RELACIONAL")
        print("   Arboles AVL + SQLAlchemy")
        print("=" * 60)
        print("  1. Gestion de Estudiantes")
        print("  2. Gestion de Cursos")
        print("  3. Matriculas (Relaciones)")
        print("  4. Busquedas AVL")
        print("  5. Mostrar Arboles AVL")
        print("  6. Recorridos AVL")
        print("  7. Estadisticas del Sistema")
        print("  8. Salir")
        print("=" * 60)
        opcion = input("  Seleccione una opcion: ").strip()
        if opcion == '1':
            menu_estudiantes(motor)
        elif opcion == '2':
            menu_cursos(motor)
        elif opcion == '3':
            menu_matriculas(motor)
        elif opcion == '4':
            menu_busquedas(motor)
        elif opcion == '5':
            menu_mostrar_arboles(motor)
        elif opcion == '6':
            menu_recorridos(motor)
        elif opcion == '7':
            mostrar_estadisticas(motor.estadisticas())
            pausa()
        elif opcion == '8':
            print("\n  Hasta luego!")
            break
        else:
            print("\n  Opcion invalida. Intente de nuevo.")
            pausa()


def menu_estudiantes(motor):
    while True:
        limpiar_pantalla()
        print("=" * 60)
        print("              GESTION DE ESTUDIANTES")
        print("=" * 60)
        print("  1. Insertar estudiante")
        print("  2. Eliminar estudiante")
        print("  3. Actualizar estudiante")
        print("  4. Buscar estudiante (por ID)")
        print("  5. Listar todos los estudiantes")
        print("  6. Volver al menu principal")
        print("=" * 60)
        opcion = input("  Seleccione: ").strip()
        if opcion == '1':
            nombre = input("  Nombre: ").strip()
            if not nombre:
                print("  Error: El nombre no puede estar vacio.")
                pausa()
                continue
            try:
                edad = int(input("  Edad: ").strip())
            except ValueError:
                print("  Error: La edad debe ser un numero entero.")
                pausa()
                continue
            if edad <= 0 or edad > 150:
                print("  Error: La edad debe estar entre 1 y 150.")
                pausa()
                continue
            carrera = input("  Carrera: ").strip()
            if not carrera:
                print("  Error: La carrera no puede estar vacia.")
                pausa()
                continue
            try:
                id_ = motor.insertar_estudiante(nombre, edad, carrera)
                print(f"\n  Estudiante insertado con ID: {id_}")
            except ValidationError as e:
                print(f"  Error: {e}")
            pausa()
        elif opcion == '2':
            try:
                id_ = int(input("  ID del estudiante a eliminar: ").strip())
            except ValueError:
                print("  ID invalido.")
                pausa()
                continue
            ok = motor.eliminar_estudiante(id_)
            if ok:
                print(f"  Estudiante {id_} eliminado correctamente.")
            else:
                print(f"  Estudiante {id_} no encontrado.")
            pausa()
        elif opcion == '3':
            try:
                id_ = int(input("  ID del estudiante a actualizar: ").strip())
            except ValueError:
                print("  ID invalido.")
                pausa()
                continue
            est = motor.obtener_estudiante(id_)
            if not est:
                print(f"  Estudiante {id_} no encontrado.")
                pausa()
                continue
            print(f"  Datos actuales: {est['nombre']}, {est['edad']} anios, {est['carrera']}")
            nombre = input("  Nuevo nombre (ENTER para mantener): ").strip()
            if nombre == "":
                nombre = None
            edad_str = input("  Nueva edad (ENTER para mantener): ").strip()
            edad = None
            if edad_str:
                try:
                    edad = int(edad_str)
                except ValueError:
                    print("  Error: La edad debe ser un numero entero.")
                    pausa()
                    continue
                if edad <= 0 or edad > 150:
                    print("  Error: La edad debe estar entre 1 y 150.")
                    pausa()
                    continue
            carrera = input("  Nueva carrera (ENTER para mantener): ").strip()
            if carrera == "":
                carrera = None
            try:
                motor.actualizar_estudiante(id_, nombre, edad, carrera)
                print("  Estudiante actualizado.")
            except ValidationError as e:
                print(f"  Error: {e}")
            pausa()
        elif opcion == '4':
            try:
                id_ = int(input("  ID del estudiante: ").strip())
            except ValueError:
                print("  ID invalido.")
                pausa()
                continue
            est = motor.obtener_estudiante(id_)
            if est:
                print(f"  ID: {est['id_estudiante']} | {est['nombre']} | {est['edad']} anios | {est['carrera']}")
            else:
                print(f"  Estudiante {id_} no encontrado.")
            pausa()
        elif opcion == '5':
            estudiantes = motor.listar_estudiantes()
            if not estudiantes:
                print("\n  No hay estudiantes registrados.")
            else:
                print(f"\n  {'ID':<5} {'NOMBRE':<25} {'EDAD':<8} {'CARRERA':<25}")
                print("  " + "-" * 63)
                for e in estudiantes:
                    print(f"  {e['id_estudiante']:<5} {e['nombre']:<25} {e['edad']:<8} {e['carrera']:<25}")
            pausa()
        elif opcion == '6':
            break
        else:
            print("  Opcion invalida.")
            pausa()


def menu_cursos(motor):
    while True:
        limpiar_pantalla()
        print("=" * 60)
        print("                GESTION DE CURSOS")
        print("=" * 60)
        print("  1. Insertar curso")
        print("  2. Eliminar curso")
        print("  3. Actualizar curso")
        print("  4. Buscar curso (por ID)")
        print("  5. Listar todos los cursos")
        print("  6. Volver al menu principal")
        print("=" * 60)
        opcion = input("  Seleccione: ").strip()
        if opcion == '1':
            nombre = input("  Nombre del curso: ").strip()
            if not nombre:
                print("  Error: El nombre del curso no puede estar vacio.")
                pausa()
                continue
            try:
                creditos = int(input("  Creditos: ").strip())
            except ValueError:
                print("  Error: Los creditos deben ser un numero entero.")
                pausa()
                continue
            if creditos <= 0 or creditos > 30:
                print("  Error: Los creditos deben estar entre 1 y 30.")
                pausa()
                continue
            profesor = input("  Profesor: ").strip()
            if not profesor:
                print("  Error: El profesor no puede estar vacio.")
                pausa()
                continue
            try:
                id_ = motor.insertar_curso(nombre, creditos, profesor)
                print(f"\n  Curso insertado con ID: {id_}")
            except ValidationError as e:
                print(f"  Error: {e}")
            pausa()
        elif opcion == '2':
            try:
                id_ = int(input("  ID del curso a eliminar: ").strip())
            except ValueError:
                print("  ID invalido.")
                pausa()
                continue
            ok = motor.eliminar_curso(id_)
            if ok:
                print(f"  Curso {id_} eliminado correctamente.")
            else:
                print(f"  Curso {id_} no encontrado.")
            pausa()
        elif opcion == '3':
            try:
                id_ = int(input("  ID del curso a actualizar: ").strip())
            except ValueError:
                print("  ID invalido.")
                pausa()
                continue
            cur = motor.obtener_curso(id_)
            if not cur:
                print(f"  Curso {id_} no encontrado.")
                pausa()
                continue
            print(f"  Datos actuales: {cur['nombre_curso']}, {cur['creditos']} creditos, {cur['profesor']}")
            nombre = input("  Nuevo nombre (ENTER para mantener): ").strip()
            if nombre == "":
                nombre = None
            cred_str = input("  Nuevos creditos (ENTER para mantener): ").strip()
            creditos = None
            if cred_str:
                try:
                    creditos = int(cred_str)
                except ValueError:
                    print("  Error: Los creditos deben ser un numero entero.")
                    pausa()
                    continue
                if creditos <= 0 or creditos > 30:
                    print("  Error: Los creditos deben estar entre 1 y 30.")
                    pausa()
                    continue
            profesor = input("  Nuevo profesor (ENTER para mantener): ").strip()
            if profesor == "":
                profesor = None
            try:
                motor.actualizar_curso(id_, nombre, creditos, profesor)
                print("  Curso actualizado.")
            except ValidationError as e:
                print(f"  Error: {e}")
            pausa()
        elif opcion == '4':
            try:
                id_ = int(input("  ID del curso: ").strip())
            except ValueError:
                print("  ID invalido.")
                pausa()
                continue
            cur = motor.obtener_curso(id_)
            if cur:
                print(f"  ID: {cur['id_curso']} | {cur['nombre_curso']} | {cur['creditos']} creditos | {cur['profesor']}")
            else:
                print(f"  Curso {id_} no encontrado.")
            pausa()
        elif opcion == '5':
            cursos = motor.listar_cursos()
            if not cursos:
                print("\n  No hay cursos registrados.")
            else:
                print(f"\n  {'ID':<5} {'NOMBRE':<30} {'CREDITOS':<10} {'PROFESOR':<25}")
                print("  " + "-" * 70)
                for c in cursos:
                    print(f"  {c['id_curso']:<5} {c['nombre_curso']:<30} {c['creditos']:<10} {c['profesor']:<25}")
            pausa()
        elif opcion == '6':
            break
        else:
            print("  Opcion invalida.")
            pausa()


def menu_matriculas(motor):
    while True:
        limpiar_pantalla()
        print("=" * 60)
        print("              SISTEMA DE MATRICULAS")
        print("=" * 60)
        print("  1. Matricular estudiante en curso")
        print("  2. Retirar estudiante de curso")
        print("  3. Mostrar cursos de un estudiante")
        print("  4. Mostrar estudiantes de un curso")
        print("  5. Volver al menu principal")
        print("=" * 60)
        opcion = input("  Seleccione: ").strip()
        if opcion == '1':
            try:
                id_est = int(input("  ID del estudiante: ").strip())
                id_cur = int(input("  ID del curso: ").strip())
            except ValueError:
                print("  ID invalido.")
                pausa()
                continue
            ok = motor.matricular(id_est, id_cur)
            if ok:
                print("  Matricula exitosa.")
            else:
                print("  No se pudo matricular. Verifique IDs.")
            pausa()
        elif opcion == '2':
            try:
                id_est = int(input("  ID del estudiante: ").strip())
                id_cur = int(input("  ID del curso: ").strip())
            except ValueError:
                print("  ID invalido.")
                pausa()
                continue
            ok = motor.retirar(id_est, id_cur)
            if ok:
                print("  Retiro exitoso.")
            else:
                print("  No se pudo retirar. Verifique IDs.")
            pausa()
        elif opcion == '3':
            try:
                id_est = int(input("  ID del estudiante: ").strip())
            except ValueError:
                print("  ID invalido.")
                pausa()
                continue
            cursos = motor.cursos_de_estudiante(id_est)
            est = motor.obtener_estudiante(id_est)
            if est:
                print(f"\n  Cursos de {est['nombre']} (ID: {id_est}):")
                if cursos:
                    for c in cursos:
                        print(f"    - {c['nombre_curso']} ({c['creditos']} creditos, {c['profesor']})")
                else:
                    print("    No esta matriculado en ningun curso.")
            else:
                print("  Estudiante no encontrado.")
            pausa()
        elif opcion == '4':
            try:
                id_cur = int(input("  ID del curso: ").strip())
            except ValueError:
                print("  ID invalido.")
                pausa()
                continue
            estudiantes = motor.estudiantes_de_curso(id_cur)
            cur = motor.obtener_curso(id_cur)
            if cur:
                print(f"\n  Estudiantes de {cur['nombre_curso']} (ID: {id_cur}):")
                if estudiantes:
                    for e in estudiantes:
                        print(f"    - {e['nombre']} ({e['carrera']})")
                else:
                    print("    No hay estudiantes matriculados.")
            else:
                print("  Curso no encontrado.")
            pausa()
        elif opcion == '5':
            break
        else:
            print("  Opcion invalida.")
            pausa()


def menu_busquedas(motor):
    while True:
        limpiar_pantalla()
        print("=" * 60)
        print("              BUSQUEDAS AVL")
        print("=" * 60)
        print("  1. Buscar estudiante por ID (AVL)")
        print("  2. Buscar curso por ID (AVL)")
        print("  3. Volver al menu principal")
        print("=" * 60)
        opcion = input("  Seleccione: ").strip()
        if opcion == '1':
            try:
                id_ = int(input("  ID del estudiante a buscar: ").strip())
            except ValueError:
                print("  ID invalido.")
                pausa()
                continue
            est = motor.buscar_estudiante_avl(id_)
            if est:
                print(f"\n  DATOS DEL ESTUDIANTE:")
                print(f"  ID: {est['id_estudiante']} | {est['nombre']} | {est['edad']} anios | {est['carrera']}")
            mostrar_busqueda(motor.get_avl_info('estudiantes'), id_ if est else None)
            pausa()
        elif opcion == '2':
            try:
                id_ = int(input("  ID del curso a buscar: ").strip())
            except ValueError:
                print("  ID invalido.")
                pausa()
                continue
            cur = motor.buscar_curso_avl(id_)
            if cur:
                print(f"\n  DATOS DEL CURSO:")
                print(f"  ID: {cur['id_curso']} | {cur['nombre_curso']} | {cur['creditos']} creditos | {cur['profesor']}")
            mostrar_busqueda(motor.get_avl_info('cursos'), id_ if cur else None)
            pausa()
        elif opcion == '3':
            break
        else:
            print("  Opcion invalida.")
            pausa()


def menu_mostrar_arboles(motor):
    limpiar_pantalla()
    print("=" * 60)
    print("              VISUALIZACION DE ARBOLES AVL")
    print("=" * 60)
    mostrar_arbol(motor.get_avl_arbol('estudiantes'), "Arbol AVL de Estudiantes (ordenado por ID)")
    print()
    mostrar_arbol(motor.get_avl_arbol('cursos'), "Arbol AVL de Cursos (ordenado por ID)")
    pausa()


def menu_recorridos(motor):
    limpiar_pantalla()
    print("=" * 60)
    print("              RECORRIDOS AVL")
    print("=" * 60)
    mostrar_recorridos(motor.get_avl_arbol('estudiantes'), "Estudiantes")
    mostrar_recorridos(motor.get_avl_arbol('cursos'), "Cursos")
    pausa()


if __name__ == '__main__':
    menu_principal()

# Motor Académico con Árbol AVL

**Realizado por:**

Juan Esteban Quintero - 20251020137 
Johan Sebastían Cándia - 20251020139
Ronaldo Andrés Alvarado - 20251020122

------------------------------------------------------------------------------------------------
Sistema de gestión académica con persistencia en archivos JSON e indexación mediante árboles AVL.

## Requisitos

- Python 3.8 o superior
- No requiere dependencias externas (usa solo la biblioteca estándar: `json`, `os`)

## Estructura del proyecto

```
motor_avl/
├── __init__.py
├── avl.py              # Árbol AVL (índice en memoria)
├── database.py         # Persistencia en archivos JSON
├── motor.py            # Orquestador (valida, indexa, persiste)
├── main.py             # Interfaz de menú interactivo
└── visualizacion.py    # Visualización del árbol y estadísticas
```

## Cómo ejecutar

```bash
cd MOTOR/motor_avl
python main.py
```

## Datos persistentes

Los datos se guardan automáticamente en tres archivos JSON al lado del programa:

| Archivo | Contenido |
|---|---|
| `motor_academico_estudiantes.json` | Estudiantes registrados |
| `motor_academico_cursos.json` | Cursos registrados |
| `motor_academico_matriculas.json` | Relaciones estudiante ↔ curso |

Al reiniciar el programa, los árboles AVL se reconstruyen desde estos archivos.

## Funcionalidades

### Gestión de Estudiantes
- Insertar, eliminar, actualizar y listar estudiantes
- Validación: nombre obligatorio, edad entre 1 y 150, carrera obligatoria

### Gestión de Cursos
- Insertar, eliminar, actualizar y listar cursos
- Validación: nombre obligatorio, créditos entre 1 y 30, profesor obligatorio

### Matrículas (Relaciones)
- Matricular estudiante en curso
- Retirar estudiante de curso
- Consultar cursos de un estudiante
- Consultar estudiantes de un curso

### Búsquedas AVL
- Búsqueda de estudiante por ID usando el árbol AVL
- Búsqueda de curso por ID usando el árbol AVL
- Muestra recorrido, comparaciones y nodos visitados

### Visualización
- Árbol AVL de estudiantes y cursos
- Recorridos inorden, preorden y postorden
- Estadísticas del sistema (altura, balance, total de nodos)

## Ejemplos de uso

### Insertar estudiante
```
Gestión de Estudiantes > Insertar estudiante
  Nombre: Ana López
  Edad: 21
  Carrera: Medicina
  → Estudiante insertado con ID: 1
```

### Insertar curso
```
Gestión de Cursos > Insertar curso
  Nombre del curso: Cálculo Diferencial
  Créditos: 4
  Profesor: Dr. Pérez
  → Curso insertado con ID: 1
```

### Matricular
```
Sistema de Matrículas > Matricular estudiante en curso
  ID del estudiante: 1
  ID del curso: 1
  → Matrícula exitosa
```

### Buscar en AVL
```
Búsquedas AVL > Buscar estudiante por ID
  ID del estudiante: 1
  → DATOS DEL ESTUDIANTE
  → Recorrido: 1 <-- ENCONTRADO
  → Comparaciones: 1 | Nodos visitados: 1
```

## Validaciones

El sistema valida en tres capas:

| Capa | Qué valida |
|---|---|
| `main.py` (input) | Strings vacíos, formato de números, rangos |
| `motor.py` (negocio) | Tipos de datos, rangos, IDs positivos |
| `database.py` (datos) | Strings no vacíos, enteros positivos |

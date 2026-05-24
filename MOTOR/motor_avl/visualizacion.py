def _visualizar_arbol(nodo, nivel=0, prefijo=""):
    if nodo is None:
        return ""
    resultado = ""
    if nodo.derecha:
        resultado += _visualizar_arbol(nodo.derecha, nivel + 1, "/-- ")
    resultado += " " * (nivel * 4) + prefijo + str(nodo.dato) + "\n"
    if nodo.izquierda:
        resultado += _visualizar_arbol(nodo.izquierda, nivel + 1, "\\-- ")
    return resultado


def mostrar_arbol(avl, titulo="Arbol AVL"):
    print(f"\n=== {titulo} ===")
    if avl.raiz is None:
        print("(vacio)")
    else:
        print(_visualizar_arbol(avl.raiz))


def mostrar_recorridos(avl, titulo="Árbol"):
    print(f"\n=== Recorridos: {titulo} ===")
    inorden = avl.recorrido_inorden()
    preorden = avl.recorrido_preorden()
    postorden = avl.recorrido_postorden()
    print(f"Inorden:   {inorden}")
    print(f"Preorden:  {preorden}")
    print(f"Postorden: {postorden}")


def mostrar_busqueda(avl_info, dato_encontrado):
    print("\n=== Resultado de Busqueda AVL ===")
    if dato_encontrado is not None:
        print(f"[OK] Dato ENCONTRADO: {dato_encontrado}")
    else:
        print("[NO] Dato NO ENCONTRADO")
    print(f"Comparaciones: {avl_info['comparaciones']}")
    print(f"Nodos visitados: {avl_info['nodos_visitados']}")
    print(f"Recorrido: {' -> '.join(avl_info['recorrido'])}")


def mostrar_estadisticas(stats):
    print("\n" + "=" * 50)
    print("        ESTADISTICAS DEL SISTEMA")
    print("=" * 50)
    print(f"  Altura arbol estudiantes:           {stats['altura_estudiantes']}")
    print(f"  Altura arbol cursos:                {stats['altura_cursos']}")
    print(f"  Factor balance estudiantes:         {stats['balance_estudiantes']}")
    print(f"  Factor balance cursos:              {stats['balance_cursos']}")
    print(f"  Total estudiantes:                  {stats['total_estudiantes']}")
    print(f"  Total cursos:                       {stats['total_cursos']}")
    print(f"  Total matriculas:                   {stats['total_matriculas']}")
    print(f"  Profundidad maxima estudiantes:     {stats['profundidad_max_estudiantes']}")
    print(f"  Profundidad maxima cursos:          {stats['profundidad_max_cursos']}")
    print("=" * 50)

    n_est = stats['total_estudiantes']
    n_cursos = stats['total_cursos']
    if n_est > 0:
        log2 = n_est.bit_length()
        print(f"  Eficiencia AVL estudiantes: O(log n) ~ {log2} (optimo para {n_est} nodos)")
    if n_cursos > 0:
        log2_c = n_cursos.bit_length()
        print(f"  Eficiencia AVL cursos:      O(log n) ~ {log2_c} (optimo para {n_cursos} nodos)")
    print("=" * 50)

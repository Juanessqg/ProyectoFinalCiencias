class NodoAVL:
    def __init__(self, dato):
        self.dato = dato
        self.izquierda = None
        self.derecha = None
        self.altura = 1


class ArbolAVL:
    def __init__(self):
        self.raiz = None
        self._comparaciones = 0
        self._nodos_visitados = 0
        self._recorrido = []

    def _altura(self, nodo):
        if nodo is None:
            return 0
        return nodo.altura

    def _balance(self, nodo):
        if nodo is None:
            return 0
        return self._altura(nodo.izquierda) - self._altura(nodo.derecha)

    def _rotacion_izquierda(self, z):
        y = z.derecha
        T2 = y.izquierda
        y.izquierda = z
        z.derecha = T2
        z.altura = 1 + max(self._altura(z.izquierda), self._altura(z.derecha))
        y.altura = 1 + max(self._altura(y.izquierda), self._altura(y.derecha))
        return y

    def _rotacion_derecha(self, z):
        y = z.izquierda
        T3 = y.derecha
        y.derecha = z
        z.izquierda = T3
        z.altura = 1 + max(self._altura(z.izquierda), self._altura(z.derecha))
        y.altura = 1 + max(self._altura(y.izquierda), self._altura(y.derecha))
        return y

    def _rotacion_doble_izquierda_derecha(self, z):
        z.izquierda = self._rotacion_izquierda(z.izquierda)
        return self._rotacion_derecha(z)

    def _rotacion_doble_derecha_izquierda(self, z):
        z.derecha = self._rotacion_derecha(z.derecha)
        return self._rotacion_izquierda(z)

    def _balancear(self, nodo, dato):
        balance = self._balance(nodo)
        if balance > 1 and dato < nodo.izquierda.dato:
            return self._rotacion_derecha(nodo)
        if balance < -1 and dato > nodo.derecha.dato:
            return self._rotacion_izquierda(nodo)
        if balance > 1 and dato > nodo.izquierda.dato:
            return self._rotacion_doble_izquierda_derecha(nodo)
        if balance < -1 and dato < nodo.derecha.dato:
            return self._rotacion_doble_derecha_izquierda(nodo)
        return nodo

    def insertar(self, dato):
        self._recorrido = []
        self._comparaciones = 0
        self._nodos_visitados = 0
        self.raiz = self._insertar_rec(self.raiz, dato)

    def _insertar_rec(self, nodo, dato):
        if nodo is None:
            self._nodos_visitados += 1
            return NodoAVL(dato)
        self._comparaciones += 1
        self._nodos_visitados += 1
        if dato < nodo.dato:
            nodo.izquierda = self._insertar_rec(nodo.izquierda, dato)
        elif dato > nodo.dato:
            nodo.derecha = self._insertar_rec(nodo.derecha, dato)
        else:
            return nodo
        nodo.altura = 1 + max(self._altura(nodo.izquierda), self._altura(nodo.derecha))
        return self._balancear(nodo, dato)

    def eliminar(self, dato):
        self._recorrido = []
        self._comparaciones = 0
        self._nodos_visitados = 0
        self.raiz = self._eliminar_rec(self.raiz, dato)

    def _eliminar_rec(self, nodo, dato):
        if nodo is None:
            self._nodos_visitados += 1
            return nodo
        self._comparaciones += 1
        self._nodos_visitados += 1
        if dato < nodo.dato:
            nodo.izquierda = self._eliminar_rec(nodo.izquierda, dato)
        elif dato > nodo.dato:
            nodo.derecha = self._eliminar_rec(nodo.derecha, dato)
        else:
            if nodo.izquierda is None:
                return nodo.derecha
            elif nodo.derecha is None:
                return nodo.izquierda
            temp = self._minimo(nodo.derecha)
            nodo.dato = temp.dato
            nodo.derecha = self._eliminar_rec(nodo.derecha, temp.dato)
        if nodo is None:
            return nodo
        nodo.altura = 1 + max(self._altura(nodo.izquierda), self._altura(nodo.derecha))
        balance = self._balance(nodo)
        if balance > 1 and self._balance(nodo.izquierda) >= 0:
            return self._rotacion_derecha(nodo)
        if balance < -1 and self._balance(nodo.derecha) <= 0:
            return self._rotacion_izquierda(nodo)
        if balance > 1 and self._balance(nodo.izquierda) < 0:
            return self._rotacion_doble_izquierda_derecha(nodo)
        if balance < -1 and self._balance(nodo.derecha) > 0:
            return self._rotacion_doble_derecha_izquierda(nodo)
        return nodo

    def _minimo(self, nodo):
        actual = nodo
        while actual.izquierda is not None:
            actual = actual.izquierda
        return actual

    def buscar(self, dato):
        self._recorrido = []
        self._comparaciones = 0
        self._nodos_visitados = 0
        return self._buscar_rec(self.raiz, dato)

    def _buscar_rec(self, nodo, dato):
        if nodo is None:
            self._nodos_visitados += 1
            self._recorrido.append(f"{dato} no encontrado")
            return None
        self._comparaciones += 1
        self._nodos_visitados += 1
        self._recorrido.append(f"{nodo.dato}")
        if dato == nodo.dato:
            self._recorrido[-1] = f"{nodo.dato} <-- ENCONTRADO"
            return nodo.dato
        elif dato < nodo.dato:
            return self._buscar_rec(nodo.izquierda, dato)
        else:
            return self._buscar_rec(nodo.derecha, dato)

    def recorrido_inorden(self):
        resultado = []
        self._inorden_rec(self.raiz, resultado)
        return resultado

    def _inorden_rec(self, nodo, resultado):
        if nodo:
            self._inorden_rec(nodo.izquierda, resultado)
            resultado.append(nodo.dato)
            self._inorden_rec(nodo.derecha, resultado)

    def recorrido_preorden(self):
        resultado = []
        self._preorden_rec(self.raiz, resultado)
        return resultado

    def _preorden_rec(self, nodo, resultado):
        if nodo:
            resultado.append(nodo.dato)
            self._preorden_rec(nodo.izquierda, resultado)
            self._preorden_rec(nodo.derecha, resultado)

    def recorrido_postorden(self):
        resultado = []
        self._postorden_rec(self.raiz, resultado)
        return resultado

    def _postorden_rec(self, nodo, resultado):
        if nodo:
            self._postorden_rec(nodo.izquierda, resultado)
            self._postorden_rec(nodo.derecha, resultado)
            resultado.append(nodo.dato)

    def obtener_altura(self):
        return self._altura(self.raiz)

    def obtener_factor_balance(self):
        return self._balance(self.raiz)

    def obtener_profundidad_maxima(self):
        return self._altura(self.raiz)

    def obtener_profundidad(self, valor):
        return self._profundidad_rec(self.raiz, valor, 0)

    def _profundidad_rec(self, nodo, valor, prof):
        if nodo is None:
            return -1
        if nodo.dato == valor:
            return prof
        if valor < nodo.dato:
            return self._profundidad_rec(nodo.izquierda, valor, prof + 1)
        return self._profundidad_rec(nodo.derecha, valor, prof + 1)

    def total_nodos(self):
        return self._contar_nodos(self.raiz)

    def _contar_nodos(self, nodo):
        if nodo is None:
            return 0
        return 1 + self._contar_nodos(nodo.izquierda) + self._contar_nodos(nodo.derecha)

    def obtener_datos(self):
        return self.recorrido_inorden()

    def get_ultima_busqueda_recorrido(self):
        return self._recorrido

    def get_ultima_busqueda_comparaciones(self):
        return self._comparaciones

    def get_ultima_busqueda_nodos(self):
        return self._nodos_visitados

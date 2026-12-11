# Importa deque para usar una pila o una cola con operaciones eficientes en sus extremos.
from collections import deque


# Define la comprobación de que los paréntesis, corchetes y llaves están equilibrados.
def equilibrados(texto: str) -> bool: # Costes de tiempo y memoria indicados debajo.
    # Tiempo: mejor O(1), peor O(len(texto)); memoria adicional O(len(texto)), peor caso.
    # La pila guarda los símbolos de apertura aún pendientes de cierre.
    # Comprueba si el texto está vacío.
    if (texto == ""):
        # Considera equilibrado el texto que no contiene ningún símbolo.
        return True
    # Crea una deque usada como pila de símbolos de apertura pendientes.
    pila_cierres = deque()
    # Recorre los caracteres del texto en el orden en que aparecen.
    for elemento in texto:
        # Comprueba si el carácter abre un paréntesis, una llave o un corchete.
        if elemento == "(" or elemento == "{" or elemento == "[":
            # Apila esa apertura por la izquierda para que sea la próxima que se cierre.
            pila_cierres.appendleft(elemento)
            # Pasa al siguiente carácter porque esta apertura ya se ha procesado.
            continue
        
        # Comprueba si el carácter es uno de los tres símbolos de cierre.
        elif elemento == ")" or elemento == "}" or elemento == "]":
            # Comprueba si se intenta cerrar algo cuando no hay ninguna apertura pendiente.
            if (pila_cierres == deque([])):
                # Devuelve False porque el cierre no tiene una apertura que lo empareje.
                return False
            # Lee la apertura más reciente sin retirarla todavía de la pila.
            elemento_pila = pila_cierres[0]
            # Detecta una apertura de paréntesis seguida de un cierre de otro tipo.
            if (elemento_pila == "(" and elemento != ")"):
                # Rechaza el texto por esa pareja incompatible.
                return False
            # Detecta una apertura de llave seguida de un cierre de otro tipo.
            elif (elemento_pila == "{" and elemento != "}"):
                # Rechaza el texto porque la llave no se ha cerrado con su símbolo correspondiente.
                return False
            # Detecta una apertura de corchete seguida de un cierre de otro tipo.
            elif (elemento_pila == "[" and elemento != "]"):
                # Rechaza el texto porque el corchete no se ha cerrado correctamente.
                return False
            
            # Retira la apertura de la pila después de comprobar que el cierre corresponde.
            pila_cierres.popleft()
    
    # Comprueba si, al terminar el texto, ya no queda ninguna apertura pendiente.
    if (pila_cierres == deque([])):
        # Devuelve True porque todos los símbolos encontrados han quedado emparejados.
        return True
    
    # Devuelve False si todavía queda alguna apertura sin cerrar.
    return False


# Define el procesamiento de las órdenes de una cola de personas.
def procesar_turnos(ordenes: list[tuple[str, str]]) -> list[str]: # Costes de tiempo y memoria indicados debajo.
    # Tiempo y memoria adicional: O(len(ordenes)), contando cola y lista resultado.
    # Cada orden ejecuta un número constante de operaciones de deque.
    # Crea la lista que almacenará las respuestas a las consultas y atenciones.
    lista_secuencia = []
    # Crea la cola de personas pendientes de ser atendidas.
    cola_ordenes = deque()

    # Lee el tipo de instrucción y la persona asociados a cada orden.
    for instruccion, persona in ordenes:
        # Comprueba si la orden anuncia la llegada de una persona.
        if instruccion == "llega":
            # Añade esa persona al final de la cola.
            cola_ordenes.append(persona)
            # Pasa a la siguiente orden porque la llegada ya está resuelta.
            continue
        
        # Comprueba si se pide consultar quién es la siguiente persona.
        if instruccion == "siguiente":
            # Comprueba si hay alguna persona esperando.
            if cola_ordenes != deque([]):
                # Añade a las respuestas la primera persona sin retirarla de la cola.
                lista_secuencia.append(cola_ordenes[0])
            # Entra si no hay ninguna persona esperando.
            else:
                # Registra VACIA como respuesta a la consulta.
                lista_secuencia.append("VACIA")        
            
            # Pasa a la siguiente orden después de responder la consulta.
            continue
        
        # Comprueba si se pide atender a la primera persona.
        if instruccion == "atiende":
            # Comprueba si existe alguien a quien atender.
            if cola_ordenes != deque([]):
                # Registra como respuesta la persona que está al frente.
                lista_secuencia.append(cola_ordenes[0])
                # Retira de la cola a la persona que acaba de ser atendida.
                cola_ordenes.popleft()
            # Entra si se pidió atender cuando no había nadie esperando.
            else:
                # Registra VACIA para indicar que no pudo atenderse a ninguna persona.
                lista_secuencia.append("VACIA")
        
        
    # Devuelve todas las respuestas en el orden en que se produjeron.
    return lista_secuencia
    


def probar_ejercicios() -> None:
    casos_parentesis = [
        ('', True),
        ('texto sin símbolos', True),
        ('a*(b+[c])', True),
        ('{[()]}', True),
        ('([)]', False),
        ('((', False),
        (']', False),
        ('(]', False),
    ]
    for texto, esperado in casos_parentesis:
        obtenido = equilibrados(texto)
        assert obtenido == esperado, (
            f'equilibrados({texto!r}): esperado {esperado}, obtenido {obtenido}'
        )

    casos_turnos = [
        ([], []),
        ([('siguiente', ''), ('atiende', '')], ['VACIA', 'VACIA']),
        ([('llega', 'Ana'), ('llega', 'Luis'), ('siguiente', ''),
          ('atiende', ''), ('atiende', ''), ('atiende', '')],
         ['Ana', 'Ana', 'Luis', 'VACIA']),
        ([('llega', 'Ana'), ('llega', 'Luis'), ('siguiente', ''),
          ('llega', 'Eva'), ('atiende', ''), ('siguiente', ''),
          ('atiende', ''), ('llega', 'Paco'), ('atiende', ''),
          ('atiende', ''), ('atiende', '')],
         ['Ana', 'Ana', 'Luis', 'Luis', 'Eva', 'Paco', 'VACIA']),
    ]
    for ordenes, esperado in casos_turnos:
        obtenido = procesar_turnos(ordenes)
        assert obtenido == esperado, (
            f'procesar_turnos({ordenes!r}): esperado {esperado}, obtenido {obtenido}'
        )
    print('12 casos superados')


if __name__ == '__main__':
    probar_ejercicios()

import sys


# Declara la función de la miniprueba que recibe una lista de valores y debería devolver otra.
def solucion(valores: list[int]) -> list[int]:
    # TODO
    # Pendiente de implementar. Complejidad pedida: tiempo y memoria no determinables sin el enunciado.
    # La plantilla no especifica qué transformación debe realizar sobre valores.
    # Detiene la ejecución indicando que el ejercicio todavía no está implementado.
    raise NotImplementedError


def main() -> None:
    datos = list(map(int, sys.stdin.buffer.read().split()))
    n = datos[0]
    valores = datos[1:n + 1]
    resultado = solucion(valores)
    sys.stdout.write(" ".join(map(str, resultado)) + "\nO(?) O(?)\n")
    # TODO: sustituye los interrogantes por la complejidad calculada.


if __name__ == "__main__":
    main()

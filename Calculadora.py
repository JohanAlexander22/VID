"""Calculadora en Python.

Escribe una operación como "2 + 3 * 4", "(10 - 4) / 3" o "2 ** 8" y presiona Enter.
Comandos: "ans" usa el último resultado, "salir" cierra el programa.
"""

import ast
import operator

OPERADORES = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.FloorDiv: operator.floordiv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}


def evaluar(nodo):
    """Evalúa un árbol de expresión permitiendo solo números y operadores."""
    if isinstance(nodo, ast.Expression):
        return evaluar(nodo.body)
    if isinstance(nodo, ast.Constant) and isinstance(nodo.value, (int, float)):
        return nodo.value
    if isinstance(nodo, ast.BinOp) and type(nodo.op) in OPERADORES:
        izquierda = evaluar(nodo.left)
        derecha = evaluar(nodo.right)
        if isinstance(nodo.op, ast.Pow) and abs(derecha) > 1000:
            raise ValueError("El exponente es demasiado grande.")
        return OPERADORES[type(nodo.op)](izquierda, derecha)
    if isinstance(nodo, ast.UnaryOp) and type(nodo.op) in OPERADORES:
        return OPERADORES[type(nodo.op)](evaluar(nodo.operand))
    raise ValueError("Expresión no válida.")


def calcular(texto):
    return evaluar(ast.parse(texto, mode="eval"))


def formatear(valor):
    if isinstance(valor, float) and valor.is_integer():
        return str(int(valor))
    return str(round(valor, 10)) if isinstance(valor, float) else str(valor)


def main():
    print("Calculadora  (operadores: + - * / // % ** y paréntesis)")
    print('Escribe "salir" para terminar.\n')
    ultimo = 0

    while True:
        try:
            entrada = input(">>> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break

        if not entrada:
            continue
        if entrada.lower() in ("salir", "exit", "q"):
            break

        entrada = entrada.lower().replace("ans", f"({ultimo})").replace("^", "**")

        try:
            resultado = calcular(entrada)
        except ZeroDivisionError:
            print("Error: no se puede dividir entre cero.")
        except (SyntaxError, ValueError, OverflowError) as error:
            print(f"Error: {error if isinstance(error, ValueError) else 'expresión no válida.'}")
        else:
            ultimo = resultado
            print(formatear(resultado))


if __name__ == "__main__":
    main()
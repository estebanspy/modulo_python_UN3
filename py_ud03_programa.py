# =============================================================================
# PROGRAMA: Funciones propias y recursividad en Python
# MÓDULO:   Python optativo — UD03
# AUTOR:    Esteban Ospina
# FECHA:    Marzo 2026
# =============================================================================
# DESCRIPCIÓN:
#   Implementa tres funciones propias con recursividad:
#     1. factorial(n)  → Calcula n! de forma recursiva
#     2. fibonacci(n)  → Devuelve el término n de la serie Fibonacci
#     3. potencia(b,e) → Calcula b^e de forma recursiva (función extra)
#   Incluye un menú interactivo y validación de entradas.
# =============================================================================


# =============================================================================
# BLOQUE DE FUNCIONES
# Cada función está documentada con su propósito, parámetros y valor de retorno.
# =============================================================================


def factorial(n):
    """
    Calcula el factorial de un número entero no negativo de forma recursiva.

    El factorial se define como:
        0! = 1              (caso base)
        n! = n * (n-1)!    (caso recursivo)

    Ejemplo: factorial(5) → 5 * 4 * 3 * 2 * 1 = 120

    Parámetros:
        n (int): Número entero >= 0

    Retorna:
        int: El factorial de n

    Lanza:
        ValueError: Si n es negativo
    """
    # Validación: el factorial no está definido para números negativos
    if n < 0:
        raise ValueError("El factorial no está definido para números negativos.")

    # CASO BASE: el factorial de 0 (y de 1) es 1
    # Sin este caso base, la función llamaría infinitamente a sí misma
    if n == 0 or n == 1:
        return 1

    # CASO RECURSIVO: n! = n * (n-1)!
    # La función se llama a sí misma con un valor menor en cada iteración
    return n * factorial(n - 1)


def fibonacci(n):
    """
    Devuelve el término n de la serie de Fibonacci de forma recursiva.

    La serie de Fibonacci se define como:
        fibonacci(0) = 0    (caso base)
        fibonacci(1) = 1    (caso base)
        fibonacci(n) = fibonacci(n-1) + fibonacci(n-2)  (caso recursivo)

    Serie: 0, 1, 1, 2, 3, 5, 8, 13, 21, 34, ...
    Ejemplo: fibonacci(6) → 8

    Parámetros:
        n (int): Posición en la serie (>= 0)

    Retorna:
        int: El término n de la serie Fibonacci

    Lanza:
        ValueError: Si n es negativo
    """
    # Validación: la serie no está definida para posiciones negativas
    if n < 0:
        raise ValueError("La posición debe ser un número entero no negativo.")

    # CASO BASE 1: el término 0 de Fibonacci es 0
    if n == 0:
        return 0

    # CASO BASE 2: el término 1 de Fibonacci es 1
    if n == 1:
        return 1

    # CASO RECURSIVO: F(n) = F(n-1) + F(n-2)
    # Cada llamada reduce n hasta llegar a uno de los casos base
    return fibonacci(n - 1) + fibonacci(n - 2)


def potencia(base, exponente):
    """
    Calcula base^exponente de forma recursiva. (Función extra — valoración positiva)

    Se define como:
        potencia(b, 0) = 1          (caso base)
        potencia(b, e) = b * potencia(b, e-1)  (caso recursivo)

    Ejemplo: potencia(2, 8) → 256

    Parámetros:
        base (float): La base de la potencia
        exponente (int): El exponente (>= 0)

    Retorna:
        float: El resultado de base^exponente
    """
    # CASO BASE: cualquier número elevado a 0 es 1
    if exponente == 0:
        return 1

    # CASO RECURSIVO: b^e = b * b^(e-1)
    return base * potencia(base, exponente - 1)


# =============================================================================
# FUNCIONES AUXILIARES — Entrada de datos con validación
# =============================================================================


def pedir_entero_no_negativo(mensaje):
    """
    Solicita al usuario un número entero >= 0, repitiendo hasta recibir
    una entrada válida.

    Parámetros:
        mensaje (str): Texto mostrado al usuario en el input

    Retorna:
        int: El número entero introducido por el usuario
    """
    while True:
        try:
            valor = int(input(mensaje))
            if valor < 0:
                print("  ⚠  Debes introducir un número mayor o igual a 0.")
            else:
                return valor
        except ValueError:
            print("  ⚠  Entrada no válida. Introduce un número entero.")


def pedir_numero(mensaje):
    """
    Solicita un número (int o float) al usuario.

    Retorna:
        float: El número introducido
    """
    while True:
        try:
            return float(input(mensaje))
        except ValueError:
            print("  ⚠  Introduce un número válido.")


def mostrar_separador():
    """Imprime una línea separadora para mejorar la legibilidad de la salida."""
    print("-" * 50)


# =============================================================================
# FUNCIÓN DEL MENÚ — Punto de entrada interactivo
# =============================================================================


def mostrar_menu():
    """
    Muestra el menú principal de la aplicación y retorna la opción elegida.

    Retorna:
        str: La opción seleccionada por el usuario
    """
    print("\n" + "=" * 50)
    print("   CALCULADORA DE FUNCIONES RECURSIVAS")
    print("=" * 50)
    print("  1. Calcular factorial (n!)")
    print("  2. Calcular término de Fibonacci")
    print("  3. Calcular potencia (b^e)")
    print("  0. Salir")
    print("-" * 50)
    return input("  Elige una opción: ").strip()


def ejecutar_factorial():
    """Pide el número al usuario y muestra el resultado del factorial."""
    mostrar_separador()
    print("  FACTORIAL")
    mostrar_separador()
    n = pedir_entero_no_negativo("  Introduce n para calcular n!: ")
    resultado = factorial(n)
    print(f"\n  {n}! = {resultado}")


def ejecutar_fibonacci():
    """Pide la posición al usuario y muestra el término de Fibonacci."""
    mostrar_separador()
    print("  SERIE DE FIBONACCI")
    mostrar_separador()
    n = pedir_entero_no_negativo("  Introduce la posición n (0, 1, 2, ...): ")
    resultado = fibonacci(n)
    # Mostramos también los primeros términos de la serie para contexto
    primeros = [fibonacci(i) for i in range(min(n + 1, 10))]
    print(f"\n  Serie: {primeros}{'...' if n >= 10 else ''}")
    print(f"  fibonacci({n}) = {resultado}")


def ejecutar_potencia():
    """Pide base y exponente al usuario y muestra el resultado de la potencia."""
    mostrar_separador()
    print("  POTENCIA RECURSIVA")
    mostrar_separador()
    base = pedir_numero("  Introduce la base: ")
    exponente = pedir_entero_no_negativo("  Introduce el exponente (>= 0): ")
    resultado = potencia(base, exponente)
    print(f"\n  {base}^{exponente} = {resultado}")


# =============================================================================
# BLOQUE PRINCIPAL — if __name__ == "__main__"
# Este bloque solo se ejecuta cuando el archivo se lanza directamente,
# no cuando se importa como módulo desde otro archivo.
# =============================================================================

if __name__ == "__main__":

    # Demostraciones automáticas al arrancar el programa
    print("=" * 50)
    print("   DEMOSTRACIÓN AUTOMÁTICA")
    print("=" * 50)
    print(f"  factorial(0)  = {factorial(0)}")
    print(f"  factorial(5)  = {factorial(5)}")
    print(f"  factorial(10) = {factorial(10)}")
    mostrar_separador()
    print(f"  fibonacci(0)  = {fibonacci(0)}")
    print(f"  fibonacci(6)  = {fibonacci(6)}")  # Debe dar 8
    print(f"  fibonacci(10) = {fibonacci(10)}")
    mostrar_separador()
    print(f"  potencia(2,8) = {potencia(2, 8)}")
    print(f"  potencia(3,4) = {potencia(3, 4)}")

    # Menú interactivo
    continuar = True
    while continuar:
        opcion = mostrar_menu()

        if opcion == "1":
            ejecutar_factorial()
        elif opcion == "2":
            ejecutar_fibonacci()
        elif opcion == "3":
            ejecutar_potencia()
        elif opcion == "0":
            print("\n  ¡Hasta luego!")
            continuar = False
        else:
            print("  ⚠  Opción no válida. Elige entre 0 y 3.")

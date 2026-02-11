import random
import os


filas_cols = 9
num_minas = 10

tablero_minas = []
tablero_visible = []
tablero_revelado = []

primer_movimiento = True


def generar_minas(filas_cols, num_minas):
    tablero = [True] * num_minas + [False] * (filas_cols ** 2 - num_minas)
    random.shuffle(tablero)
    return [tablero[i:i + filas_cols] for i in range(0, len(tablero), filas_cols)]


def generar_tablero():
    global tablero_visible, tablero_revelado
    tablero_visible = [['.' for _ in range(filas_cols)] for _ in range(filas_cols)]
    tablero_revelado = [[False for _ in range(filas_cols)] for _ in range(filas_cols)]


def imprimir_tablero():
    print("\n  ", end="")
    for i in range(1, filas_cols + 1):
        print(i, end=" ")
    print()

    for i in range(filas_cols):
        print(chr(65 + i), end=" ")
        for j in range(filas_cols):
            print(tablero_visible[i][j], end=" ")
        print()


def buscar_coordenada(coord):
    if len(coord) < 2:
        return None

    fila = coord[0].upper()
    if not fila.isalpha():
        return None

    try:
        col = int(coord[1:]) - 1
    except:
        return None

    f = ord(fila) - 65
    if 0 <= f < filas_cols and 0 <= col < filas_cols:
        return f, col

    return None


def pedir_coordenada():
    while True:
        coord = input("Ingrese coordenada (ejemplo A1): ")
        res = buscar_coordenada(coord)
        if res:
            f, c = res
            if not tablero_revelado[f][c]:
                return f, c
        print("Coordenada inválida o ya revelada.")


def vecinos(f, c):
    lista = []
    for df in [-1, 0, 1]:
        for dc in [-1, 0, 1]:
            if df == 0 and dc == 0:
                continue
            nf, nc = f + df, c + dc
            if 0 <= nf < filas_cols and 0 <= nc < filas_cols:
                lista.append((nf, nc))
    return lista


def contar_minas(f, c):
    return sum(1 for nf, nc in vecinos(f, c) if tablero_minas[nf][nc])


def desplazar_mina(f, c):
    tablero_minas[f][c] = False
    for i in range(filas_cols):
        for j in range(filas_cols):
            if not tablero_minas[i][j]:
                tablero_minas[i][j] = True
                return


def mostrar_contenido(f, c):
    pila = [(f, c)]

    while pila:
        x, y = pila.pop()
        if tablero_revelado[x][y]:
            continue

        tablero_revelado[x][y] = True
        minas = contar_minas(x, y)

        if minas == 0:
            tablero_visible[x][y] = ' '
            for v in vecinos(x, y):
                pila.append(v)
        else:
            tablero_visible[x][y] = str(minas)


def mostrar_minas():
    for i in range(filas_cols):
        for j in range(filas_cols):
            if tablero_minas[i][j]:
                tablero_visible[i][j] = '*'


def revelar_coordenada(f, c):
    global primer_movimiento

    if tablero_minas[f][c]:
        if primer_movimiento:
            desplazar_mina(f, c)
        else:
            mostrar_minas()
            return False

    mostrar_contenido(f, c)
    primer_movimiento = False
    return True


def verificar_victoria():
    for i in range(filas_cols):
        for j in range(filas_cols):
            if not tablero_minas[i][j] and not tablero_revelado[i][j]:
                return False
    return True


def partida():
    while True:
        imprimir_tablero()
        f, c = pedir_coordenada()

        if not revelar_coordenada(f, c):
            imprimir_tablero()
            print("\nLo siento, perdiste.")
            break

        if verificar_victoria():
            imprimir_tablero()
            print("\nHas ganado, ¡felicidades!")
            break


def menu():
    global filas_cols, num_minas, tablero_minas, primer_movimiento

    print("******Bienvenido al juego de BUSCAMINAS******")
    print("1. Normal")
    print("2. Avanzado")
    print("3. Salir")
    op = int(input("Seleccione modo: "))
    while op >=4:
        print("Opción inválida.")
        op = int(input("Seleccione modo: "))

    if op == 1:
            filas_cols = 9
            num_minas = 10
    elif op == 2:
            filas_cols = 16
            num_minas = 25
    elif op == 3:
            print("Saliendo del juego...")
            os._exit(0)
    else:
         print("Opción inválida.")
    tablero_minas = generar_minas(filas_cols, num_minas)
    generar_tablero()
    primer_movimiento = True
    partida()


menu()

Matriz = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

transpuesta = list(map(lambda *fila: list(fila), *Matriz))
print(transpuesta)

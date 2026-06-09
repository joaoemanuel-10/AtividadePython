# AtividadePython
for numero in range(10):
    if numero == 0:
        anterior = 0
    else:
        anterior = numero - 1

    soma = numero + anterior

    print("Número atual:", numero)
    print("Número anterior:", anterior)
    print("Soma:", soma)
    print("-" * 20)

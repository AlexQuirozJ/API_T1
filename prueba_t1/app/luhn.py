import random

def validar_luhn(numero: str) -> bool:
    total = 0
    reverse = numero[::-1]

    for i, d in enumerate(reverse):
        n = int(d)
        if i % 2 == 1:
            n *= 2
            if n > 9:
                n -= 9
        total += n

    return total % 10 == 0


def generar_tarjeta(bin="453957", length=16):
    number = bin
    while len(number) < length - 1:
        number += str(random.randint(0, 9))

    for d in range(10):
        candidate = number + str(d)
        if validar_luhn(candidate):
            return candidate

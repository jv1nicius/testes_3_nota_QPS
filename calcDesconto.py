def calcDesconto(isDiaUtil, idade):
    preco = 40
    if idade < 0:
        raise ValueError("Idade inválida!")
    if idade >= 60:
        preco *= 0.5
        return preco
    if (idade <= 12) and (isDiaUtil):
        preco *= 0.5
        return preco
    elif idade <= 12 and (not isDiaUtil):
        preco = preco - (preco * 0.25)
        return preco
    if isDiaUtil:
        preco = preco - (preco * 0.1)
        return preco
    else:
        return preco
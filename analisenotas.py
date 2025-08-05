

def notas(*n, status=False):
    a= dict()
    a["qtd"] = len(n)
    a["maior"] = max(n)
    a["menor"] = min(n)
    a["media"] = sum(n)/len(n)

    if status:
        if a["media"] >= 7:
            a["status"] = 'Boa'
        elif a["media"] >= 5:
            a["status"] = 'Razoável'
        else:
            a["status"] = 'Ruim'
    return a


r = notas(4, 9.7, 5.1, status=True)
print(r)


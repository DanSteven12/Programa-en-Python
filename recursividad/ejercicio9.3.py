def muestra(infe,sup):
    if infe <= sup:
        print(f"{infe}" )
        muestra(infe +2, sup)

limiteinfe = int(input("introduce el limite inferior:"))
limitesup = int(input("introduce el limite superior:"))

if limitesup < limiteinfe:
    print("error el limite superior debe ser mayor o igual al inferrior")
else:
    muestra(limiteinfe,limitesup)
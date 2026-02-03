def ejercicio_6():
    n1 = int(input("ingrese el primer numero: "))
    n2 = int(input("ingrese el segundo numero: "))
    l = []
    for i in range(n1,n2):
        l.append(i)

    lon =len(l)
    print("Hay una distancia de",lon, "entre", n1, "y", n2)


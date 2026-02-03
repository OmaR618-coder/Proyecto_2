cantidad = float(input("Ingrese la cantidad a invertir: "))
interes = float(input("ingrese el interes anual: "))
años = int(input("Ingrese el numero de años que durara la inversión: "))
vf = cantidad*(interes+1)
total = vf*años
print("El total es de: ", total)
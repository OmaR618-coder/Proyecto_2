from ejercicios.conversiones.ejercicio_3 import ejercicio_3
import ejercicios.formulas.ejercicio_1 as fn
import ejercicios.formulas.ejercicio_6 as fn1
import ejercicios.series.ejercicio_7 as fn2
def menu_principal():
    while True:
            print("Menú Principal")
            print("1)  Ejercicio 1")
            print("2)  Ejercicio 3")
            print("3)  Ejercicio 6")
            print("4)  Ejercicio 7")
            print("5)  Salir")
            op = int(input("Eliga opción: "))
            match(op):
                case 1:
                    ejercicio_3()
                case 2:
                    fn.ejercicio_1()
                case 3:
                    fn1.ejercicio_6()
                case 4:
                    fn2.ejercicio_7()
                case 5:
                    break
                case _:
                    print("Opción no válida")
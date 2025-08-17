a = int(input("Ingrese el primer valor: "))
b = int(input("Ingrese el segundo valor: "))


operaciones = {
    1: "Suma",
    2: "Resta",
    3: "Multiplicación",
    4: "División"
}

ing = int(input("1.Suma, 2.Resta, 3.Multiplicación, 4.División: "))

if ing in operaciones:
    print(f"Seleccionaste {operaciones[ing]}")
    if ing == 1:
        print(a + b)
    elif ing == 2:
        print(a - b)
    elif ing == 3:
        print(a * b)
    elif ing == 4:
        if b != 0:
            print(a / b)
        else:
            print("Error: división entre cero")
else:
    print("Opción no válida")
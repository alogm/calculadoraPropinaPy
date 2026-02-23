print("¡Calculadora de Propinas!")

entrada = input("Ingrese el total de la cuenta: $")
porcentaje = input("Ingrese el porcentaje de propina (10, 15, 20 o más): ")
personas = input("Ingrese el total de personas a dividir la cuenta: ")

try:
    total_usuaro = float(entrada)
    total_propina = int(porcentaje)
    total_personas = int(personas)

    total = total_usuaro * (total_propina / 100)
    print(f"El total de propina es: {round(total, 2)}")

    total_neto = total_usuaro + total
    print(f"Total a pagar: {round(total_neto, 2)}")

    total_por_usuario = total_neto / total_personas
    print(f"El total por usuario es de: {round(total_por_usuario, 2)}")

except ValueError:
    print("Error: Ingrese solo números")
except ZeroDivisionError:
    print("Error: No puedes dividir la cuenta entre 0 personas.")

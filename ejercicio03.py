class OperadorInvalidoError(Exception):
    pass

def calcular(operacion):
    try:
        partes = operacion.split()

        if len(partes) != 3:
            raise ValueError("Formato incorrecto. Use: numero operador numero")

        numero1_str, operador, numero2_str = partes

        numero1 = float(numero1_str)
        numero2 = float(numero2_str)

        if operador not in ["+", "-", "*", "/"]:
            raise OperadorInvalidoError(f"Operador inválido: {operador}")

        if operador == "+":
            resultado = numero1 + numero2
        elif operador == "-":
            resultado = numero1 - numero2
        elif operador == "*":
            resultado = numero1 * numero2
        elif operador == "/":
            if numero2 == 0:
                raise ZeroDivisionError("No se puede dividir entre cero")
            resultado = numero1 / numero2

        print(f"Resultado: {resultado}")

    except ZeroDivisionError:
        print("Error: división entre cero no permitida.")

    except ValueError as e:
        print("Error: valores inválidos.", e)

    except OperadorInvalidoError as e:
        print("Error:", e)


operacion = input("Ingrese una operación: ")
calcular(operacion)
# CALCULADORA JUAN CARLOS TEJADA  TALLER EN CLASE 
# Función para sumar dos números
def sumar(a, b):
    return a + b

# Función para restar dos números
def restar(a, b):
    return a - b

# Función para multiplicar dos números
def multiplicar(a, b):
    return a * b

# Función para dividir dos números
def dividir(a, b):
    if b == 0:
        return "Error: ¡División por 0 no te voy a permitir realizarla!"
    return a / b

# --- Función Principal de la Calculadora ---
def calculadora():
    print(" por favor selecciona un de estas opciones:")
    print("1. Suma")
    print("2. Resta")
    print("3. Multiplicación")
    print("4. División")

    while True:
        # Pide al usuario que seleccione la operación
        eleccion = input("Ingresa la opción (1/2/3/4): ")

        # Verifica si la elección es válida
        if eleccion in ('1', '2', '3', '4'):
            try:
                num1 = float(input("Ingresa el primer número: "))
                num2 = float(input("Ingresa el segundo número: "))
            except ValueError:
                print("Entrada no válida. Por favor, ingresa un número.")
                continue

            if eleccion == '1':
                print(f"Resultado de {num1} + {num2} = {sumar(num1, num2)}")

            elif eleccion == '2':
                print(f"Resultado de {num1} - {num2} = {restar(num1, num2)}")

            elif eleccion == '3':
                print(f"Resultado de {num1} * {num2} = {multiplicar(num1, num2)}")

            elif eleccion == '4':
                resultado = dividir(num1, num2)
                print(f"Resultado de {num1} / {num2} = {resultado}")
            
            # Pregunta si el usuario quiere hacer otro cálculo
            otra_vez = input("¿Quieres hacer otro cálculo? (sí/no): ")
            if otra_vez.lower() != 'sí' and otra_vez.lower() != 'si':
                print("¡Hasta Pronto")
                break
        else:
            print("Opción no válida. Por favor, intenta de nuevo.")

# Ejecutar la función principal
if __name__ == "__main__":
    calculadora()
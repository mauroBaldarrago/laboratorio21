from geo_metria import Rectangulo, Triangulo, Circulo

rectangulo = Rectangulo(4, 6)
triangulo = Triangulo(3, 4, 5)
circulo = Circulo(2)

figuras = [rectangulo, triangulo, circulo]

for figura in figuras:
    print(f"Figura: {figura.__class__.__name__}")
    print(f"Área: {figura.area():.2f}")
    print(f"Perímetro: {figura.perimetro():.2f}")
    print()

    print("geometria.py cargado correctamente")
print("Clases disponibles:", dir())
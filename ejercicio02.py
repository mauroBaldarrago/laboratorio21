class Libro:
    def __init__(self, titulo, autor, año):
        self.titulo = titulo
        self.autor = autor
        self.año = año
        self.disponible = True

    def prestar(self):
        if self.disponible:
            self.disponible = False
            print(f"Libro '{self.titulo}' prestado correctamente.")
        else:
            print(f"El libro '{self.titulo}' ya está prestado.")

    def devolver(self):
        if not self.disponible:
            self.disponible = True
            print(f"Libro '{self.titulo}' devuelto correctamente.")
        else:
            print(f"El libro '{self.titulo}' ya estaba disponible.")

    def __str__(self):
        estado = "Disponible" if self.disponible else "Prestado"
        return f"{self.titulo} - {self.autor} ({self.año}) | {estado}"

class LibroDigital(Libro):
    def __init__(self, titulo, autor, año, formato, tamanio_mb):
        super().__init__(titulo, autor, año)
        self.formato = formato
        self.tamanio_mb = tamanio_mb

    def prestar(self):
        print(
            f"Libro digital '{self.titulo}' descargado "
            f"({self.formato}, {self.tamanio_mb} MB)."
        )

    def __str__(self):
        return (
            f"{self.titulo} - {self.autor} ({self.año}) | "
            f"Digital {self.formato} | Siempre disponible"
        )

class Biblioteca:
    def __init__(self):
        self.libros = []

    def agregar_libro(self, libro):
        self.libros.append(libro)

    def listar_libros(self):
        print("\nListado de libros:")
        for libro in self.libros:
            print(libro)

    def buscar_por_autor(self, autor):
        print(f"\nLibros del autor '{autor}':")
        encontrado = False
        for libro in self.libros:
            if libro.autor.lower() == autor.lower():
                print(libro)
                encontrado = True
        if not encontrado:
            print("No se encontraron libros de ese autor.")

    def prestar_libro(self, titulo):
        for libro in self.libros:
            if libro.titulo.lower() == titulo.lower():
                libro.prestar()
                return
        print(f"No se encontró el libro '{titulo}'.")

# Ejecución

biblioteca = Biblioteca()

# Libros físicos
libro1 = Libro("Python Uno", "Ana Lopez", 2020)
libro2 = Libro("Algoritmos Simples", "Carlos Ruiz", 2018)
libro3 = Libro("POO Facil", "Maria Torres", 2019)

# Libros digitales
libro4 = LibroDigital("Python Digital", "Luis Gomez", 2022, "PDF", 4)
libro5 = LibroDigital("Clases en Python", "Luis Gomez", 2023, "EPUB", 3)

# Agregar libros a la biblioteca
biblioteca.agregar_libro(libro1)
biblioteca.agregar_libro(libro2)
biblioteca.agregar_libro(libro3)
biblioteca.agregar_libro(libro4)
biblioteca.agregar_libro(libro5)

# Listar todos los libros
biblioteca.listar_libros()

# Prestar un libro físico
print("\nPrestando un libro físico:")
biblioteca.prestar_libro("Python Uno")

# Prestar un libro digital 5 veces
print("\nPrestando un libro digital 5 veces:")
for _ in range(5):
    biblioteca.prestar_libro("Python Digital")

# Intentar prestar el mismo libro físico
print("\nIntentando prestar el mismo libro físico:")
biblioteca.prestar_libro("Python Uno")

# Buscar libros por autor
biblioteca.buscar_por_autor("Luis Gomez")
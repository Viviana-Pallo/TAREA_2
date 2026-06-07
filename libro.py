# Definición de la clase Libro
class Libro:
    def __init__(self, titulo, autor, año, paginas):
        self.titulo = titulo
        self.autor = autor
        self.año = año
        self.paginas = paginas
        self.leido = False

    # Método para mostrar información del libro
    def mostrar_info(self):
        print(f"'{self.titulo}' de {self.autor}, publicado en {self.año}, {self.paginas} páginas.")

    # Método para marcar el libro como leído
    def marcar_leido(self):
        if not self.leido:
            self.leido = True
            print(f"Has marcado '{self.titulo}' como leído.")
        else:
            print(f"Ya habías leído '{self.titulo}'.")

    # Método para marcar el libro como no leído
    def marcar_no_leido(self):
        if self.leido:
            self.leido = False
            print(f"'{self.titulo}' ahora está marcado como no leído.")
        else:
            print(f"'{self.titulo}' ya estaba sin leer.")
# Crear objetos de la clase Libro
libro1 = Libro("Cien años de soledad", "Gabriel García Márquez", 1967, 417)
libro2 = Libro("El Principito", "Antoine de Saint-Exupéry", 1943, 96)

# Usar métodos
libro1.mostrar_info()
libro1.marcar_leido()
libro1.marcar_no_leido()

libro2.mostrar_info()
libro2.marcar_leido()

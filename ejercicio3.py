class Libro:
    def __init__(self, titulo, autor, paginas):
        self.titulo = titulo
        self.autor = autor
        self.paginas = paginas

    def es_extenso(libro):
        return libro.paginas > 300

libro_corto = Libro("El Principito", "Saint-Exupéry", 96)
libro_largo = Libro("Cien Años de Soledad", "García Márquez", 496)

print(f"'{libro_corto.titulo}': ¿Es extenso? {Libro.es_extenso(libro_corto)}")
print(f"'{libro_largo.titulo}': ¿Es extenso? {Libro.es_extenso(libro_largo)}")
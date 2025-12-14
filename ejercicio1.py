class Persona:
    def __init__(self, nombre, edad, dni):
        self.nombre = nombre
        self.edad = edad
        self.dni = dni

    def presentarse(self):
        print(f"Hola, mi nombre es {self.nombre}, tengo {self.edad} años y mi DNI es {self.dni}.")

persona1 = Persona("Ana", 25, "48375920")
persona2 = Persona("Carlos", 30, "75920483")


persona1.presentarse()
persona2.presentarse()
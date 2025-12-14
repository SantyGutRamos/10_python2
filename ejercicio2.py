class Empleado:
    def __init__(self, nombre, sueldo):
        self.nombre = nombre
        self.sueldo = sueldo

    def mostrar_info(self):
        print(f"Tipo: Empleado, Nombre: {self.nombre}, Sueldo: {self.sueldo}")

class Gerente(Empleado):
    def __init__(self, nombre, sueldo, departamento):
        super().__init__(nombre, sueldo)
        self.departamento = departamento

    def mostrar_info(self):
        print(f"Tipo: Gerente, Nombre: {self.nombre}, Sueldo: {self.sueldo}, Departamento: {self.departamento}")

empleado1 = Empleado("Maria", 50000)
gerente1 = Gerente("Juan", 80000, "Ventas")

empleado1.mostrar_info()
gerente1.mostrar_info()
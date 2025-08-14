class RegistroError(Exception):
    pass
class Galleta:
    def __init__(self,nombre,precio,peso):
        self.valido = True
        if not nombre.strip():
            print("ERROR: El nombre no puede estar vacio.")
            self.valido = False
        if precio <= 0:
            print("ERROR: El precio debe ser mayor a 0.")
            self.valido = False
        if peso <= 0:
            print("ERROR: el peso debe ser mayor a 0.")
            self.valido = False
        self.nombre = nombre
        self.precio = precio
        self.peso = peso
    def mostrar_info(self):
        return f"galleta: {self.nombre}-precio: {self.precio}-peso: {self.peso}g"

class GalletaChispas(Galleta):
    def __init__(self,nombre,precio,peso,cantidad_chispas):
        super().__init__(nombre,precio,peso)
        if cantidad_chispas <= 0:
            print("ERROR: La cantidad de chispas no puede ser negativa.")
            self.valido = True
        self.cantidad_chispas = cantidad_chispas
    def mostrar_info(self):
        return f"{super().mostrar_info()} | Chispas: {self.cantidad_chispas}"

class Relleno:
    def __init__(self,sabor_relleno):
        if not sabor_relleno.strip():
            print("ERROR: El sabor del relleno no puede estar vacio.")
            self.valido = False
            self.sabor_relleno = sabor_relleno
    def descripcion_relleno(self):
        return f"Relleno: {self.sabor_relleno}"

class GalletaRellena(Galleta, Relleno):
    def __init__(self, nombre, precio, peso, sabor_relleno):
        Galleta.__init__(self, nombre, precio, peso)
        Relleno.__init__(self, sabor_relleno)

    def mostrar_info(self):
        return f"{super().mostrar_info()} | {self.describir_relleno()}"
inventario = []
def verificar_nombre(nombre):
    for i in inventario:
        if i.nombre.lower() == nombre.lower():
            return False
    return True

def leer_float(mensaje):
    while True:
        try:
            return float(input(mensaje))
        except ValueError:
            print("Error: ingrese un número válido.")
def leer_int(mensaje):
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Error: ingrese un número entero válido.")


def menu():
    while True:
        print("\n--- Menú de Galletas ---")
        print("1. Registrar galleta básica")
        print("2. Registrar galleta con chispas")
        print("3. Registrar galleta rellena")
        print("4. Listar galletas")
        print("5. Buscar por nombre")
        print("6. Eliminar por nombre")
        print("7. Salir")
        opcion = input("Seleccione una opción: ")











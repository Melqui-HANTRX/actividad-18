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







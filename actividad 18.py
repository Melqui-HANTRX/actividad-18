class RegistroDuplicadoError(Exception):
    pass

class Galleta:
    def __init__(self, nombre, precio, peso):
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
    def __init__(self, nombre, precio, peso, cantidad_chispas):
        super().__init__(nombre, precio, peso)
        if cantidad_chispas <= 0:
            print("ERROR: La cantidad de chispas no puede ser negativa.")
            self.valido = True
        self.cantidad_chispas = cantidad_chispas

    def mostrar_info(self):
        return f"{super().mostrar_info()} | Chispas: {self.cantidad_chispas}"

class Relleno:
    def __init__(self, sabor_relleno):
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
        return f"{super().mostrar_info()} | {self.descripcion_relleno()}"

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
        opcion = input("Seleccione una opción: ").strip()

        match opcion:
            case "1":
                try:
                    nombre = input("Nombre: ").strip()
                    if not verificar_nombre(nombre):
                        raise RegistroDuplicadoError(f"Ya existe una galleta con el nombre {nombre}")
                    precio = leer_float("Precio: ")
                    peso = leer_float("Peso: ")
                    galletasregistradas = Galleta(nombre, precio, peso)
                    if galletasregistradas.valido:
                        inventario.append(galletasregistradas)
                        print("Galleta básica registrada.")
                except (ValueError, RegistroDuplicadoError) as e:
                    print(f"Error: {e}")

            case "2":
                try:
                    nombre = input("Nombre: ").strip()
                    if not verificar_nombre(nombre):
                        raise RegistroDuplicadoError(f"Ya existe una galleta con el nombre {nombre}")
                    precio = leer_float("Precio: ")
                    peso = leer_float("Peso: ")
                    chispas = leer_int("Cantidad de chispas: ")
                    galletasregistradas = GalletaChispas(nombre, precio, peso, chispas)
                    if galletasregistradas.valido:
                        inventario.append(galletasregistradas)
                        print("Galleta con chispas registrada.")
                except (ValueError, RegistroDuplicadoError) as e:
                    print(f"Error: {e}")

            case "3":
                try:
                    nombre = input("Nombre: ").strip()
                    if not verificar_nombre(nombre):
                        raise RegistroDuplicadoError(f"Ya existe una galleta con el nombre {nombre}")
                    precio = leer_float("Precio: ")
                    peso = leer_float("Peso: ")
                    sabor = input("Sabor del relleno: ").strip()
                    galletasregistradas = GalletaRellena(nombre, precio, peso, sabor)
                    if getattr(galletasregistradas, 'valido', True):
                        inventario.append(galletasregistradas)
                        print("Galleta rellena registrada.")
                except (ValueError, RegistroDuplicadoError) as e:
                    print(f"Error: {e}")

            case "4":
                if not inventario:
                    print("No hay galletas registradas.")
                else:
                    for galletasR in inventario:
                        print(galletasR.mostrar_info())

            case "5":
                nombre = input("Ingrese el nombre a buscar: ").strip()
                encontrados = [galletasR for galletasR in inventario if galletasR.nombre.lower() == nombre.lower()]
                if encontrados:
                    for galletasR in encontrados:
                        print(galletasR.mostrar_info())
                else:
                    print("No se encontró la galleta.")

            case "6":
                nombre = input("Ingrese el nombre a eliminar: ").strip()
                for galletasR in inventario:
                    if galletasR.nombre.lower() == nombre.lower():
                        inventario.remove(galletasR)
                        print("Galleta eliminada.")
                        break
                else:
                    print("No se encontró la galleta.")

            case "7":
                print("Saliendo del programa...")
                break

            case _:
                print("Opción no válida, intente nuevamente.")

if __name__ == "__main__":
    menu()

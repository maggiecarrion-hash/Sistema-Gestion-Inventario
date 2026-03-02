import json
import os

class Producto:
    def __init__(self, id_producto, nombre, cantidad, precio):
        self.id = id_producto
        self.nombre = nombre
        self.cantidad = cantidad
        self.precio = precio

    def to_dict(self):
        return {"id": self.id, "nombre": self.nombre, "cantidad": self.cantidad, "precio": self.precio}

class Inventario:
    def __init__(self):
        self.productos = {} # Usamos un Diccionario para búsqueda O(1) por ID
        self.archivo = "inventario.json"
        self.cargar_datos()

    def añadir_producto(self, p):
        self.productos[p.id] = p
        self.guardar_datos()

    def eliminar_producto(self, id_p):
        if id_p in self.productos:
            del self.productos[id_p]
            self.guardar_datos()
            return True
        return False

    def mostrar_inventario(self):
        if not self.productos:
            print("El inventario está vacío.")
        for p in self.productos.values():
            print(f"ID: {p.id} | Nombre: {p.nombre} | Cantidad: {p.cantidad} | Precio: ${p.precio}")

    def guardar_datos(self):
        data = {id: p.to_dict() for id, p in self.productos.items()}
        with open(self.archivo, 'w') as f:
            json.dump(data, f, indent=4)

    def cargar_datos(self):
        if os.path.exists(self.archivo):
            with open(self.archivo, 'r') as f:
                data = json.load(f)
                for id_p, p_data in data.items():
                    self.productos[id_p] = Producto(**p_data)

# Interfaz de Usuario
def menu():
    inv = Inventario()
    while True:
        print("\n--- GESTIÓN DE INVENTARIO ---")
        print("1. Añadir\n2. Eliminar\n3. Mostrar\n4. Salir")
        opc = input("Selecciona: ")
        
        if opc == "1":
            id_p = input("ID: ")
            nombre = input("Nombre: ")
            cant = int(input("Cantidad: "))
            precio = float(input("Precio: "))
            inv.añadir_producto(Producto(id_p, nombre, cant, precio))
        elif opc == "2":
            id_p = input("ID a eliminar: ")
            if inv.eliminar_producto(id_p): print("Eliminado.")
            else: print("ID no encontrado.")
        elif opc == "3":
            inv.mostrar_inventario()
        elif opc == "4":
            break

if __name__ == "__main__":
    menu()

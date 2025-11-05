from entidades import Arbol, Flor, Arbusto
from enums import TipoTronco, Temporada, UsoArbusto

class Vivero:
    def __init__(self):
        self.inventario = []
    
    def agregar_planta(self, planta):
        self.inventario.append(planta)
        print(f" Planta '{planta.nombre}' agregada al inventario")
    
    def buscar_planta(self, nombre):
        for planta in self.inventario:
            if planta.nombre.lower() == nombre.lower():
                return planta
        return None
    
    def mostrar_inventario(self):
        if not self.inventario:
            print(" El inventario está vacío")
            return
        
        print("\n INVENTARIO DEL VIVERO:")
        print("-" * 50)
        for i, planta in enumerate(self.inventario, 1):
            print(f"{i}. {planta}")
            print(f"   Cuidados: {planta.describir_cuidados()}")
            print()

def crear_arbol():
    print("\n Crear nuevo árbol:")
    nombre = input("Nombre: ")
    precio = float(input("Precio: "))
    stock = int(input("Stock: "))
    altura = float(input("Altura (metros): "))
    
    print("Tipo de tronco:")
    for i, tipo in enumerate(TipoTronco, 1):
        print(f"{i}. {tipo.value}")
    opcion = int(input("Seleccione: ")) - 1
    tipo_tronco = list(TipoTronco)[opcion]
    
    return Arbol(nombre, precio, stock, altura, tipo_tronco)

def crear_flor():
    print("\n Crear nueva flor:")
    nombre = input("Nombre: ")
    precio = float(input("Precio: "))
    stock = int(input("Stock: "))
    color_petalos = input("Color de pétalos: ")
    
    print("Temporada de floración:")
    for i, temp in enumerate(Temporada, 1):
        print(f"{i}. {temp.value}")
    opcion = int(input("Seleccione: ")) - 1
    temporada = list(Temporada)[opcion]
    
    return Flor(nombre, precio, stock, color_petalos, temporada)

def crear_arbusto():
    print("\n Crear nuevo arbusto:")
    nombre = input("Nombre: ")
    precio = float(input("Precio: "))
    stock = int(input("Stock: "))
    es_perenne = input("¿Es perenne? (s/n): ").lower() == 's'
    
    print("Uso recomendado:")
    for i, uso in enumerate(UsoArbusto, 1):
        print(f"{i}. {uso.value}")
    opcion = int(input("Seleccione: ")) - 1
    uso_recomendado = list(UsoArbusto)[opcion]
    
    return Arbusto(nombre, precio, stock, es_perenne, uso_recomendado)

def main():
    vivero = Vivero()
    
    # Datos de ejemplo
    vivero.agregar_planta(Arbol("Roble", 150.0, 5, 2.5, TipoTronco.LEÑOSO))
    vivero.agregar_planta(Flor("Rosa", 25.0, 10, "Rojo", Temporada.PRIMAVERA))
    vivero.agregar_planta(Arbusto("Boj", 45.0, 8, True, UsoArbusto.CERCO_VIVO))
    
    while True:
        print("\n SISTEMA DE GESTIÓN DEL VIVERO")
        print("1. Agregar planta")
        print("2. Buscar planta")
        print("3. Mostrar inventario")
        print("4. Salir")
        
        opcion = input("Seleccione una opción: ")
        
        if opcion == "1":
            print("\nTipo de planta:")
            print("1. Árbol")
            print("2. Flor")
            print("3. Arbusto")
            tipo = input("Seleccione: ")
            
            if tipo == "1":
                planta = crear_arbol()
            elif tipo == "2":
                planta = crear_flor()
            elif tipo == "3":
                planta = crear_arbusto()
            else:
                print(" Opción inválida")
                continue
            
            vivero.agregar_planta(planta)
            
        elif opcion == "2":
            nombre = input("Nombre de la planta a buscar: ")
            planta = vivero.buscar_planta(nombre)
            if planta:
                print(f"\n PLANTA ENCONTRADA:")
                print(planta)
                print(f"Cuidados: {planta.describir_cuidados()}")
            else:
                print(" Planta no encontrada")
                
        elif opcion == "3":
            vivero.mostrar_inventario()
            
        elif opcion == "4":
            print(" ¡Hasta luego!")
            break
            
        else:
            print(" Opción inválida")

if __name__ == "__main__":
    main()
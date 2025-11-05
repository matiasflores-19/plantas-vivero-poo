from abc import ABC, abstractmethod
from enums import TipoTronco, Temporada, UsoArbusto

class Planta(ABC):
    def __init__(self, nombre: str, precio: float, stock: int):
        self.nombre = nombre
        self.precio = precio
        self.stock = stock
    
    @abstractmethod
    def describir_cuidados(self):
        pass
    
    def __str__(self):
        return f"{self.nombre} - ${self.precio} - Stock: {self.stock}"

class Arbol(Planta):
    def __init__(self, nombre: str, precio: float, stock: int, altura: float, tipo_tronco: TipoTronco):
        super().__init__(nombre, precio, stock)
        self.altura = altura
        self.tipo_tronco = tipo_tronco
    
    def describir_cuidados(self):
        return "Regar abundantemente una vez por semana y asegurar exposición directa al sol"
    
    def __str__(self):
        return f"🌳 ÁRBOL: {super().__str__()} - Altura: {self.altura}m - Tronco: {self.tipo_tronco.value}"

class Flor(Planta):
    def __init__(self, nombre: str, precio: float, stock: int, color_petalos: str, temporada: Temporada):
        super().__init__(nombre, precio, stock)
        self.color_petalos = color_petalos
        self.temporada = temporada
    
    def describir_cuidados(self):
        return "Mantener el sustrato húmedo y proteger de las heladas"
    
    def __str__(self):
        return f"🌷 FLOR: {super().__str__()} - Color: {self.color_petalos} - Temporada: {self.temporada.value}"

class Arbusto(Planta):
    def __init__(self, nombre: str, precio: float, stock: int, es_perenne: bool, uso_recomendado: UsoArbusto):
        super().__init__(nombre, precio, stock)
        self.es_perenne = es_perenne
        self.uso_recomendado = uso_recomendado
    
    def describir_cuidados(self):
        return "Podar al final del invierno y regar moderadamente"
    
    def __str__(self):
        perenne = "Perenne" if self.es_perenne else "No perenne"
        return f"🌿 ARBUSTO: {super().__str__()} - {perenne} - Uso: {self.uso_recomendado.value}"
from enum import Enum

class TipoTronco(Enum):
    LEÑOSO = "leñoso"
    DELGADO = "delgado"
    GRUESO = "grueso"

class Temporada(Enum):
    PRIMAVERA = "primavera"
    VERANO = "verano"
    OTOÑO = "otoño"
    INVIERNO = "invierno"

class UsoArbusto(Enum):
    CERCO_VIVO = "cerco vivo"
    DECORATIVO = "decorativo"
    ORNAMENTAL = "ornamental"
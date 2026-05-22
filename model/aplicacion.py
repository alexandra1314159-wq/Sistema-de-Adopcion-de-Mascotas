class AplicacionMascotas:

    def __init__(self,id_aplicacion: str, id_mascota: str, tipo: str,nombre_producto: str, fecha_aplicacion: str, fecha_proxima: str, observaciones: str):

        self.id_aplicacion = id_aplicacion
        self.id_mascota = id_mascota
        self.tipo = tipo
        self.nombre_producto = nombre_producto
        self.fecha_aplicacion = fecha_aplicacion
        self.fecha_proxima = fecha_proxima
        self.observaciones = observaciones

    def to_dict(self):
        return {
            "id_aplicacion": self.id_aplicacion,
            "id_mascota": self.id_mascota,
            "tipo": self.tipo,
            "nombre_producto": self.nombre_producto,
            "fecha_aplicacion": self.fecha_aplicacion,
            "fecha_proxima": self.fecha_proxima,
            "observaciones": self.observaciones
        }

    @classmethod
    def from_dict(cls, data: dict):
        return cls(
            data["id_aplicacion"],
            data["id_mascota"],
            data["tipo"],
            data["nombre_producto"],
            data["fecha_aplicacion"],
            data["fecha_proxima"],
            data["observaciones"]
        )

    def __str__(self):

        return (
            f"ID Aplicación: {self.id_aplicacion}\n"
            f"ID Mascota: {self.id_mascota}\n"
            f"Tipo: {self.tipo}\n"
            f"Producto: {self.nombre_producto}\n"
            f"Fecha Aplicación: {self.fecha_aplicacion}\n"
            f"Próxima Fecha: {self.fecha_proxima}\n"
            f"Observaciones: {self.observaciones}"
        )
from modelos.vehiculo import Vehiculo


class GarajeServicio:
    def __init__(self):
        self.vehiculos = []

    def agregar_vehiculo(self, placa, marca, propietario):
        # Validar si la placa ya existe
        for vehiculo in self.vehiculos:
            if vehiculo.placa.lower() == placa.lower():
                return False

        nuevo_vehiculo = Vehiculo(placa, marca, propietario)
        self.vehiculos.append(nuevo_vehiculo)
        return True

    def obtener_vehiculos(self):
        return self.vehiculos

    def eliminar_vehiculo(self, placa):
        for vehiculo in self.vehiculos:
            if vehiculo.placa.lower() == placa.lower():
                self.vehiculos.remove(vehiculo)
                return True
        return False
class CentroDeportivo:
    def __init__(self, tarifas):
        self.__instalaciones = []
        self.__socios = []
        self.__tarifas = tarifas

    def agregarInstalacion(self, instalacion):
        self.__instalaciones.append(instalacion)

    def agregarSocio(self, socio):
        self.__socios.append(socio)

    def crearReserva(self, socio, instalacion, fecha, horario):
        if instalacion.estaDisponible(fecha, horario):
            precio = self.__tarifas[instalacion.getTipo()]
            reserva = Reserva(fecha, horario, socio, instalacion, precio)
            instalacion.agregarReserva(reserva)
            socio.agregarReserva(reserva)
            return reserva
        return None

class Instalacion:
    def __init__(self, idInstalacion, capacidadMax, superficie):
        self.__idInstalacion = idInstalacion
        self.__capacidadMax = capacidadMax
        self.__superficie = superficie
        self.__reservas = []

    def getIdInstalacion(self):
        return self.__idInstalacion

    def getCapacidadMax(self):
        return self.__capacidadMax

    def getSuperficie(self):
        return self.__superficie

    def agregarReserva(self, reserva):
        self.__reservas.append(reserva)

    def getTipo(self):
        return "Instalacion"

    def estaDisponible(self, fecha, horario):
        for reserva in self.__reservas:
            if reserva.getFecha() == fecha and reserva.getHorario() == horario:
                return False
        return True

    def mostrarHistorialReservas(self):
        if not self.__reservas:
            print("No hay reservas registradas para esta instalación.")

        print(f"Historial de reservas de la instalación {self.__idInstalacion}:")
        for reserva in self.__reservas:
            print(
                f"- Fecha: {reserva.getFecha()} | "
                f"- Horario: {reserva.getHorario()} | "
                f"- Socio: {reserva.getSocio().getNombreCompleto()} | "
                f"- Precio: ${reserva.getPrecio()}")

class Cancha(Instalacion):
    def __init__(self, idInstalacion, capacidadMax, superficie, tipoDeportes, sonTechadas):
        super().__init__(idInstalacion, capacidadMax, superficie)
        self.__tipoDeportes = tipoDeportes
        self.__sonTechadas = sonTechadas

    def getTipoDeportes(self):
        return self.__tipoDeportes

    def getSonTechadas(self):
        return self.__sonTechadas

    def getTipo(self):
        return "Cancha"

class Sala(Instalacion):
    def __init__(self, idInstalacion, capacidadMax, superficie, tipoActividad, equipDisponible):
        super().__init__(idInstalacion, capacidadMax, superficie)
        self.__tipoActividad = tipoActividad
        self.__equipDisponible = equipDisponible

    def getTipoActividad(self):
        return self.__tipoActividad

    def getEquipDisponible(self):
        return self.__equipDisponible

    def getTipo(self):
        return "Sala"

class Socio:
    def __init__(self, nombreCompleto, dni, telefono):
        self.__nombreCompleto = nombreCompleto
        self.__dni = dni
        self.__telefono = telefono
        self.__reservas = []

    def getNombreCompleto(self):
        return self.__nombreCompleto

    def getDni(self):
        return self.__dni

    def getTelefono(self):
        return self.__telefono

    def agregarReserva(self, reserva):
        self.__reservas.append(reserva)

class Reserva:
    def __init__(self, fecha, horario, socio, instalacion, precio):
        self.__fecha = fecha
        self.__horario = horario
        self.__socio = socio
        self.__instalacion = instalacion
        self.__precio = precio

    def getFecha(self):
        return self.__fecha

    def getHorario(self):
        return self.__horario

    def getSocio(self):
        return self.__socio

    def getInstalacion(self):
        return self.__instalacion

    def getPrecio(self):
        return self.__precio

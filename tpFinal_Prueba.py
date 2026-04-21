from tpFinal import *

centro = CentroDeportivo(tarifas={"Cancha": 5000, "Sala": 3000})

cancha1 = Cancha(
        idInstalacion="1C",
        capacidadMax=10,
        superficie=500,
        tipoDeportes="Futbol",
        sonTechadas=True)

sala1 = Sala(
        idInstalacion="1S",
        capacidadMax=15,
        superficie=50,
        tipoActividad="Pilates",
        equipDisponible=True)

centro.agregarInstalacion(cancha1)
centro.agregarInstalacion(sala1)

socio1 = Socio("Tomas Fernandez", 44345678, "3435123456")
socio2 = Socio("Juan Pedro", 37654321, "3436987456")

centro.agregarSocio(socio1)
centro.agregarSocio(socio2)


# -- Creo una reserva de CANCHA --
reserva1 = centro.crearReserva(
    socio=socio1,
    instalacion=cancha1,
    fecha="2025-12-02",
    horario="18:00")

if reserva1:
    print("Reserva creada con exito")
else:
    print("No se pudo crear la reserva")


# -- Creo otra reserva de CANCHA --
reserva2 = centro.crearReserva(
    socio=socio2,
    instalacion=cancha1,
    fecha="2025-11-20",
    horario="19:00")

if reserva2:
    print("Reserva creada con exito")
else:
    print("No se pudo crear la reserva")

cancha1.mostrarHistorialReservas()

# -- Creo una reserva de SALA --
reserva3 = centro.crearReserva(
    socio=socio1,
    instalacion=sala1,
    fecha="2025-12-12",
    horario="18:00")

if reserva3:
    print("Reserva creada con exito")
else:
    print("No se pudo crear la reserva")
sala1.mostrarHistorialReservas()

# Intento reservar en el MISMO horario (debe fallar)
reserva3 = centro.crearReserva(
    socio=socio2,
    instalacion=cancha1,
    fecha="2025-12-02",
    horario="18:00")

if reserva3:
    print("Reserva creada con exito")
else:
    print("Horario no disponible")

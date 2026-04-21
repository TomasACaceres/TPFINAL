from tpFinal import *

centro1 = CentroDeportivo(tarifas=4000)
socio1 = Socio("Carlos", 31234566, 23123456)
cancha1 = Cancha("1C", 10, 70, "Futbol", False)

centro1.agregarInstalacion(cancha1)

centro1.agregarSocio(socio1)

reserva1 = Reserva(fecha= "18/12/2025", horario= "18:00", socio= socio1, instalacion= cancha1, precio=4000)

print(reserva1)


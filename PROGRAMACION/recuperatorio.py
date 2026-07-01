def agregar_turno(lista):
    paciente = input("Ingrese nombre del paciente: ")
    hora = int(input("Ingrese la hora: "))
lista_turnos = [{"paciente": "Carlos", "hora": "16:00"}, {"paciente": "Ana", "hora": "16:00"}]



    






agenda = [
    {"paciente": "Carlos", "hora": "16:00"},
    {"paciente": "Ana", "hora": "16:00"}
]

while True:
    opc: input("que desea hacer?- Mostrar turnos - Angregar turnos")
    if opc.isdigit() and int(opc == 1):
        mostrar_turnos(angenda)
    if opc.isdigit() and int(opc) == 2:
        agregar_turno(agenda)
class puestodtrabajo:
    def __init__(self, codigo=0,descripcion="", areaSolicitante="", plazasRequeridad=0, sueldo=0.0):
        self.codigo=codigo
        self.descripcion=descripcion
        self.areaSolicitante=areaSolicitante
        self.plazasRequeridad=plazasRequeridad
        self.sueldo=sueldo
    def __str__(self):
        return (f"{self.codigo} - {self.descripcion} - {self.areaSolicitante} - {self.plazasRequeridad} - {self.sueldo})")
def buscaPuesto(lst, puest) ->bool:
    for p in lst:
        if p.codigo ==puest.codigo and  p.descripcion ==puest.descripcion and p.areaSolicitante==puest.areaSolicitante:
            return True
    return False
def ordburbuja(lst):
    n = len(lst)
    for pasada in range(n-1):
        for izqpar in range(n - 1 - pasada):
            derpar = izqpar + 1
            if lst[izqpar].sueldo > lst[derpar].sueldo:
                lst[izqpar], lst[derpar] = lst[derpar], lst[izqpar]

lista=[]
while True:
    opc= int(input("1. Agregar\n2. Mostrar\n3. BorrarPuesto\n4. BuscarSueldo\n5. Puesto a Contratar\n6. Salir"))
    if opc==1:
        codigo = 0
        while codigo <= 0:
            codigo = int(input("Ingrese el codigo (mayor a 0): "))
        descripcion = ""
        while len(descripcion) < 3:
            descripcion = input("Ingrese la descripcion (mínimo 3 letras): ")
        areaSolicitante = ""
        while len(areaSolicitante) < 3:
            areaSolicitante = input("Ingresa el area (mínimo 3 letras): ")
        plazasRequeridad = 0
        while plazasRequeridad <= 0:
            plazasRequeridad = int(input("Ingrese las plazas requeridas (mayor a 0): "))
        sueldo = 0.0
        while sueldo <= 0:
            sueldo = float(input("Ingrese sueldo (mayor a 0): "))
        nuevoPuesto = puestodtrabajo(codigo, descripcion, areaSolicitante, plazasRequeridad, sueldo)
        # validar que no existe
        if not buscaPuesto(lista, nuevoPuesto):
            lista.append(nuevoPuesto)
    elif opc==2:
        for p in lista:
            print(p)
    elif opc==3:
        pass
    elif opc==4:
        #ordenar por seleccion
        ordburbuja(lista)
        elisueldo=int(input("ingrese sueldo a eliminar: "))
        #elimina lineal
        for idx, q in enumerate(lista):
            if q.sueldo==elisueldo:
                del lista[idx]
    elif opc==6:
        break

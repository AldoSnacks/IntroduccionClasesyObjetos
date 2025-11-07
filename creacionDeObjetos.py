# definicion de una clase
class Persona:

    def inicializar_persona(self, nombre, apellido):
        self.nombre = nombre
        self.apellido = apellido

    def mostrar_persona(self):
        print(f'''Persona:
            nombre: {self.nombre}
            apellido: {self.apellido}''')
        
# creacion de un objeto
persona1 = Persona() #crea un objeto vacio en memoria
persona1.inicializar_persona("Juan", "Perez")
persona1.mostrar_persona()
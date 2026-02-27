class Persona:
    nombre=" "
    edad=0
    altura=0
    genero=""

    def __init__(self, nombre, edad, altura, genero):
        self.nombre=nombre
        self.edad=edad
        self.altura=altura
        self.genero=genero
        

    def caminar(self):
        return f" hola soy {self.nombre} Estoy caminando, mi edad es  {self.edad} mi altura es {self.altura}  y soy {self.genero} "

persona1= Persona("Junior", 24,1.70,"Masculino")

#imprime los atributos del objeto personal
print(persona1.nombre)
print(persona1.edad)
print(persona1.altura)
print(persona1.genero)

print(persona1.caminar())
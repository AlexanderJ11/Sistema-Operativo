import os      # Módulo para interactuar con el sistema operativo (carpetas, rutas, archivos)
import stat    # Módulo para trabajar con permisos de archivos

# 1. Crear una carpeta
carpeta = "carpeta_creada"  # Nombre de la carpeta que se va a crear

# Verifica si la carpeta ya existe
if not os.path.exists(carpeta):
    os.mkdir(carpeta)  # Crea la carpeta
    print("Carpeta creada:", carpeta)
else:
    print("La carpeta ya existe:", carpeta)

# 2. Crear un archivo dentro de la carpeta
# Une la ruta de la carpeta con el nombre del archivo
ruta_archivo = os.path.join(carpeta, "archivo.txt")

# Abre el archivo en modo escritura ("w")
# Si no existe, lo crea; si existe, lo sobrescribe
with open(ruta_archivo, "w") as archivo:
    print("Archivo creado:", ruta_archivo)

    # 3. Escribir información en el archivo
    archivo.write("Hola, este es un archivo de prueba.\n")  # Escribe una línea
    archivo.write("Simulacion de sistema de gestion de archivos.\n")
    archivo.write("Este grupo es de Jordi Abendano, Mayra Aguilar, Abigail Cevallos, Adrian Encalada.")
    print(" Información escrita en el archivo")

# 4. Leer el contenido del archivo
# Abre el archivo en modo lectura ("r")
with open(ruta_archivo, "r") as archivo:
    contenido = archivo.read()  # Lee todo el contenido del archivo
    print("\n Contenido del archivo:")
    print(contenido)  # Muestra el contenido en pantalla

# 5. Cambiar permisos del archivo (solo lectura)
# stat.S_IREAD establece el archivo como solo lectura
os.chmod(ruta_archivo, stat.S_IREAD)
print("\n Permisos cambiados a solo lectura")

# Verificar permisos actuales
# os.stat obtiene información del archivo
# st_mode contiene los permisos
# oct() convierte a formato octal (ej: 444)
permisos = oct(os.stat(ruta_archivo).st_mode)[-3:]
print(" Permisos actuales del archivo:", permisos)

# Mensaje final indicando que todo el proceso terminó
print("\n Proceso completado correctamente")
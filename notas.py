def leer_notas(ruta):
   notas = {}
   avisos = []

   try:
       with open(ruta, "r", encoding="utf-8") as archivo:
           for num_linea, linea in enumerate(archivo, start=1):
               linea_limpia = linea.strip()
               if not linea_limpia:
                   continue

               partes = linea_limpia.split(",")
               nombre = partes[0].strip()
               if not nombre:
                   avisos.append(f"Línea {num_linea}: falta el nombre del alumno, se saltea.")
                   continue

               if len(partes) == 1 or (len(partes) == 2 and partes[1].strip() == ""):
                   notas[nombre] = []
                   continue

               try:
                   notas[nombre] = [float(n.strip()) for n in partes[1:]]
               except ValueError:
                   avisos.append(f"Línea {num_linea} ({nombre}): nota inválida, se saltea la línea.")
   except FileNotFoundError:
       avisos.append(f"No se encontró el archivo '{ruta}'.")

   return notas, avisos

def promedio(valores):
   if not valores:
       raise ValueError("La lista de notas está vacía.")
   return sum(valores) / len(valores)

def estado(prom):
   if prom >= 8:
       return "Promociona"
   if prom >= 6:
       return "Aprueba"
   return "Recupera"

def guardar_resumen(notas, ruta):
   avisos = []
   with open(ruta, "w", encoding="utf-8") as archivo:
       for nombre, valores in notas.items():
           try:
               prom = promedio(valores)
               condicion = estado(prom)
               archivo.write(f"{nombre}: {round(prom, 2)} ({condicion})\n")
           except ValueError:
               avisos.append(f"El alumno '{nombre}' no tiene notas.")
               archivo.write(f"{nombre}: sin notas\n")
   return avisos

def estadisticas(notas):
   mejor_prom = None
   mejor_alumno = None
   conteo = {
       "Promociona": 0,
       "Aprueba": 0,
       "Recupera": 0,
       "sin notas": 0,
   }

   for nombre, valores in notas.items():
       try:
           prom = promedio(valores)
           condicion = estado(prom)
           conteo[condicion] += 1
           if mejor_prom is None or prom > mejor_prom:
               mejor_prom = prom
               mejor_alumno = nombre
       except ValueError:
           conteo["sin notas"] += 1

   return {
       "mejor_alumno": mejor_alumno,
       "mejor_promedio": round(mejor_prom, 2) if mejor_prom is not None else None,
       "conteo": conteo,
   }
class Alumno:
   def __init__(self, nombre, notas=None):
       self.nombre = nombre
       self.notas = list(notas) if notas is not None else []

   def promedio(self):
       return promedio(self.notas)

   def estado(self):
       return estado(self.promedio())


def guardar_resumen_alumnos(alumnos, ruta):
   avisos = []
   with open(ruta, "w", encoding="utf-8") as archivo:
       for alumno in alumnos:
           try:
               prom = alumno.promedio()
               condicion = alumno.estado()
               archivo.write(f"{alumno.nombre}: {round(prom, 2)} ({condicion})\n")
           except ValueError:
               avisos.append(f"El alumno '{alumno.nombre}' no tiene notas.")
               archivo.write(f"{alumno.nombre}: sin notas\n")
   return avisos
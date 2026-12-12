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
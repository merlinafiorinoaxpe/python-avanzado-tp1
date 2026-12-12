import os
import notas

RUTA_NOTAS = "notas.txt"
RUTA_RESUMEN = "resumen.txt"


def _necesita_salto_inicial(ruta):
    if not os.path.exists(ruta) or os.path.getsize(ruta) == 0:
        return False
    with open(ruta, "rb") as archivo:
        archivo.seek(-1, os.SEEK_END)
        return archivo.read(1) != b"\n"


def agregar_alumno(ruta_notas=RUTA_NOTAS):
    nombre = input("Nombre del alumno: ").strip()
    if not nombre:
        print("Error: el nombre no puede estar vacío.")
        return

    entrada = input("Notas separadas por coma (vacío si no tiene): ").strip()
    notas_limpias = []

    if entrada:
        try:
            for item in entrada.split(","):
                valor = float(item.strip())
                if not (0 <= valor <= 10):
                    raise ValueError("Nota fuera de rango.")
                notas_limpias.append(str(valor))
        except ValueError:
            print("Error: ingresa notas numéricas válidas entre 0 y 10.")
            return

    linea = nombre if not notas_limpias else f"{nombre},{','.join(notas_limpias)}"
    prefijo = "\n" if _necesita_salto_inicial(ruta_notas) else ""

    with open(ruta_notas, "a", encoding="utf-8") as archivo:
        archivo.write(prefijo + linea + "\n")

    print(f"Alumno '{nombre}' agregado a '{ruta_notas}'.")


def ver_resumen_y_estadisticas():
    datos, avisos_lectura = notas.leer_notas(RUTA_NOTAS)
    for aviso in avisos_lectura:
        print(f"Aviso: {aviso}")

    if not datos:
        print("No hay datos válidos para generar el resumen.")
        return

    avisos_resumen = notas.guardar_resumen(datos, RUTA_RESUMEN)
    for aviso in avisos_resumen:
        print(f"Aviso: {aviso}")

    stats = notas.estadisticas(datos)
    print(f"\nResumen guardado en '{RUTA_RESUMEN}'.")
    if stats["mejor_alumno"] is not None:
        print(f"Mejor promedio: {stats['mejor_alumno']} con {stats['mejor_promedio']}")
    else:
        print("Mejor promedio: sin datos")

    conteo = stats["conteo"]
    print(
        f"Promociona: {conteo['Promociona']}, "
        f"Aprueba: {conteo['Aprueba']}, "
        f"Recupera: {conteo['Recupera']}, "
        f"sin notas: {conteo['sin notas']}"
    )


def main():
    while True:
        print("\n1) Ver el resumen")
        print("2) Agregar un alumno")
        print("3) Salir")
        opcion = input("Elige una opción: ").strip()

        if opcion == "1":
            ver_resumen_y_estadisticas()
        elif opcion == "2":
            agregar_alumno()
        elif opcion == "3":
            print("Saliendo...")
            break
        else:
            print("Opción inválida.")


if __name__ == "__main__":
    main()
import sys
from deep_translator import GoogleTranslator

def barra_de_carga(procesadas, total, ancho=40):
    porcentaje = procesadas / total
    completado = int(ancho * porcentaje)
    barra = "#" * completado + "-" * (ancho - completado)
    sys.stdout.write(f"\r[{barra}] {procesadas}/{total} líneas ({porcentaje*100:.1f}%)")
    sys.stdout.flush()

# Script principal
with open("lang/en.txt", "r", encoding="utf-8") as f_in:
    lineas = f_in.readlines()

total = len(lineas)
procesadas = 0

with open("lang/es.txt", "w", encoding="utf-8") as f_out:
    buffer = []
    for linea in lineas:
        linea = linea.rstrip()

        # Ignorar comentarios y líneas vacías
        if not linea or linea.startswith("#"):
            f_out.write(linea + "\n")
            procesadas += 1
            barra_de_carga(procesadas, total)
            continue

        buffer.append(linea)

        # Procesar bloque cuando termina en '#'
        if linea.endswith("#"):
            bloque = " ".join(buffer)
            partes = bloque.split(maxsplit=1)
            if len(partes) == 2:
                id_col = partes[0]
                texto = partes[1].rstrip("#").strip()
                traducido = GoogleTranslator(source="en", target="es").translate(texto)
                nueva_linea = f"{id_col} {traducido} #"
                f_out.write(nueva_linea + "\n")
            else:
                f_out.write(bloque + "\n")
            buffer = []

        procesadas += 1
        barra_de_carga(procesadas, total)

print("\nTraducción completada.")

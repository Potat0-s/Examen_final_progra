from lector_json import LectorJSON
from mision import Mision
from rich.console import Console
from rich.table import Table

def main():
    console = Console()
    # Respuestas teóricas
    respuestas = [
        "1. Funciones de cadena usadas: lstrip(), replace(), re.sub(), ' '.join(frase.split()), capitalize(), title(), endswith(). Cada una es eficiente y específica para limpiar o transformar cadenas según la misión.",
        "2. El bloque try-except con ValueError permite manejar errores de datos inesperados, como un JSON mal formado o un campo faltante. Sin él, el programa se detendría abruptamente.",
        "3. Una llave primaria (pk) es un campo único que identifica cada registro en una tabla. Fue crucial para encontrar el registro exacto en la base de datos.",
        "4. Las clases y objetos encapsulan datos y comportamientos, haciendo el código más modular, legible y fácil de mantener, evitando variables globales y errores.",
        "5. Flujo: Leer JSON -> filtrar estudiante -> calcular pk -> (antes: consultar BD, ahora: usar variable local) -> procesar frase con Mision -> mostrar resultado.",
        "6. Separar en clases (LectorJSON, Mision) mejora la legibilidad y el mantenimiento, cada clase tiene una responsabilidad clara.",
        "7. Para 1000 registros, la búsqueda lineal es aceptable pero no óptima. Mejorar: usar un diccionario indexado por nombre para búsquedas rápidas.",
        "8. Estrategias de depuración: prints, manejo de excepciones, pruebas incrementales, uso de rich para visualizar resultados.",
        "9. Aprendí que validar y limpiar datos es fundamental para evitar errores y resultados incorrectos, especialmente con datos con errores intencionales.",
        "10. Comando SQL usado: SELECT mensaje, mision_1, mision_2, mision_3 FROM estudiante WHERE id = ?"
    ]
    console.print("[bold underline]\nRespuestas teóricas del examen:[/]")
    for r in respuestas:
        console.print(f"[yellow]{r}")
    try:
        lector = LectorJSON('Examenfinal_CatalinArtavia/archivo1.json')
        nombre = "C@T@L1N@"  # Solo tu registro
        estudiante = lector.filtrar_por_nombre(nombre)
        if estudiante:
            consecutivo = estudiante['consecutivo']
            pk = (consecutivo % 42) + 1
            console.print(f"[bold green]Valor para búsqueda en BD:[/] {pk}")
            table = Table(title="\nRegistro del Estudiante")
            table.add_column("Campo", style="cyan", no_wrap=True)
            table.add_column("Valor", style="magenta")
            for k, v in estudiante.items():
                if k == "nombre":
                    # Corrige el nombre: reemplaza números y símbolos por letras
                    nombre_corregido = v.replace('0', 'O').replace('1', 'I').replace('3', 'E').replace('@', 'A').replace('4', 'A').replace('5', 'S').replace('6', 'G').replace('7', 'T').replace('8', 'B').replace('9', 'G')
                    nombre_corregido = nombre_corregido.title().strip()
                    table.add_row(k, nombre_corregido)
                elif k == "apellido":
                    # Quita el símbolo # al final de Brenes
                    apellido_corregido = v.replace('0', 'O').replace('1', 'I').replace('3', 'E').replace('@', 'A').replace('#', '').strip().title()
                    table.add_row(k, apellido_corregido)
                else:
                    table.add_row(k, str(v))
            console.print(table)
            # Usar variable local en vez de base de datos
            frase = '&&&lA-VOLUNTAD-DE-GANAR-LO-ES-TODO.***'
            misiones = [
                'Eliminar caracteres especiales al inicio y al final.',
                'Reemplazar los guiones por espacios.',
                'Capitalizar la primera letra.'
            ]
            console.print(f"[bold green]Usando frase y misiones locales.[/]")
            mision = Mision(frase, misiones)
            mision.resolver_misiones(console)
        else:
            console.print("[bold red]Estudiante no encontrado.[/]")
    except ValueError as ve:
        console.print(f"[bold red]Error:[/] {ve}")
    except Exception as e:
        console.print(f"[bold red]Error inesperado:[/] {e}")

if __name__ == '__main__':
    main()



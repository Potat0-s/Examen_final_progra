class Mision:
    def __init__(self, frase, misiones):
        self.__frase = frase
        self.__misiones = misiones
        self.__funciones_usadas = []

    def resolver_misiones(self, console=None):
        frase = self.__frase
        funciones = []
        for idx, mision in enumerate(self.__misiones):
            if 'espacios al inicio' in mision:
                frase = frase.lstrip()
                funciones.append('lstrip')
            if 'guiones por espacios' in mision:
                frase = frase.replace('-', ' ')
                funciones.append('replace')
            if 'caracteres especiales al final' in mision:
                import re
                frase = re.sub(r'[^\w\s.,áéíóúÁÉÍÓÚñÑ]+$', '', frase)
                funciones.append('re.sub')
            if 'caracteres especiales al inicio y al final' in mision:
                import re
                frase = re.sub(r'^[^\w\s.,áéíóúÁÉÍÓÚñÑ]+|[^\w\s.,áéíóúÁÉÍÓÚñÑ]+$', '', frase)
                funciones.append('re.sub')
            if 'capitalizar la primera letra' in mision:
                frase = frase.capitalize()
                funciones.append('capitalize')
            if 'normalizar espacios dobles' in mision:
                frase = ' '.join(frase.split())
                funciones.append('split/join')
            if 'corregir la capitalización del título' in mision:
                frase = frase.title()
                funciones.append('title')
            if 'verificar el punto final' in mision:
                if not frase.endswith('.'):
                    frase += '.'
                funciones.append('endswith')
        if console:
            console.print(f"[bold blue]Frase corregida:[/] {frase}")
        else:
            print(f"Frase corregida: {frase}")
            
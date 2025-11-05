import re


def read_readme():
    with open("Entregable/readme.md", "r", encoding="utf-8") as file:
        content = file.read()
    return content


def extraer_titulos(readme):
    # Busca todas las líneas que comienzan con uno o más '#' seguidos del título
    titulos = re.findall(r"^# (.+)", readme, re.MULTILINE)
    return [t.strip() for t in titulos]

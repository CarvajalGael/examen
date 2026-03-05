import flet as ft

def main(page: ft.Page):
    page.title = "Examen Fina"

    titulo = ft.Text(
        value="Registro de Participantes",
        size=30,
        weight=ft.FontWeight.BOLD,
    )

    nombre = ft.TextField(
        label="Nombre del participante",
    )

    correo = ft.TextField(
        label="Añada su correo",
    )
    
    page.add(
        ft.DropdownM2(
            label="Taller de interés",
            hint_text="Taller de interés",
            autofocus=True,
            color=ft.Colors.BLACK,
            options=[
                ft.dropdownm2.Option("Python para Principiantes"),
                ft.dropdownm2.Option("Flet Intermedio"),
                ft.dropdownm2.Option("Análisis de Datos con Pandas"),
            ],
        )
    )
    
    requerimientos = ft.Checkbox(
        label="¿Requiere computadora portátil?",
        value=False
    )

    experiencia = ft.Slider(
        min=1,
        max=5,
        divisions=4,
        label="{value} nivel",
        value=1
    )

    page.add(
        titulo,
        nombre,
        correo,
        requerimientos,
        experiencia
    )

ft.app(target=main)
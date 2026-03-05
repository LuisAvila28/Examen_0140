import flet as ft

def main(page: ft.Page):
    page.title = "Registro de Participantes"
    page.padding = 20

    titulo = ft.Text(
        "Registro de Participantes",
        size=30,
        weight=ft.FontWeight.BOLD,
        text_align=ft.TextAlign.CENTER
    )

    nombre = ft.TextField(label="Nombre completo")
    correo = ft.TextField(label="Correo electroico")

    taller = ft.Dropdown(
        label="Taller de interes",
        options=[
            ft.dropdown.Option("Python para Principiantes"),
            ft.dropdown.Option("Flet Intermedio"),
            ft.dropdown.Option("Anaisis de Datos con Pandas"),
        ]
    )

    texto_pago = ft.Text("Modalidad de pago:")

    pago = ft.RadioGroup(
        value="Pago completo",
        content=ft.Row([
            ft.Radio(value="Pago completo", label="Pago completo"),
            ft.Radio(value="Pago por cuotas", label="Pago por cuotas"),
        ])
    )

    portatil = ft.Checkbox(
        label="Requiere computadora portatil",
        value=False
    )

    nivel_texto = ft.Text("Nivel: 1")

    slider = ft.Slider(
        min=1,
        max=5,
        divisions=4,
        value=1,
        on_change=lambda e: nivel_texto.update(f"Nivel: {int(e.control.value)}")
    )

    resumen = ft.Text("", size=16, color=ft.colors.BLUE_900)

    def mostrar_resumen(e):
        resumen.value = (
            "FICHA DEL PARTICIPANTE\n\n"
            f"Nombre: {nombre.value}\n\n"
            f"Email: {correo.value}\n\n"
            f"Taller: {taller.value}\n\n"
            f"Pago: {pago.value}\n\n"
            f"Requiere Portátil: {'Sí' if portatil.value else 'No'}\n\n"
            f"Nivel de Experiencia: {int(slider.value)}\n\n"
            "Gracias por su registro"
        )
        resumen.update()

    boton = ft.ElevatedButton(
        "Mostrar Ficha del Participante",
        bgcolor=ft.colors.GREEN_400,
        on_click=mostrar_resumen
    )

    contenido = ft.Column(
        [
            titulo,
            nombre,
            correo,
            taller,
            texto_pago,
            pago,
            portatil,
            nivel_texto,
            slider,
            ft.Row([boton], alignment=ft.MainAxisAlignment.CENTER),
            resumen
        ],
        spacing=15
    )

    page.add(contenido)
ft.app(target=main)
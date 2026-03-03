import flet as ft
from datetime import datetime

def main(page: ft.Page):
    page.title = "Formulario de Registro de Eventos"
    page.padding = 20
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER


    titulo = ft.Text(
        value="Registro de Evento",
        size=30,
        weight=ft.FontWeight.BOLD
    )


    nombre_evento = ft.TextField(
        label="Nombre del evento",
        hint_text="Ingrese el nombre del evento",
        width=400
    )

    tipo_evento = ft.Dropdown(
        label="Tipo de evento",
        options=[
            ft.dropdown.Option("Conferencia"),
            ft.dropdown.Option("Taller"),
            ft.dropdown.Option("Reunión"),
        ],
        value="Conferencia",
        width=400
    )

    modalidad = ft.RadioGroup(
        content=ft.Row([
            ft.Radio(value="Presencial", label="Presencial"),
            ft.Radio(value="Virtual", label="Virtual"),
        ]),
        value="Presencial"
    )

    inscripcion = ft.Checkbox(
        label="¿Requiere inscripción previa?",
        value=False
    )

    duracion = ft.Slider(
        min=1,
        max=8,
        divisions=7,
        label="{value} horas",
        value=1,
        width=400
    )


    fecha_texto = ft.Text("Fecha del evento: No seleccionada")

    def cambiar_fecha(e):
        if e.control.value:
            fecha = e.control.value  
            fecha_texto.value = f"Fecha del evento: {fecha.strftime('%d/%m/%Y')}"
            page.update()

    date_picker = ft.DatePicker(
        on_change=cambiar_fecha
    )

    page.overlay.append(date_picker)

    def abrir_date_picker(e):
        date_picker.open = True
        page.update()

    boton_fecha = ft.ElevatedButton(
        content=ft.Text("Seleccionar fecha"),
        on_click=abrir_date_picker
    )


    mensaje_error = ft.Text(
        value="",
        color=ft.Colors.RED
    )

    resumen = ft.Text(
        value="",
        size=16,
        weight=ft.FontWeight.BOLD,
        color=ft.Colors.BLUE
    )

    def mostrar_resumen(e):
        if nombre_evento.value.strip() == "":
            mensaje_error.value = "⚠ El nombre del evento no puede estar vacío."
            resumen.value = ""
        else:
            mensaje_error.value = ""
            resumen.value = (
                f"Evento: {nombre_evento.value}\n"
                f"Tipo: {tipo_evento.value}\n"
                f"Modalidad: {modalidad.value}\n"
                f"Inscripción previa: {'Sí' if inscripcion.value else 'No'}\n"
                f"Duración: {int(duracion.value)} horas\n"
                f"{fecha_texto.value}"
            )
        page.update()

    boton_resumen = ft.ElevatedButton(
        content=ft.Text("Mostrar resumen"),
        on_click=mostrar_resumen,
        bgcolor=ft.Colors.BLUE,
        color=ft.Colors.WHITE
    )


    page.add(
        ft.Column(
            [
                titulo,
                nombre_evento,
                tipo_evento,
                ft.Text("Modalidad:"),
                modalidad,
                inscripcion,
                ft.Text("Duración estimada (horas):"),
                duracion,
                ft.Row([boton_fecha, fecha_texto]),
                boton_resumen,
                mensaje_error,
                ft.Divider(),
                resumen,
            ],
            spacing=15,
            width=450
        )
    )

ft.app(target=main)

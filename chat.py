from dataclasses import dataclass
import flet as ft
from datetime import datetime


@dataclass
class Message:
    user: str
    text: str
    message_type: str
    timestamp: str = ""


def main(page: ft.Page):
    # Configuración de la página
    page.title = "Chat en Tiempo Real"
    page.padding = 0
    page.bgcolor = "#E5DDD5"
    
    # Contenedor de mensajes - CORRECCIÓN AQUÍ
    chat = ft.Column(
        spacing=10,
        scroll=ft.ScrollMode.ALWAYS,
        auto_scroll=True,
    )
    
    # Contenedor scrolleable para el chat
    chat_container = ft.Container(
        content=chat,
        bgcolor="#E5DDD5",
        padding=10,
        expand=True,  # Esto es clave
    )
    
    new_message = ft.TextField(
        hint_text="Escribe un mensaje...",
        border_color="#4D2A32",
        expand=True,
        shift_enter=True,
        min_lines=1,
        max_lines=5,
        filled=True,
        bgcolor="white",
    )

    def on_message(message: Message):
        print(f"Mensaje recibido: {message.user} - {message.text}")  # Debug
        
        if message.message_type == "chat_message":
            # Determinar si el mensaje es del usuario actual
            current_user = page.session.store.get("user_name")
            is_me = message.user == current_user
            
            # Crear burbuja de mensaje
            message_bubble = ft.Container(
                content=ft.Column([
                    ft.Text(
                        message.user,
                        size=13,
                        weight=ft.FontWeight.BOLD,
                        color="#025144" if not is_me else "#FFFFFF",
                    ),
                    ft.Text(
                        message.text,
                        size=15,
                        weight=ft.FontWeight.W_500,
                        color="#000000" if not is_me else "#FFFFFF",
                    ),
                    ft.Text(
                        message.timestamp,
                        size=11,
                        color="#666666" if not is_me else "#E0E0E0",
                        text_align=ft.TextAlign.RIGHT,
                    ),
                ], spacing=5, tight=True),
                bgcolor="#FFFFFF" if not is_me else "#005C4B",
                padding=12,
                border_radius=10,
                width=300,
                shadow=ft.BoxShadow(
                    spread_radius=0,
                    blur_radius=3,
                    color="rgba(0,0,0,0.2)",
                )
            )
            
            # Alinear mensaje
            chat.controls.append(
                ft.Row(
                    [message_bubble],
                    alignment=ft.MainAxisAlignment.END if is_me else ft.MainAxisAlignment.START,
                )
            )
            
        elif message.message_type == "login_message":
            # Mensaje de sistema
            chat.controls.append(
                ft.Container(
                    content=ft.Text(
                        message.text,
                        size=13,
                        weight=ft.FontWeight.W_500,
                        color="#666666",
                        text_align=ft.TextAlign.CENTER,
                    ),
                    alignment=ft.alignment.center,
                    padding=10,
                    bgcolor="#DCF8C6",
                    border_radius=5,
                    width=300,
                )
            )
        
        elif message.message_type == "logout_message":
            # Mensaje de salida
            chat.controls.append(
                ft.Container(
                    content=ft.Text(
                        message.text,
                        size=13,
                        weight=ft.FontWeight.W_500,
                        color="#666666",
                        text_align=ft.TextAlign.CENTER,
                    ),
                    alignment=ft.alignment.center,
                    padding=10,
                    bgcolor="#FFDDDD",
                    border_radius=5,
                    width=300,
                )
            )
        
        page.update()

    page.pubsub.subscribe(on_message)

    def send_click(e):
        if new_message.value and new_message.value.strip():
            # Obtener hora actual
            now = datetime.now().strftime("%H:%M")
            
            print(f"Enviando mensaje: {new_message.value}")  # Debug
            
            page.pubsub.send_all(
                Message(
                    user=page.session.store.get("user_name"),
                    text=new_message.value.strip(),
                    message_type="chat_message",
                    timestamp=now,
                )
            )
            new_message.value = ""
            page.update()

    # Permitir enviar con Enter
    new_message.on_submit = send_click

    user_name = ft.TextField(
        label="Nombre de usuario",
        border_color="#075E54",
        autofocus=True,
        hint_text="Ej: Juan Pérez",
    )

    def join_click(e):
        if not user_name.value or user_name.value.strip() == "":
            user_name.error_text = "¡El nombre no puede estar vacío!"
            page.update()
        else:
            page.session.store.set("user_name", user_name.value.strip())
            dlg.open = False
            page.update()
            
            print(f"Usuario unido: {user_name.value}")  # Debug
            
            page.pubsub.send_all(
                Message(
                    user=user_name.value,
                    text=f"✅ {user_name.value} se ha unido al chat",
                    message_type="login_message",
                    timestamp="",
                )
            )

    def exit_chat(e):
        # Enviar mensaje de salida
        username = page.session.store.get("user_name")
        if username:
            page.pubsub.send_all(
                Message(
                    user=username,
                    text=f"👋 {username} ha salido del chat",
                    message_type="logout_message",
                    timestamp="",
                )
            )
        
        # Limpiar sesión y reiniciar
        page.session.store.clear()
        chat.controls.clear()
        new_message.value = ""
        dlg.open = True
        user_name.value = ""
        user_name.error_text = ""
        page.update()

    # Diálogo de bienvenida
    dlg = ft.AlertDialog(
        open=True,
        modal=True,
        title=ft.Text(
            "¡Bienvenido al Chat!",
            size=22,
            weight=ft.FontWeight.BOLD,
            color="#075E54",
        ),
        content=ft.Container(
            content=user_name,
            padding=10,
        ),
        actions=[
            ft.ElevatedButton(
                content=ft.Text("Unirse al chat", color="white", size=15),
                bgcolor="#075E54",
                on_click=join_click,
            )
        ],
        actions_alignment=ft.MainAxisAlignment.END,
    )

    # Botón de enviar con icono
    btn_send = ft.IconButton(
        icon=ft.Icons.SEND_ROUNDED,
        icon_color="white",
        bgcolor="#075E54",
        on_click=send_click,
        tooltip="Enviar mensaje",
        icon_size=24,
    )
    
    # Botón de salir
    btn_exit = ft.IconButton(
        icon=ft.Icons.EXIT_TO_APP_ROUNDED,
        icon_color="white",
        tooltip="Salir del chat",
        on_click=exit_chat,
        icon_size=28,
    )

    # Estructura principal - CORRECCIÓN AQUÍ
    main_column = ft.Column(
        [
            # Header del chat
            ft.Container(
                content=ft.Row([
                    ft.Icon(ft.Icons.CHAT_BUBBLE_ROUNDED, color="white", size=30),
                    ft.Text(
                        "Chat en Vivo",
                        size=22,
                        weight=ft.FontWeight.BOLD,
                        color="white",
                    ),
                    ft.Container(expand=True),
                    btn_exit,
                ]),
                bgcolor="#075E54",
                padding=15,
            ),
            # Área de mensajes
            chat_container,
            # Área de entrada
            ft.Container(
                content=ft.Row([
                    new_message,
                    btn_send,
                ], spacing=10),
                bgcolor="#F0F0F0",
                padding=10,
            ),
        ],
        spacing=0,
        expand=True,
    )
    
    page.add(main_column)
    
    # Mostrar el diálogo usando page.overlay
    page.overlay.append(dlg)
    page.update()


ft.app(target=main, view=ft.AppView.WEB_BROWSER)
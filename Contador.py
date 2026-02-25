import flet as ft

def main(page: ft.Page):
    # Configuración de la página
    page.title = "Contador Simple"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    
    # Variable para el contador
    contador = ft.Text("0", size=50, weight=ft.FontWeight.BOLD)
    
    # Función para incrementar
    def incrementar(e):
        contador.value = str(int(contador.value) + 1)
        page.update()
    
    # Función para decrementar
    def decrementar(e):
        contador.value = str(int(contador.value) - 1)
        page.update()
    
    # Función para resetear
    def resetear(e):
        contador.value = "0"
        page.update()
    
    # Agregar elementos a la página
    page.add(
        ft.Column(
            [
                ft.Text("Mi Contador", size=30, weight=ft.FontWeight.W_500),
                contador,
                ft.Row(
                    [
                        ft.ElevatedButton("➖ Decrementar", on_click=decrementar),
                        ft.ElevatedButton("🔄 Resetear", on_click=resetear),
                        ft.ElevatedButton("➕ Incrementar", on_click=incrementar),
                    ],
                    alignment=ft.MainAxisAlignment.CENTER,
                ),
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=20,
        )
    )

# Ejecutar la aplicación
ft.app(target=main)
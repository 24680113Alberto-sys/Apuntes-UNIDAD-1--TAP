# UNIDAD 1
Interfaz Gráfica de Usuario
con Python y el framework Flet




# Introducción
Las interfaces gráficas de usuario (GUI, por sus siglas en inglés) son el principal canal de comunicación entre los seres humanos y el software moderno. Permiten que usuarios sin conocimientos técnicos puedan interactuar con sistemas complejos a través de elementos visuales como botones, cuadros de texto, menús y ventanas.
Python cuenta con múltiples frameworks para el desarrollo de GUI, entre los cuales destacan Tkinter, PyQt, wxPython y, más recientemente, Flet. Este último ha ganado relevancia por su propuesta innovadora: llevar el paradigma declarativo de Flutter al ecosistema de Python, permitiendo crear aplicaciones web, de escritorio y móviles desde una única base de código.
El presente documento desarrolla los fundamentos teóricos y prácticos de la Unidad 1, integrando los conceptos generales de GUI con la implementación específica en Flet. Se abordan cuatro grandes ejes: la creación de interfaces, los tipos de eventos, el manejo de eventos y la gestión de componentes gráficos de control.

1. Creación de Interfaz Gráfica para Usuarios
1.1 ¿Qué es una Interfaz Gráfica de Usuario?
Una GUI (Graphical User Interface) es un tipo de interfaz que permite a los usuarios interactuar con dispositivos electrónicos mediante elementos gráficos en lugar de comandos de texto. El concepto nació en los laboratorios XEROX PARC en la década de 1970 y fue popularizado por Apple y Microsoft en los años 80 y 90 respectivamente (Galitz, 2007).
Los principios fundamentales de diseño de una GUI efectiva incluyen: visibilidad del estado del sistema, correspondencia entre el sistema y el mundo real, control y libertad del usuario, consistencia y estándares, prevención de errores, reconocimiento antes que recuerdo, flexibilidad y eficiencia de uso, y diseño estético y minimalista (Nielsen, 1994).

1.2 Flet: Paradigma y Filosofía
Flet es un framework de código abierto desarrollado por Appveyor que permite construir aplicaciones interactivas multi-plataforma en Python, Go y otros lenguajes, utilizando Flutter como motor de renderizado. La gran ventaja de Flet radica en que los desarrolladores no necesitan conocer Dart ni Flutter para crear aplicaciones con la misma apariencia y rendimiento de Material Design.
Definición clave: Flet transforma el paradigma de Flutter (árbol de widgets) en un paradigma Python-nativo basado en un árbol de controles (controls tree), donde cada elemento visual es un objeto Python.


1.2.1 El Árbol de Controles
En Flet, toda la interfaz se construye como un árbol jerárquico de controles. Cada control es una instancia de una clase Python que puede contener otros controles como hijos (children). Esta estructura jerárquica determina el layout y el flujo visual de la aplicación. Por ejemplo, una página puede contener una columna, que a su vez contiene una fila con botones y campos de texto.

1.3 Inicialización con ft.app() y Estructura de la Página
El punto de entrada de toda aplicación Flet es la función ft.app(). Esta función inicializa el entorno de ejecución, crea la ventana o servidor web según el target especificado, y llama a la función principal (main) pasando un objeto Page como argumento. El objeto Page es el contenedor raíz de la aplicación y expone propiedades para configurar el título, el tema, el tamaño, la orientación y muchos otros aspectos globales de la interfaz.
Sus propiedades principales son: page.title (título de la ventana), page.theme_mode (tema claro/oscuro), page.bgcolor (color de fondo), page.window_width y page.window_height (dimensiones de ventana), page.scroll (habilita desplazamiento) y page.controls (lista de controles hijos). Sus métodos esenciales son page.add() para agregar controles, page.update() para sincronizar cambios con la UI, page.clean() para eliminar todos los controles y page.remove() para eliminar controles específicos.
import flet as ft

def main(page: ft.Page):
    # Configuración global de la página
    page.title = 'App de Ejemplo'
    page.theme_mode = ft.ThemeMode.LIGHT
    page.bgcolor = ft.colors.BLUE_GREY_50
    page.window_width = 800
    page.window_height = 600
    page.scroll = ft.ScrollMode.AUTO

    # Árbol de controles jerárquico
    page.add(
        ft.Column([
            ft.Text('Bienvenido', size=40, weight=ft.FontWeight.BOLD),
            ft.Text('Esta es una aplicación de ejemplo con Flet.'),
            ft.ElevatedButton('Comenzar'),
        ])
    )

# Lanzar como app de escritorio
ft.app(target=main)

# Lanzar como app web (descomentar para usar)
# ft.app(target=main, view=ft.AppView.WEB_BROWSER, port=8080)



# 2. Tipos de Eventos en Flet
2.1 Concepto de Evento en GUI
En programación orientada a eventos, un evento es una señal que indica que algo ha ocurrido en el sistema: una acción del usuario, un cambio de estado o una respuesta del sistema operativo. El mecanismo de eventos es el fundamento del modelo de programación asíncrono que subyace en todas las aplicaciones con GUI modernas.
Flet implementa eventos a través de propiedades especiales de los controles cuyo nombre comienza con el prefijo on_. Cuando el usuario interactúa con un control, Flet genera un evento y, si hay un manejador registrado, lo invoca pasando un objeto de evento como argumento.

2.2 Clasificación de Eventos en Flet
2.2.1 Eventos de Acción / Click
Son los eventos más comunes. Se generan cuando el usuario activa un control interactivo como ElevatedButton, TextButton, IconButton, FloatingActionButton o Chip mediante la propiedad on_click. También existen on_select para controles de navegación como NavigationRail, Tabs y BottomNavigationBar.

2.2.2 Eventos de Cambio de Valor
Se disparan cuando el valor de un control cambia por acción del usuario. La propiedad on_change está disponible en TextField, Dropdown, Checkbox, Switch, Slider y RadioGroup. Adicionalmente, TextField expone on_submit, que se activa cuando el usuario presiona la tecla Enter.

2.2.3 Eventos de Enfoque (Focus)
Se producen cuando un control gana o pierde el foco de la aplicación. Son fundamentales para validaciones en tiempo real y comportamientos contextuales. La propiedad on_focus indica que el control recibió el foco, mientras que on_blur indica que lo perdió.

2.2.4 Eventos de Teclado
Flet permite capturar eventos de teclado a nivel de página mediante page.on_keyboard_event, lo que habilita atajos de teclado globales. El objeto KeyboardEvent expone las propiedades key (nombre de la tecla), ctrl, shift, alt y meta para detectar modificadores.

2.2.5 Eventos del Ciclo de Vida de la Página
Flet expone eventos relacionados con el ciclo de vida de la aplicación. page.on_close se dispara cuando la ventana o pestaña se cierra. page.on_connect y page.on_disconnect gestionan conexiones de clientes en modo web. page.on_resize se activa cuando la ventana cambia de tamaño.

2.2.6 Eventos de Gestos
Flet soporta gestos mediante el control GestureDetector, que detecta clics, arrastre, escalado y eventos táctiles. Sus principales propiedades de evento son on_tap, on_hover (recibe un HoverEvent con coordenadas local_x y local_y), on_pan_update para arrastre y on_scale_update para gestos de pinch.

# 3. Manejo de Eventos
3.1 El Patrón Event Handler
Un manejador de eventos (event handler) es una función Python que se ejecuta en respuesta a un evento específico. En Flet, los manejadores se definen como funciones o métodos regulares y se asignan como argumentos a las propiedades on_* de los controles. La firma estándar recibe un único parámetro e, que es el objeto de evento (ControlEvent o una subclase específica).
El objeto ControlEvent expone: e.control (referencia al control que disparó el evento), e.data (datos adicionales según el tipo de evento) y e.page (referencia a la página actual). Los manejadores pueden registrarse en el constructor del control o de forma dinámica asignando directamente a la propiedad on_* después de la creación.

3.2 Estrategias de Gestión del Estado
Los manejadores necesitan frecuentemente acceder a múltiples controles. La estrategia de closures aprovecha que las funciones internas en Python pueden capturar variables del scope contenedor. La estrategia de clases encapsula todos los controles y manejadores como atributos de una clase, lo que resulta más ordenado para aplicaciones complejas.

3.3 Flujo de Actualización de la UI con page.update()
Este es uno de los conceptos más importantes en Flet. El framework NO actualiza la interfaz en tiempo real ante cada cambio de propiedad. Los cambios se acumulan en el estado interno de Python y solo se sincronizan con el motor de renderizado cuando se invoca page.update() explícitamente. Flet sigue un modelo de comunicación por lotes (batch update): cada llamada recopila todos los cambios pendientes y los envía en un único mensaje al frontend de Flutter, minimizando la latencia y evitando re-renders innecesarios.
Las operaciones largas o de espera deben ejecutarse en hilos separados (threading.Thread) para no bloquear el hilo principal de la UI. Dentro del hilo secundario se puede llamar a page.update() con normalidad.
import flet as ft
import time
import threading

class FormularioApp:
    def __init__(self, page: ft.Page):
        self.page = page
        self.nombre = ft.TextField(label='Nombre')
        self.correo = ft.TextField(label='Correo')
        self.progreso = ft.ProgressBar(width=300, value=0, visible=False)
        self.resultado = ft.Text()
        self.btn = ft.ElevatedButton('Enviar', on_click=self.enviar)

    def enviar(self, e):
        # Ejecutar en hilo para no bloquear la UI
        threading.Thread(target=self._procesar, daemon=True).start()

    def _procesar(self):
        self.progreso.visible = True
        self.btn.disabled = True
        self.page.update()  # Mostrar barra y deshabilitar botón

        for i in range(11):
            self.progreso.value = i / 10
            self.page.update()  # Actualización por lotes en cada paso
            time.sleep(0.2)

        self.resultado.value = f'Registrado: {self.nombre.value} ({self.correo.value})'
        self.progreso.visible = False
        self.btn.disabled = False
        self.page.update()  # Sincronización final

    def construir(self):
        self.page.add(
            self.nombre, self.correo, self.btn,
            self.progreso, self.resultado
        )

def main(page: ft.Page):
    page.title = 'Manejo de Eventos'
    FormularioApp(page).construir()

ft.app(target=main)



# 4. Manejo de Componentes Gráficos de Control
4.1 Filosofía de Componentes en Flet
Flet hereda de Flutter el concepto de que 'todo es un widget'. En terminología de Flet, todo es un control. Existen controles de presentación (Text, Image, Icon), controles de entrada de datos (TextField, Dropdown, Checkbox), controles de layout (Row, Column, Stack, Container) y controles de navegación (NavigationBar, Tabs, AppBar). Cada control tiene propiedades que determinan su apariencia, comportamiento y estado, modificables en el constructor o de forma dinámica, siempre seguidas de page.update() para reflejar los cambios.

4.2 Controles de Entrada: TextField
TextField es el control estándar para capturar texto del usuario. Soporta validación mediante la propiedad error_text, formato de contraseña con password=True y can_reveal_password=True, múltiples líneas con multiline=True, iconos prefijos y sufijos, límite de caracteres con max_length, y marcadores de posición con hint_text. Los eventos disponibles son on_change (al escribir) y on_submit (al presionar Enter).

4.3 Controles de Acción: Buttons
Flet ofrece varios tipos de botones siguiendo las directrices de Material Design 3. ElevatedButton es el de mayor jerarquía para acciones primarias. OutlinedButton tiene jerarquía media para acciones secundarias con borde visible. TextButton es de baja jerarquía para acciones terciarias. IconButton muestra únicamente un icono. FloatingActionButton es un botón flotante circular para la acción principal de la pantalla. Todos comparten la propiedad on_click y aceptan las propiedades icon, disabled y tooltip.

4.4 Controles de Selección
Para permitir al usuario elegir entre opciones, Flet provee controles especializados. Checkbox representa una selección booleana (activado/desactivado) con la propiedad value y el evento on_change. Switch es una alternativa visual a Checkbox con el mismo comportamiento. Dropdown despliega una lista de opciones definidas mediante ft.dropdown.Option(key, text) y expone el valor seleccionado en value. RadioGroup gestiona grupos de opciones mutuamente excluyentes mediante controles Radio anidados.

4.5 Controles de Layout: Row, Column y Container
Row y Column son los controles de layout fundamentales. Row organiza sus hijos horizontalmente y Column verticalmente. Ambos comparten propiedades como controls (lista de hijos), spacing (separación entre hijos), alignment (alineamiento en el eje principal con ft.MainAxisAlignment) y cross_axis_alignment (alineamiento en el eje transversal). La propiedad expand=True hace que un control ocupe todo el espacio disponible en su contenedor.
Container es el control más versátil para decorar y posicionar otros controles. Permite definir width, height, padding, margin, bgcolor, border_radius, border y shadow, actuando como el equivalente a un div en HTML. Stack permite superponer controles con posicionamiento absoluto usando las propiedades top, left, right y bottom, ideal para crear badges, overlays o elementos flotantes.

4.6 Controles de Retroalimentación Visual
Flet incluye controles para informar al usuario sobre el estado de la aplicación. AlertDialog muestra un diálogo modal con título, contenido y botones de acción; se activa asignándolo a page.dialog y estableciendo open=True. SnackBar muestra una notificación temporal en la parte inferior de la pantalla. ProgressBar y ProgressRing visualizan el progreso de una operación, ya sea determinado (value entre 0 y 1) o indeterminado (value=None).

Conclusiones
El desarrollo de interfaces gráficas de usuario con Python y Flet representa un paradigma moderno y accesible que combina la simplicidad de Python con el poder visual de Flutter. A lo largo de esta unidad se han establecido los fundamentos necesarios para crear aplicaciones interactivas robustas.
El paradigma del árbol de controles permite pensar en la interfaz de manera jerárquica y modular, facilitando tanto la construcción inicial como el mantenimiento posterior del código. La gestión explícita de actualizaciones mediante page.update() otorga al desarrollador control preciso sobre el rendimiento de la aplicación.
El sistema de eventos basado en manejadores (on_click, on_change, on_focus, etc.) sigue un patrón consistente que reduce la curva de aprendizaje. El uso de closures o clases para gestionar el estado y las referencias a controles son estrategias complementarias que el desarrollador puede elegir según la complejidad del proyecto.
Los controles analizados (TextField, Buttons, Dropdown, Row/Column, Container, Stack) conforman un conjunto suficiente para construir la gran mayoría de las interfaces de aplicaciones de productividad, formularios y dashboards.


# Fuentes Bibliográficas

Appveyor. (2024). Flet – Build multi-platform apps in Python powered by Flutter. Documentación oficial de Flet. https://flet.dev/docs/

Appveyor. (2024). Controls reference. Flet documentation. https://flet.dev/docs/controls/

Appveyor. (2024). Getting started with Flet. Flet documentation. https://flet.dev/docs/getting-started/

Galitz, W. O. (2007). The essential guide to user interface design: An introduction to GUI design principles and techniques (3rd ed.). Wiley Publishing.

Nielsen, J. (1994). Usability engineering. Morgan Kaufmann Publishers.

Lutz, M. (2013). Learning Python (5th ed.). O'Reilly Media. https://www.oreilly.com/library/view/learning-python-5th/9781449355722/

Summerfield, M. (2007). Rapid GUI programming with Python and Qt: The definitive guide to PyQt programming. Prentice Hall.

van Rossum, G., Warsaw, B., & Coghlan, A. (2001). PEP 8 – Style guide for Python code. Python Software Foundation. https://peps.python.org/pep-0008/

Reitz, K., & Schlusser, T. (2016). The Hitchhiker's guide to Python: Best practices for development. O'Reilly Media.

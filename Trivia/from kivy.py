#usar bulldozer para pasar a android

from kivy.config import Config

# Desactivar fullscreen y forzar ventana vertical (portrait)
Config.set('graphics', 'fullscreen', '0')   # IMPORTANTE: anula cualquier 'auto'
Config.set('graphics', 'resizable', False)
Config.set('graphics', 'width',  '500')     # ancho
Config.set('graphics', 'height', '800')    # alto (mayor que el ancho)


from kivy.app import App
#from kivy.config import Config
#Config.set('graphics', 'fullscreen', 'auto')
from kivy.uix.screenmanager import ScreenManager, Screen, FadeTransition
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.core.window import Window
from kivy.clock import Clock
from kivy.uix.image import Image
from kivy.uix.floatlayout import FloatLayout
import random

from Read_csv import preguntas  # Debe ser una lista como (pregunta, correcta, incorrecta1, incorrecta2)

NUM_PREGUNTAS = 4  # Cambiar el número de preguntas aquí
resultados_porcentaje = 0

Window.clearcolor = (0.12, 0.12, 0.25, 1)  # COLOR_BG

#PANTALLA NUEVA
from kivy.uix.image import Image
from kivy.uix.floatlayout import FloatLayout

class PantallaInicio(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        root = FloatLayout()
        resultados_porcentaje = 0

        # Fondo
        fondo = Image(source="back.jpg", allow_stretch=True, keep_ratio=False)
        root.add_widget(fondo)

        # Contenido encima
        layout = BoxLayout(orientation='vertical', spacing=20, padding=100,
                           size_hint=(1, 1), pos_hint={'center_x': 0.5, 'center_y': 0.5})

        # Logo
        logo = Image(source="logo.jpg", size_hint=(None, None), size=(300, 300),
                     allow_stretch=True, pos_hint={'center_x': 0.5})

        # Título
        titulo = Label(text="Bienvenido a la Trivia", font_size='48sp', color=(1, 1, 1, 1))

        # Botón
        boton = Button(text="Comenzar", font_size='48sp', size_hint=(None, None), size=(600, 200),
                       background_color=(0.27, 0.51, 0.71, 1), pos_hint={'center_x': 0.5})
        boton.bind(on_release=self.comenzar)

        # Agregamos en orden
        layout.add_widget(logo)
        layout.add_widget(titulo)
        layout.add_widget(boton)

        root.add_widget(layout)
        self.add_widget(root)

    def comenzar(self, instance):
        self.manager.current = 'trivia'
        self.manager.get_screen('trivia').cargar_pregunta()


from kivy.uix.image import Image
from kivy.uix.floatlayout import FloatLayout

class PantallaTrivia(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.puntaje = 0
        self.indice_pregunta = 0
        self.preguntas = random.sample(preguntas, NUM_PREGUNTAS)

        # Root con fondo
        root = FloatLayout()

        # Imagen de fondo CAMBIAR NOMBRE
        fondo = Image(source="back.jpg", allow_stretch=True, keep_ratio=False)
        root.add_widget(fondo)

        # Etiqueta de la pregunta
        self.enunciado_label = Label(
            text="", font_size='32sp', color=(1, 1, 1, 1),
            size_hint=(1, 0.15), halign='center', valign='middle'
        )
        self.enunciado_label.bind(size=self.enunciado_label.setter('text_size'))

        # Contenedor de botones
        self.botones_opciones = GridLayout(
            cols=1, spacing=30, #ESTE ES EL SPACING
            size_hint=(0.8, None),
            pos_hint={'center_x': 0.5},
        )

        # Layout principal para organizar
        self.contenedor = BoxLayout(
            orientation='vertical',
            padding=[50, 100, 50, 100],
            spacing=30,
            size_hint=(1, 1),
            pos_hint={'center_x': 0.5, 'center_y': 0.5}
        )

        # Espaciadores para empujar contenido más abajo
        self.espaciador_superior = BoxLayout(size_hint=(1, 0.25))
        self.espaciador_inferior = BoxLayout(size_hint=(1, 0.3))

        self.contenedor.add_widget(self.espaciador_superior)
        self.contenedor.add_widget(self.enunciado_label)
        self.contenedor.add_widget(self.botones_opciones)
        self.contenedor.add_widget(self.espaciador_inferior)

        root.add_widget(self.contenedor)
        self.add_widget(root)

        self.seleccion = None
        self.correcta = None

    def cargar_pregunta(self):
        if self.indice_pregunta >= len(self.preguntas):
            self.manager.current = 'resultado'
            self.manager.get_screen('resultado').mostrar_resultado(self.puntaje, len(self.preguntas))
            return

        actual = self.preguntas[self.indice_pregunta]
        enunciado, self.correcta = actual[0], actual[1]
        opciones = actual[1:]
        random.shuffle(opciones)

        self.enunciado_label.text = enunciado
        self.botones_opciones.clear_widgets()

        # Ajustar altura dinámica según cantidad de opciones
        self.botones_opciones.height = len(opciones) * 80 + (len(opciones) - 1) * 15  

        for texto in opciones:
            boton = Button(
                text=texto,
                font_size='20sp',
                size_hint=(1, None),
                height=160,#ESTE CAMBIA LA ALTURA
                background_color=(0.27, 0.51, 0.71, 1),
            )
            boton.bind(on_release=self.verificar_respuesta)
            self.botones_opciones.add_widget(boton)

    def verificar_respuesta(self, instance):
        self.seleccion = instance.text
        for btn in self.botones_opciones.children:
            if btn.text == self.correcta:
                btn.background_color = (0.2, 0.8, 0.4, 1)  # Verde
            elif btn.text == self.seleccion:
                btn.background_color = (0.8, 0.2, 0.2, 1)  # Rojo

        if self.seleccion == self.correcta:
            self.puntaje += 1

        Clock.schedule_once(self.siguiente_pregunta, 1.5)

    def siguiente_pregunta(self, dt):
        self.indice_pregunta += 1
        self.cargar_pregunta()


class PantallaResultado(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

        root = FloatLayout()

        fondo = Image(source="back.jpg", allow_stretch=True, keep_ratio=False)
        root.add_widget(fondo)

        self.layout = BoxLayout(orientation='vertical', spacing=20, padding=100,
                                size_hint=(1, 1), pos_hint={'center_x': 0.5, 'center_y': 0.5})

        self.label_resultado = Label(text="", font_size='28sp', color=(1, 1, 1, 1))
        self.label_percent = Label(text="", font_size='28sp', color=(1, 1, 1, 1))
        self.layout.add_widget(self.label_resultado)
        self.layout.add_widget(self.label_percent)
        root.add_widget(self.layout)

        self.add_widget(root)
        
        

    def mostrar_resultado(self, puntaje, total):
        resultados_porcentaje = puntaje / total
        self.label_resultado.text = f"¡Trivia completada!\nPuntaje: {puntaje} / {total}"
        self.label_percent.text = str(resultados_porcentaje)
        Clock.schedule_once(self.volver_a_inicio, 4)

    def volver_a_inicio(self, dt):
        self.manager.current = 'inicio'
        self.manager.remove_widget(self.manager.get_screen('trivia'))
        self.manager.add_widget(PantallaTrivia(name='trivia'))




class TriviaApp(App):
    def build(self):
        sm = ScreenManager(transition=FadeTransition())
        sm.add_widget(PantallaInicio(name='inicio'))
        sm.add_widget(PantallaTrivia(name='trivia'))
        sm.add_widget(PantallaResultado(name='resultado'))
        return sm


if __name__ == '__main__':
    TriviaApp().run()

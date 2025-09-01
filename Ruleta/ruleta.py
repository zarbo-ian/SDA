import random
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.image import Image
from kivy.clock import Clock
from kivy.uix.popup import Popup
from kivy.uix.label import Label
from kivy.graphics import PushMatrix, PopMatrix, Rotate


class RuletaGame(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", **kwargs)

        # Lista de premios configurable
        self.opciones = ["Premio 1", "Premio 2", "Premio 3", "Premio 4", "Premio 5", "Premio 6"]

        # Imagen de la ruleta
        self.ruleta = Image(source="ruleta.png")
        self.add_widget(self.ruleta)

        # Transformación de rotación
        with self.ruleta.canvas.before:
            PushMatrix()
            self.rot = Rotate(angle=0, origin=self.ruleta.center)
        with self.ruleta.canvas.after:
            PopMatrix()

        # Botón para girar
        self.boton = Button(text="🎲 Jugar", size_hint=(1, 0.2))
        self.boton.bind(on_release=self.girar_ruleta)
        self.add_widget(self.boton)

        # Variables de animación
        self.angulo = 0
        self.velocidad = 0
        self.girando = False

        # Actualizar centro de rotación cuando cambie tamaño/pos
        self.ruleta.bind(size=self.actualizar_origen, pos=self.actualizar_origen)

    def actualizar_origen(self, *args):
        self.rot.origin = self.ruleta.center

    def girar_ruleta(self, instance):
        if not self.girando:
            # Velocidad inicial aleatoria
            self.velocidad = random.randint(20, 30)
            self.girando = True
            Clock.schedule_interval(self.actualizar_giro, 1/60)

    def actualizar_giro(self, dt):
        if self.velocidad > 0:
            self.angulo += self.velocidad
            self.velocidad *= 0.98  # fricción para desacelerar
            self.rot.angle = self.angulo
        else:
            self.girando = False
            Clock.unschedule(self.actualizar_giro)
            self.mostrar_resultado()

    def mostrar_resultado(self):
        # Normalizar ángulo
        angulo_final = self.angulo % 360
        sector = 360 / len(self.opciones)

        # Determinar premio según el ángulo (tomando 0° en la parte superior)
        indice = int((angulo_final // sector) % len(self.opciones))
        premio = self.opciones[indice]

        # Mostrar popup
        popup = Popup(title="¡Ganaste!",
                      content=Label(text=f"🎉 Felicitaciones ganaste: {premio}"),
                      size_hint=(0.6, 0.4))
        popup.open()


class RuletaApp(App):
    def build(self):
        return RuletaGame()


if __name__ == "__main__":
    RuletaApp().run()

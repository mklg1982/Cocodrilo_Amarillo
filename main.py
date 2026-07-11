from kivy.app import App
from kivy.lang import Builder

from core.loader import Loader
from core.translator import tr


class CocodriloAmarilloApp(App):

    def build(self):

        # Primero idioma
        tr._manager.reload()

        # Después interfaz
        return Builder.load_file(
            Loader.kv(
                "cocodriloamarillo.kv"
            )
        )


if __name__ == "__main__":
    CocodriloAmarilloApp().run()

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label

class ContadorApp(App):
    def build(self):
        self.cuenta = 0
        caja = BoxLayout(orientation="vertical", padding=40, spacing=20)
        self.etiqueta = Label(text="0", font_size="80sp")
        boton = Button(text="Sumar 1", font_size="32sp", size_hint=(1, 0.4))
        boton.bind(on_press=self.sumar)
        caja.add_widget(self.etiqueta)
        caja.add_widget(boton)
        return caja

    def sumar(self, instancia):
        self.cuenta += 1
        self.etiqueta.text = str(self.cuenta)

if __name__ == "__main__":
    ContadorApp().run()

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button


class PrimeCheckUI(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.orientation = "vertical"
        self.padding = 20
        self.spacing = 15

        # Onvan
        self.title = Label(text="Check kardan aval boodan adad", font_size=32)
        self.add_widget(self.title)

        # Voroodi adad
        self.input_box = TextInput(
            hint_text="Adad ra vared kon",
            font_size=28,
            multiline=False
        )
        self.add_widget(self.input_box)

        # Dokme barresi
        self.btn = Button(
            text="Barresi",
            font_size=28,
            size_hint=(1, 0.4)
        )
        self.btn.bind(on_press=self.check_number)
        self.add_widget(self.btn)

        # Khorooji
        self.result = Label(text="", font_size=30)
        self.add_widget(self.result)

    def check_number(self, instance):
        try:
            n = int(self.input_box.text)
            avval = True

            if n < 2:
                avval = False
            else:
                for i in range(2, int(n**0.5) + 1):
                    if n % i == 0:
                        avval = False
                        break

            if avval:
                self.result.text = "In adad aval ast :)"
            else:
                self.result.text = "In adad aval nist :("

        except:
            self.result.text = "Lotfan yek adad sahih vared kon!"


class PrimeApp(App):
    def build(self):
        return PrimeCheckUI()


if __name__ == "__main__":
    PrimeApp().run()

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button


class CentralApp(App):

    def build(self):
        layout = BoxLayout(
            orientation="vertical",
            padding=20,
            spacing=10
        )

        titulo = Label(
            text="🤖 CENTRAL DO ASSISTENTE",
            font_size="26sp",
            size_hint_y=None,
            height=70
        )

        layout.add_widget(titulo)

        opcoes = [
            "📚 Estudos universitários",
            "📖 Assistente espiritual",
            "⏰ Lembretes",
            "👥 Organização do grupo",
            "🎲 Sorteio",
            "🧮 Matemática financeira",
            "📊 Probabilidades",
            "💬 Frases e reflexões",
            "🔐 Gerador de senha",
            "📝 Notas"
        ]

        for opcao in opcoes:
            botao = Button(
                text=opcao,
                font_size="18sp",
                size_hint_y=None,
                height=55
            )
            botao.bind(
                on_press=lambda instance, nome=opcao:
                self.selecionar(nome)
            )
            layout.add_widget(botao)

        return layout

    def selecionar(self, opcao):
        print("Selecionado:", opcao)


if __name__ == "__main__":
    CentralApp().run()

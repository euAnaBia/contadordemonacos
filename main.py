import os
os.environ["KIVY_GL_BACKEND"] = "angle_sdl2"

import sys, os

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button

from kivy.graphics import Color, Rectangle
from kivy.animation import Animation
from kivy.clock import Clock

areaMonaco = 2.08

from lugares import capitais, estados, paises, siglasEstados, abvPaises

def buscar_lugar(texto):
    entrada = texto.strip()
    title = entrada.title()
    upper = entrada.upper()

    if title in capitais:
        return title, capitais[title]

    if upper in siglasEstados:
        nome = siglasEstados[upper]
        return nome, estados[nome]

    if title in estados:
        return title, estados[title]

    if upper in abvPaises:
        nome = abvPaises[upper]
        return nome, paises[nome]

    if title in paises:
        return title, paises[title]

    return None, None

class Tela(BoxLayout):
    def calcular(self, texto):
       self.resultado.text = "Calculando..."
       Clock.schedule_once(lambda dt: self.calcularReal(texto), 0.8)

    def calcularReal(self, texto):
        try:
            nome, area = buscar_lugar(texto)

            if area is None:
                self.resultado.text = "Lugar não encontrado!"
                return

            vezes = area / 2.08
            self.resultado.text = f"Cabem {vezes:.0f} Mônacos dentro de {nome}!"

        except Exception as e:
            self.resultado.text = "Erro interno!!!!!"
            print("ERRO:", e)


class ContadorMonacos(App):
    def build(self):
        layout = Tela(
            orientation="vertical",
            padding=30,
            spacing=15
        )

        self.layout = layout

        from kivy.graphics import Color, Rectangle
        with layout.canvas.before:
            Color(0.7, 0.1, 0.2, 1)
            layout.rect = Rectangle(size=layout.size, pos=layout.pos)

        layout.bind(size=lambda *_: setattr(layout.rect, 'size', layout.size))
        layout.bind(pos=lambda *_: setattr(layout.rect, 'pos', layout.pos))

        titulo = Label(
            text="Contador de Mônacos!",
            font_size=80,
            font_name=resource_path("fontes/BrookshireRegular.ttf"),
            size_hint=(1, 0.4),
            halign="center",
        )
        titulo.bind(size=titulo.setter("text_size"))

        subtitulo = Label(
            text="Descubra quantos Mônacos (o segundo menor país do mundo) cabem em um lugar!",
            font_size=20,
            size_hint=(1, 0.2),
            font_name=resource_path("fontes/times.ttf")
        )

        entrada = TextInput(
            hint_text="Digite um país, estado do Brasil ou capital brasileira (acentos necessários)",
            multiline=False,
            size_hint=(1, 0.2),
            font_name=resource_path("fontes/times.ttf")
        )

        botao = Button(
            text="Calcular",
            size_hint=(1, None),
            height=50,
            background_normal="",
            font_size=20,
            background_color=(0.7, 0.2, 0.3, 1),
            font_name=resource_path("fontes/BrookshireRegular.ttf")
        )

        resultado = Label(
            text="",
            font_size=20,
            size_hint=(1, 0.25),
            font_name=resource_path("fontes/times.ttf")
        )

        layout.resultado = resultado
        layout.botao = botao

        def acao_calcular(*args):
            self.layout.calcular(entrada.text)

        entrada.bind(
    on_text_validate=lambda x: self.layout.calcular(entrada.text)
)
        botao.bind(on_press=acao_calcular)
        entrada.bind(on_text_validate=acao_calcular)


        layout.add_widget(titulo)
        layout.add_widget(subtitulo)
        layout.add_widget(entrada)
        layout.add_widget(botao)
        layout.add_widget(resultado)

        return layout



ContadorMonacos().run()

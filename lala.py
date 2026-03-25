from kivy.app import App
from kivy.uix.widget import Widget
from kivy.properties import ObjectProperty
from kivy.lang import Builder
Builder.load_file('olala.kv')
class gaga(Widget):
    def uu(self):
        pass
class me(App):
    def build(self):
        return gaga()
me().run()
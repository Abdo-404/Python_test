from kivy.app import App
from kivy.uix.widget import Widget
from kivy.properties import ObjectProperty
from kivy.lang import Builder
Builder.load_file('no.kv')
class gogo(Widget):
    ana = ObjectProperty(None)
    def uu(self):
        ana = self.myx.text
        self.myx.text = ""
class me(App):
    def build(self):
        return gogo()

if __name__ == '__main__':
    me().run()
    
  
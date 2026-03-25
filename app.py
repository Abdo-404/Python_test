from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.gridlayout import GridLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button

class myapp(GridLayout):
    def __init__ (self, **kwargs):
        super(myapp,self).__init__(**kwargs)
        self.cols = 1
        self.row_force_default=True
        self.row_default_height=300
        self.col_force_default=True
        self.col_default_width=500
        self.My = GridLayout()
        self.My.cols = 2
        self.My.row_force_default=True
        self.My.row_default_height=100
        self.My.col_force_default=True
        self.My.col_default_width=250
        self.add_widget(self.My)
        self.My.add_widget(Label(text="X="))
        self.myx = TextInput(multiline=False)
        self.My.add_widget(self.myx)
        self.My.add_widget(Label(text="Y="))
        self.myy = TextInput(multiline=False)
        self.My.add_widget(self.myy)
        self.My.add_widget(Label(text="Z="))
        self.myz = TextInput(multiline=False)
        self.My.add_widget(self.myz)
        self.myB = Button(text="OK")
        self.myB.bind(on_press=self.uu)
        self.add_widget(self.myB)
    def uu(self, instance):
        mya = self.myx.text
        myb = self.myy.text
        myd = self.myz.text
        self.myx.text = ""
        self.myy.text = ""
        self.myz.text = ""
        self.add_widget(Label(text=f'go to {mya} and {myb} without {myd}'))
class go(App):
    def build(self):
        return myapp()

if __name__ == '__main__':
    go().run()
  
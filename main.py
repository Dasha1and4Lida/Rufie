from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.screenmanager import ScreenManager, Screen
from instructions import *


class firstScr(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        txt = Label(text = txt_instruction)
        vrtcl = BoxLayout(orientation = 'vertical')
        vrtcl.add_widget(txt)
        txt = Label(text = 'Введите имя:')
        ti = TextInput(text = '', halign='left', focus =False, multiline=False)
        txt2 = Label(text = 'Введите возраст')
        ti2 = TextInput(text = '', halign='left', focus =False, multiline=False)
        hrzntl = BoxLayout(size_hint=(0.8, 0.09))
        hrzntl.add_widget(txt)
        hrzntl.add_widget(ti)
        hrzntl.add_widget(txt2)
        hrzntl.add_widget(ti2)
        vrtcl.add_widget(hrzntl)
        self.btn6 = Button(text ='Начать')
        hrzntl2 = BoxLayout(size_hint =(0.5, 0.2), pos_hint={'x': 0.25, 'y': 0})
        hrzntl2.add_widget(self.btn6)
        vrtcl.add_widget(hrzntl2)
        self.add_widget(vrtcl)
        self.btn6.on_press=self.next
    def next(self):
        self.manager.current = 'two'

class twoScr(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        txt = Label(text = txt_test1)
        vrtcl = BoxLayout(orientation = 'vertical')
        vrtcl.add_widget(txt)
        txt2 = Label(text='Введите результат:')
        self.btn7 = Button(text='Продолжить')
        ti3 = TextInput(text = '', halign='left', focus =False, multiline=False)
        hrzntl = BoxLayout(size_hint=(0.8, 0.09))
        hrzntl.add_widget(txt2)
        hrzntl.add_widget(ti3)
        vrtcl.add_widget(hrzntl)
        hrzntl1 = BoxLayout(size_hint =(0.5, 0.2), pos_hint={'x': 0.25, 'y': 0})
        hrzntl1.add_widget(self.btn7)
        vrtcl.add_widget(hrzntl1)
        self.add_widget(vrtcl)
        self.btn7.on_press=self.next
    def next(self):
        self.manager.current = 'three'

class threeScr(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        txt = Label(text='Выполните 30 приседаний за 45 секунд.')
        vrtcl = BoxLayout(orientation = 'vertical')
        vrtcl.add_widget(txt)
        self.btn8 = Button(text='Продолжить')
        hrzntl1 = BoxLayout(size_hint =(0.5, 0.2), pos_hint={'x': 0.25, 'y': 0})
        hrzntl1.add_widget(self.btn8)
        vrtcl.add_widget(hrzntl1)
        self.add_widget(vrtcl)
        self.btn8.on_press=self.next
    def next(self):
        self.manager.current = 'four'

class fourScr(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        txt = Label(text = txt_test3)
        vrtcl = BoxLayout(orientation = 'vertical')
        vrtcl.add_widget(txt)
        txt2 = Label(text='Результат:')
        ti4 = TextInput(text = '', halign='left', focus =False, multiline=False)
        txt3 = Label(text = 'Результат после отдыха:')
        ti5 = TextInput(text = '', halign='left', focus =False, multiline=False)
        hrzntl = BoxLayout(size_hint=(0.8, 0.09))
        hrzntl.add_widget(txt2)
        hrzntl.add_widget(ti4)
        hrzntl2 = BoxLayout(size_hint=(0.8, 0.09))
        hrzntl2.add_widget(txt3)
        hrzntl2.add_widget(ti5)
        vrtcl.add_widget(hrzntl)
        vrtcl.add_widget(hrzntl2)
        self.btn9 = Button(text='Завершить')
        hrzntl3 = BoxLayout(size_hint =(0.5, 0.2), pos_hint={'x': 0.25, 'y': 0})
        hrzntl3.add_widget(self.btn9)
        vrtcl.add_widget(hrzntl3)
        self.add_widget(vrtcl)
        self.btn9.on_press=self.next
    def next(self):
        self.manager.current = 'five'


class fiveScr(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        txt = Label(text = 'Иван \nВаш индекс Руфье: 22.0 \nРаботоспособность сердца: низкая. \nСрочно обратитесь к врачу!')
        vrtcl = BoxLayout(orientation = 'vertical')
        vrtcl.add_widget(txt)
        self.add_widget(vrtcl)




class MyApp(App):
    def build(self):
        sm = ScreenManager()
        sm.add_widget(firstScr(name='first'))
        sm.add_widget(twoScr(name='two'))
        sm.add_widget(threeScr(name='three'))
        sm.add_widget(fourScr(name='four'))
        sm.add_widget(fiveScr(name='five'))

        return sm
MyApp().run()

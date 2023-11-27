import kivy
from kivy.app import App
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.boxlayout import BoxLayout

class MyApp(App):
    def build(self):
        self.title = 'Kivy App Thingy'  # Set the window title
        layout = BoxLayout(orientation='vertical')  # Create a layout
        label = Label(text='Hello world')  # Create a label
        button = Button(text='Click me!')  # Create a button
        layout.add_widget(label)  # Add the label to the layout
        layout.add_widget(button)  # Add the button to the layout
        return layout

if __name__ == '__main__':
    MyApp().run()
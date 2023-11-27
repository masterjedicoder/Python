import kivy
from kivy.app import App
from kivy.uix.widget import Widget

class PongGame(Widget):
    pass

class PongApp(App):
    def build(self):
        self.title = 'Pong by Herobrine and Saiki'  # Set the window title
        self.icon = 'myicon.png' # Set the window icon
        return PongGame()

if __name__ == "__main__":
    PongApp().run()
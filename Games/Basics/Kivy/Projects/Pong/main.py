import kivy
from kivy.app import App
from kivy.uix.widget import Widget
from kivy.config import Config
import random

class PongGame(Widget):
    pass

class PongApp(App):
    def build(self):
        self.title = 'Pong by Herobrine and Saiki'  # Set the window title
        icons = [
            'Games/Basics/Kivy/Projects/Pong/Images/PNG/Table Tennis 1-8.png',
            'Games/Basics/Kivy/Projects/Pong/Images/PNG/Table Tennis 2-8.png',
            'Games/Basics/Kivy/Projects/Pong/Images/PNG/Table Tennis 3-8.png',
            'Games/Basics/Kivy/Projects/Pong/Images/PNG/Table Tennis 4-8.png'
        ]
        self.icon = random.choice(icons)  # Set the window icon to a random choice
        return PongGame()

if __name__ == "__main__":
    PongApp().run()

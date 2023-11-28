import kivy
from kivy.app import App
from kivy.uix.widget import Widget
from kivy.config import Config
from kivy.properties import NumericProperty
from kivy.vector import Vector
import random

class PongBall(Widget):
    velocity_x = NumericProperty(0)
    velocity_y = NumericProperty(0)
    velocity = ReferenceListProperty(velocity_x, velocity_y)

    # Latest Position = Current Velocity + Current Position
    def move(self):
        self.pos = Vector(*self.velocity) + sef.pos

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
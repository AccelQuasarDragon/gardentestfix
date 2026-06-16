import setuptools
from kivy.app import App
from kivy_garden.matplotlib.backend_kivyagg import FigureCanvasKivyAgg
import matplotlib.pyplot as plt
import numpy as np


class TestApp(App):
    def build(self):
        fig, ax = plt.subplots()
        x = np.linspace(-10, 10, 200)
        ax.plot(x, x, label="y = x")
        ax.set_xlabel("x")
        ax.set_ylabel("y")
        ax.set_title("y = x")
        ax.legend()
        return FigureCanvasKivyAgg(fig)


TestApp().run()

from PySide6.QtOpenGLWidgets import QOpenGLWidget

from OpenGL.GL import (
    glClearColor,
    glClear,
    glEnable,
    GL_COLOR_BUFFER_BIT,
    GL_DEPTH_BUFFER_BIT,
    GL_DEPTH_TEST
)

from graphics.renderer import Renderer
from graphics.scene import Scene


class Viewport(QOpenGLWidget):

    def __init__(self, parent=None):

        super().__init__(parent)

        self.setMinimumSize(500, 400)

        self.scene = Scene()
        self.renderer = None

    def initializeGL(self):

        glClearColor(0.08, 0.09, 0.12, 1.0)

        glEnable(GL_DEPTH_TEST)

        self.renderer = Renderer()
        self.renderer.initialize()

    def resizeGL(self, width, height):

        self.update()

    def paintGL(self):

        if self.renderer is None:
            glClear(
                GL_COLOR_BUFFER_BIT |
                GL_DEPTH_BUFFER_BIT
            )
            return

        self.renderer.render(
            self.scene,
            self.width(),
            self.height()
        )
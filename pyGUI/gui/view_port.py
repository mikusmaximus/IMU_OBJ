from PySide6.QtOpenGLWidgets import QOpenGLWidget

from OpenGL.GL import (
    glClearColor,
    glClear,
    glEnable,
    glViewport,
    glClearDepth,
    GL_COLOR_BUFFER_BIT,
    GL_DEPTH_BUFFER_BIT,
    GL_DEPTH_TEST
)


class Viewport(QOpenGLWidget):

    def __init__(self, parent=None):

        super().__init__(parent)

        self.setMinimumSize(500, 400)

    def initializeGL(self):

        # Set background color
        glClearColor(0.08, 0.09, 0.12, 1.0)

        # Enable depth testing
        glEnable(GL_DEPTH_TEST)

        glClearDepth(1.0)

    def resizeGL(self, width, height):

        # Update OpenGL viewport dimensions
        glViewport(0, 0, width, height)

    def paintGL(self):

        # Clear color and depth buffers
        glClear(
            GL_COLOR_BUFFER_BIT |
            GL_DEPTH_BUFFER_BIT
        )
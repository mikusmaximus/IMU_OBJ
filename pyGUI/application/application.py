from PySide6.QtWidgets import QApplication
from PySide6.QtGui import QSurfaceFormat

from gui.main_window import MainWindow
from application.controller import ApplicationController


class VisualizerApplication:

    def __init__(self, argv):

        # Configure OpenGL before creating QApplication
        surface_format = QSurfaceFormat()

        surface_format.setVersion(3, 3)
        surface_format.setProfile(
            QSurfaceFormat.OpenGLContextProfile.CoreProfile
        )
        surface_format.setDepthBufferSize(24)

        QSurfaceFormat.setDefaultFormat(surface_format)

        # Initialize Qt application
        self.qt_app = QApplication(argv)

        # Create main window
        self.main_window = MainWindow()

        # Initialize application controller
        self.controller = ApplicationController(self.main_window)

    def run(self):

        self.main_window.show()

        return self.qt_app.exec()
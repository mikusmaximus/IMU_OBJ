from PySide6.QtWidgets import (
    QMainWindow,
    QWidget,
    QHBoxLayout
)

from gui.view_port import Viewport
from gui.control_panel import ControlPanel
from gui.telemetry_panel import TelemetryPanel


class MainWindow(QMainWindow):

    def __init__(self):

        super().__init__()

        self.setWindowTitle("BNO085 IMU Visualizer")

        self.resize(1400, 850)
        self.setMinimumSize(1000, 650)

        # Central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        # Main layout
        layout = QHBoxLayout(central_widget)

        layout.setContentsMargins(8, 8, 8, 8)
        layout.setSpacing(8)

        # GUI components
        self.control_panel = ControlPanel()
        self.viewport = Viewport()
        self.telemetry_panel = TelemetryPanel()

        # Assemble layout
        layout.addWidget(self.control_panel)
        layout.addWidget(self.viewport, stretch=1)
        layout.addWidget(self.telemetry_panel)

        # ------------------------------------------
        # CAMERA CONTROL CONNECTIONS
        # ------------------------------------------

        self.control_panel.camera_parameters_submitted.connect(
            self.viewport.set_camera_parameters
        )

        self.control_panel.reset_camera_requested.connect(
            self.viewport.reset_camera
        )

        self.control_panel.speeds_changed.connect(
            self.viewport.set_movement_speeds
        )

        self.viewport.camera_changed.connect(
            lambda: self.control_panel.set_camera_values(
                self.viewport.camera
            )
        )

        # Initialize displayed camera values
        self.control_panel.set_camera_values(
            self.viewport.camera
        )

        # ------------------------------------------
        # DARK THEME
        # ------------------------------------------

        self.setStyleSheet("""
            QMainWindow {
                background-color: #181a20;
                color: #e0e0e0;
            }

            QWidget {
                color: #e0e0e0;
                font-family: Segoe UI;
                font-size: 10pt;
            }

            QGroupBox {
                border: 1px solid #383c46;
                border-radius: 5px;
                margin-top: 12px;
                padding: 10px;
                font-weight: bold;
            }

            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 4px;
            }

            QLabel {
                color: #bfc4ce;
            }

            QListWidget {
                background-color: #252a34;
                color: #e0e6ed;
                border: 1px solid #3b4252;
                border-radius: 5px;
                outline: none;
                padding: 4px;
            }

            QListWidget::item {
                padding: 6px;
                border-radius: 3px;
            }

            QListWidget::item:selected {
                background-color: #3d526e;
                color: #ffffff;
            }

            QListWidget::item:hover {
                background-color: #323b49;
            }

            QLineEdit, QDoubleSpinBox {
                background-color: #252a34;
                color: #e0e6ed;
                border: 1px solid #3b4252;
                border-radius: 4px;
                padding: 4px;
                selection-background-color: #3d526e;
            }

            QLineEdit:focus, QDoubleSpinBox:focus {
                border: 1px solid #6594c8;
            }

            QPushButton {
                background-color: #303846;
                color: #e0e6ed;
                border: 1px solid #465365;
                border-radius: 4px;
                padding: 6px;
            }

            QPushButton:hover {
                background-color: #3d526e;
            }

            QPushButton:pressed {
                background-color: #26364b;
            }
        """)
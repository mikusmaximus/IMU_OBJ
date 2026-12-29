from PySide6.QtCore import Signal
from PySide6.QtGui import QDoubleValidator
from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QGroupBox,
    QListWidget,
    QLineEdit,
    QDoubleSpinBox,
    QPushButton,
    QFormLayout
)

from graphics.camera import Camera


class ControlPanel(QWidget):

    camera_parameters_submitted = Signal(dict)
    speeds_changed = Signal(float, float, float)
    reset_camera_requested = Signal()

    def __init__(self, parent=None):

        super().__init__(parent)

        self.setMinimumWidth(200)
        self.setMaximumWidth(260)

        layout = QVBoxLayout(self)

        # ------------------------------------------
        # OBJECT MANAGEMENT
        # ------------------------------------------

        object_group = QGroupBox("Objects")
        object_layout = QVBoxLayout(object_group)

        self.object_list = QListWidget()
        object_layout.addWidget(self.object_list)

        # ------------------------------------------
        # CAMERA PARAMETERS
        # ------------------------------------------

        camera_group = QGroupBox("Camera")
        camera_layout = QVBoxLayout(camera_group)

        parameter_layout = QFormLayout()

        self.camera_fields = {}

        parameter_names = [
            "Focus X",
            "Focus Y",
            "Focus Z",
            "Radius",
            "Azimuth",
            "Elevation"
        ]

        for name in parameter_names:

            field = QLineEdit()
            field.setMaximumWidth(110)

            validator = QDoubleValidator(
                -1e12,
                1e12,
                8,
                field
            )

            field.setValidator(validator)

            field.editingFinished.connect(
                self.submit_camera_parameters
            )

            self.camera_fields[name] = field

            unit = "°" if name in ("Azimuth", "Elevation") else ""

            parameter_layout.addRow(
                f"{name} {unit}",
                field
            )

        camera_layout.addLayout(parameter_layout)

        # ------------------------------------------
        # MOVEMENT SPEEDS
        # ------------------------------------------

        speed_group = QGroupBox("Movement Speeds")
        speed_layout = QFormLayout(speed_group)

        self.angular_speed = self.create_speed_control(
            60.0, 0.1, 10000.0
        )

        self.zoom_speed = self.create_speed_control(
            2.0, 0.01, 1000.0
        )

        self.focus_speed = self.create_speed_control(
            2.0, 0.01, 1000.0
        )

        speed_layout.addRow(
            "Angular (°/s)",
            self.angular_speed
        )

        speed_layout.addRow(
            "Zoom (units/s)",
            self.zoom_speed
        )

        speed_layout.addRow(
            "Focus (units/s)",
            self.focus_speed
        )

        self.angular_speed.valueChanged.connect(
            self.emit_speeds
        )

        self.zoom_speed.valueChanged.connect(
            self.emit_speeds
        )

        self.focus_speed.valueChanged.connect(
            self.emit_speeds
        )

        camera_layout.addWidget(speed_group)

        # ------------------------------------------
        # RESET BUTTON
        # ------------------------------------------

        self.reset_button = QPushButton("Reset Camera")

        self.reset_button.clicked.connect(
            self.reset_camera_requested.emit
        )

        camera_layout.addWidget(self.reset_button)

        # ------------------------------------------
        # MAIN LAYOUT
        # ------------------------------------------

        layout.addWidget(object_group)
        layout.addWidget(camera_group)
        layout.addStretch()

    @staticmethod
    def create_speed_control(default, minimum, maximum):

        control = QDoubleSpinBox()

        control.setRange(minimum, maximum)
        control.setDecimals(2)
        control.setSingleStep(1.0)
        control.setValue(default)

        return control

    def submit_camera_parameters(self):

        try:

            values = {
                name: float(field.text())
                for name, field in self.camera_fields.items()
            }

            if values["Radius"] <= Camera.MIN_RADIUS:
                raise ValueError("Invalid radius")

            self.camera_parameters_submitted.emit(values)

        except (ValueError, TypeError):

            # Restore the displayed values if input is invalid
            self.camera_parameters_submitted.emit({})

    def set_camera_values(self, camera):

        values = {
            "Focus X": camera.focus[0],
            "Focus Y": camera.focus[1],
            "Focus Z": camera.focus[2],
            "Radius": camera.radius,
            "Azimuth": camera.phi_degrees,
            "Elevation": camera.theta_degrees
        }

        for name, value in values.items():

            field = self.camera_fields[name]

            # Do not overwrite a field currently being edited
            if field.hasFocus():
                continue

            field.setText(f"{value:.6g}")

    def emit_speeds(self):

        self.speeds_changed.emit(
            self.angular_speed.value(),
            self.zoom_speed.value(),
            self.focus_speed.value()
        )

    def set_objects(self, object_names):

        self.object_list.clear()
        self.object_list.addItems(object_names)
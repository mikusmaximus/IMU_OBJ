from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QGroupBox
)


class TelemetryPanel(QWidget):

    def __init__(self, parent=None):

        super().__init__(parent)

        self.setMinimumWidth(220)
        self.setMaximumWidth(280)

        layout = QVBoxLayout(self)

        # IMU connection status
        connection_group = QGroupBox("IMU Connection")
        connection_layout = QVBoxLayout(connection_group)

        connection_layout.addWidget(
            QLabel("Status: Disconnected")
        )

        # Quaternion telemetry
        quaternion_group = QGroupBox("Quaternion")
        quaternion_layout = QVBoxLayout(quaternion_group)

        quaternion_layout.addWidget(QLabel("W: --"))
        quaternion_layout.addWidget(QLabel("X: --"))
        quaternion_layout.addWidget(QLabel("Y: --"))
        quaternion_layout.addWidget(QLabel("Z: --"))

        # Gyroscope telemetry
        gyro_group = QGroupBox("Gyroscope")
        gyro_layout = QVBoxLayout(gyro_group)

        gyro_layout.addWidget(QLabel("X: --"))
        gyro_layout.addWidget(QLabel("Y: --"))
        gyro_layout.addWidget(QLabel("Z: --"))

        layout.addWidget(connection_group)
        layout.addWidget(quaternion_group)
        layout.addWidget(gyro_group)

        layout.addStretch()
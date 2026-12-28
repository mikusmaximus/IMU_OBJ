from PySide6.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QLabel,
    QGroupBox,
    QListWidget
)


class ControlPanel(QWidget):

    def __init__(self, parent=None):

        super().__init__(parent)

        self.setMinimumWidth(200)
        self.setMaximumWidth(260)

        layout = QVBoxLayout(self)

        # Object management
        object_group = QGroupBox("Objects")
        object_layout = QVBoxLayout(object_group)

        self.object_list = QListWidget()

        object_layout.addWidget(self.object_list)

        # Camera controls
        camera_group = QGroupBox("Camera")
        camera_layout = QVBoxLayout(camera_group)

        camera_layout.addWidget(
            QLabel("Camera controls")
        )

        layout.addWidget(object_group)
        layout.addWidget(camera_group)

        layout.addStretch()

    def set_objects(self, object_names):

        self.object_list.clear()

        self.object_list.addItems(object_names)
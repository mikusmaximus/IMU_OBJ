import numpy as np


class Object3D:

    def __init__(
        self,
        name,
        geometry,
        color=(0.2, 0.85, 1.0)
    ):

        self.name = name
        self.geometry = geometry

        self.position = np.zeros(3, dtype=np.float32)

        self.orientation = np.array(
            [1.0, 0.0, 0.0, 0.0],
            dtype=np.float32
        )

        self.color = np.asarray(
            color,
            dtype=np.float32
        )

        self.visible = True

    def set_position(self, position):

        self.position = np.asarray(
            position,
            dtype=np.float32
        )

    def set_orientation(self, quaternion):

        self.orientation = np.asarray(
            quaternion,
            dtype=np.float32
        )

    def set_color(self, color):

        self.color = np.asarray(
            color,
            dtype=np.float32
        )

    def set_visible(self, visible):

        self.visible = bool(visible)
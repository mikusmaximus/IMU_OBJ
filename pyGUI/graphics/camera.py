
import numpy as np


class Camera:

    MIN_RADIUS = 1e-4

    def __init__(
        self,
        focus=(0.0, 0.0, 0.0),
        radius=5.0,
        phi_degrees=0.0,
        theta_degrees=0.0
    ):

        self._focus = np.asarray(focus, dtype=np.float64)

        if self._focus.shape != (3,) or not np.all(np.isfinite(self._focus)):
            raise ValueError("Focus must contain three finite coordinates.")

        self._radius = 5.0
        self._phi = 0.0
        self._theta = 0.0

        self.set_radius(radius)
        self.set_angles_degrees(phi_degrees, theta_degrees)

    # --------------------------------------------------
    # CAMERA PARAMETERS
    # --------------------------------------------------

    @property
    def focus(self):
        return self._focus.copy()

    @property
    def radius(self):
        return self._radius

    @property
    def phi_radians(self):
        return self._phi

    @property
    def theta_radians(self):
        return self._theta

    @property
    def phi_degrees(self):
        return np.degrees(self._phi)

    @property
    def theta_degrees(self):
        return np.degrees(self._theta)

    def set_focus(self, focus):

        focus = np.asarray(focus, dtype=np.float64)

        if focus.shape != (3,) or not np.all(np.isfinite(focus)):
            raise ValueError("Focus must contain three finite coordinates.")

        self._focus = focus.copy()

    def translate_focus(self, displacement):

        displacement = np.asarray(
            displacement,
            dtype=np.float64
        )

        if displacement.shape != (3,) or not np.all(np.isfinite(displacement)):
            raise ValueError("Displacement must contain three finite coordinates.")

        self._focus += displacement

    def set_radius(self, radius):

        radius = float(radius)

        if not np.isfinite(radius) or radius <= self.MIN_RADIUS:
            raise ValueError(
                f"Camera radius must be greater than {self.MIN_RADIUS}."
            )

        self._radius = radius

    def set_angles_degrees(self, phi, theta):

        phi = float(phi)
        theta = float(theta)

        if not np.isfinite(phi) or not np.isfinite(theta):
            raise ValueError("Camera angles must be finite.")

        self._phi = np.radians(phi) % (2.0 * np.pi)

        self._theta = np.radians(
            np.clip(theta, -90.0, 90.0)
        )

    def orbit(self, delta_phi_degrees, delta_theta_degrees):

        delta_phi = float(delta_phi_degrees)
        delta_theta = float(delta_theta_degrees)

        if not np.isfinite(delta_phi) or not np.isfinite(delta_theta):
            raise ValueError("Orbit increments must be finite.")

        self._phi = (
            self._phi + np.radians(delta_phi)
        ) % (2.0 * np.pi)

        self._theta = np.clip(
            self._theta + np.radians(delta_theta),
            -np.pi / 2.0,
            np.pi / 2.0
        )

    # --------------------------------------------------
    # CAMERA GEOMETRY
    # --------------------------------------------------

    @property
    def position(self):

        cos_theta = np.cos(self._theta)

        offset = np.array([
            self._radius * cos_theta * np.sin(self._phi),
            -self._radius * cos_theta * np.cos(self._phi),
            self._radius * np.sin(self._theta)
        ])

        return self._focus + offset

    @property
    def right(self):

        return np.array([
            np.cos(self._phi),
            np.sin(self._phi),
            0.0
        ])

    @property
    def forward(self):

        cos_theta = np.cos(self._theta)

        return np.array([
            -cos_theta * np.sin(self._phi),
            cos_theta * np.cos(self._phi),
            -np.sin(self._theta)
        ])

    @property
    def up(self):

        return np.cross(
            self.right,
            self.forward
        )

    # --------------------------------------------------
    # VIEW MATRIX
    # --------------------------------------------------

    def view_matrix(self):

        camera_position = self.position

        right = self.right
        up = self.up
        forward = self.forward

        matrix = np.identity(4, dtype=np.float64)

        matrix[0, :3] = right
        matrix[1, :3] = up
        matrix[2, :3] = -forward

        matrix[0, 3] = -np.dot(right, camera_position)
        matrix[1, 3] = -np.dot(up, camera_position)
        matrix[2, 3] = np.dot(forward, camera_position)

        return matrix.astype(np.float32)

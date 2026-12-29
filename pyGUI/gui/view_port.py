from PySide6.QtCore import Qt, QTimer, QElapsedTimer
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
from graphics.camera import Camera

from PySide6.QtCore import Qt, QTimer, QElapsedTimer, Signal

class Viewport(QOpenGLWidget):

    camera_changed = Signal()

    def __init__(self, parent=None):

        super().__init__(parent)

        self.setMinimumSize(500, 400)

        # Allow viewport to receive keyboard input
        self.setFocusPolicy(Qt.StrongFocus)

        self.scene = Scene()
        self.camera = Camera()

        self.renderer = None

        # ------------------------------------------
        # CAMERA MOVEMENT SPEEDS
        # ------------------------------------------

        self.angular_speed = 60.0       # degrees / second
        self.zoom_speed = 2.0           # units / second
        self.focus_speed = 2.0          # units / second

        # ------------------------------------------
        # KEYBOARD INPUT
        # ------------------------------------------

        self.held_keys = set()

        # ------------------------------------------
        # NON-BLOCKING UPDATE TIMER
        # ------------------------------------------

        self.update_timer = QTimer(self)
        self.update_timer.setInterval(16)
        self.update_timer.timeout.connect(
            self.update_camera
        )

        self.elapsed_timer = QElapsedTimer()
        self.elapsed_timer.start()

        self.update_timer.start()

    # ----------------------------------------------
    # OPENGL
    # ----------------------------------------------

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

        device_pixel_ratio = self.devicePixelRatioF()

        framebuffer_width = round(self.width() * device_pixel_ratio)
        framebuffer_height = round(self.height() * device_pixel_ratio)

        self.renderer.render(
            self.scene,
            self.camera,
            framebuffer_width,
            framebuffer_height
        )

    # ----------------------------------------------
    # KEYBOARD EVENTS
    # ----------------------------------------------

    def keyPressEvent(self, event):

        if event.isAutoRepeat():
            event.accept()
            return

        key = event.key()

        if key in self.camera_keys():

            self.held_keys.add(key)
            event.accept()
            return

        super().keyPressEvent(event)

    def keyReleaseEvent(self, event):

        if event.isAutoRepeat():
            event.accept()
            return

        key = event.key()

        self.held_keys.discard(key)

        event.accept()

    def focusOutEvent(self, event):

        # Prevent keys remaining held after focus loss
        self.held_keys.clear()

        super().focusOutEvent(event)

    def mousePressEvent(self, event):

        # Clicking the viewport gives it keyboard focus
        self.setFocus()

        super().mousePressEvent(event)

    @staticmethod
    def camera_keys():

        return {
            Qt.Key_Up,
            Qt.Key_Down,
            Qt.Key_Left,
            Qt.Key_Right,
            Qt.Key_I,
            Qt.Key_O,
            Qt.Key_W,
            Qt.Key_S,
            Qt.Key_A,
            Qt.Key_D,
            Qt.Key_Q,
            Qt.Key_E
        }

    # ----------------------------------------------
    # CAMERA UPDATE
    # ----------------------------------------------

    def update_camera(self):

        # Calculate elapsed time
        delta_time = self.elapsed_timer.restart() / 1000.0

        if delta_time <= 0.0:
            return

        # Avoid excessive movement after a long pause
        delta_time = min(delta_time, 0.1)

        keys = self.held_keys

        if not keys:
            return

        # ------------------------------------------
        # ANGULAR MOVEMENT
        # ------------------------------------------

        delta_phi = 0.0
        delta_theta = 0.0

        if Qt.Key_Left in keys:
            delta_phi -= self.angular_speed * delta_time

        if Qt.Key_Right in keys:
            delta_phi += self.angular_speed * delta_time

        if Qt.Key_Up in keys:
            delta_theta += self.angular_speed * delta_time

        if Qt.Key_Down in keys:
            delta_theta -= self.angular_speed * delta_time

        if delta_phi != 0.0 or delta_theta != 0.0:

            self.camera.orbit(
                delta_phi,
                delta_theta
            )

        # ------------------------------------------
        # ZOOM
        # ------------------------------------------

        radius_change = 0.0

        if Qt.Key_I in keys:
            radius_change -= self.zoom_speed * delta_time

        if Qt.Key_O in keys:
            radius_change += self.zoom_speed * delta_time

        if radius_change != 0.0:

            new_radius = max(
                self.camera.MIN_RADIUS,
                self.camera.radius + radius_change
            )

            # Avoid setting the radius exactly at its minimum
            new_radius = max(
                new_radius,
                self.camera.MIN_RADIUS * 1.01
            )

            self.camera.set_radius(new_radius)

        # ------------------------------------------
        # GLOBAL FOCUS TRANSLATION
        # ------------------------------------------

        displacement = [
            0.0,
            0.0,
            0.0
        ]

        # X axis
        if Qt.Key_D in keys:
            displacement[0] += self.focus_speed * delta_time

        if Qt.Key_A in keys:
            displacement[0] -= self.focus_speed * delta_time

        # Y axis
        if Qt.Key_Q in keys:
            displacement[1] += self.focus_speed * delta_time

        if Qt.Key_E in keys:
            displacement[1] -= self.focus_speed * delta_time

        # Z axis
        if Qt.Key_W in keys:
            displacement[2] += self.focus_speed * delta_time

        if Qt.Key_S in keys:
            displacement[2] -= self.focus_speed * delta_time

        if any(value != 0.0 for value in displacement):

            self.camera.translate_focus(displacement)

        # Notify GUI and request a new frame
        self.camera_changed.emit()
        self.update()

    # ----------------------------------------------
    # CAMERA GUI INTERFACE
    # ----------------------------------------------

    def set_camera_parameters(self, values):

        if not values:
            self.camera_changed.emit()
            return

        try:

            self.camera.set_focus([
                values["Focus X"],
                values["Focus Y"],
                values["Focus Z"]
            ])

            self.camera.set_radius(
                values["Radius"]
            )

            self.camera.set_angles_degrees(
                values["Azimuth"],
                values["Elevation"]
            )

            self.camera_changed.emit()
            self.update()

        except (ValueError, KeyError):

            self.camera_changed.emit()

    def reset_camera(self):

        self.camera.set_focus((0.0, 0.0, 0.0))
        self.camera.set_radius(5.0)
        self.camera.set_angles_degrees(0.0, 0.0)

        self.camera_changed.emit()
        self.update()

    def set_movement_speeds(
        self,
        angular_speed,
        zoom_speed,
        focus_speed
    ):

        self.angular_speed = angular_speed
        self.zoom_speed = zoom_speed
        self.focus_speed = focus_speed
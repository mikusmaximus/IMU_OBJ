from pathlib import Path

from geometry_loader.obj_loader import OBJLoader
from graphics.object3D import Object3D


class ApplicationController:

    def __init__(self, main_window):

        self.main_window = main_window

        self.load_test_object()

    def load_test_object(self):

        project_root = Path(__file__).resolve().parents[2]

        obj_path = (
            project_root /
            "pyGUI" /
            "assets" /
            "objects" /
            "cube.obj"
        )

        geometry = OBJLoader.load(obj_path)

        cube = Object3D(
            name="Test Cube",
            geometry=geometry
        )

        self.main_window.viewport.scene.add_object(cube)

        # Request viewport refresh
        self.main_window.viewport.update()

        self.main_window.control_panel.set_objects(
            list(self.main_window.viewport.scene.objects.keys())
        )
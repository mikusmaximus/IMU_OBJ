class ApplicationController:

    def __init__(self, main_window):

        self.main_window = main_window

        # Future responsibilities:
        # - Coordinate GUI and graphics engine
        # - Process incoming IMU telemetry
        # - Update scene objects
        # - Manage application state
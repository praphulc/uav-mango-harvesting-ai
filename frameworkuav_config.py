import logging

# Centralized hardware, sensor, and navigation configuration
CONFIG = {
    "sensors": {
        "ultrasonic": {
            "front": {},
            "back": {},
            "left": {},
            "right": {},
        },
        "lidar": {
            "port": "/dev/serial1",
            "baudrate": 115200,
        },
        "gps": {
            "port": "/dev/serial0",
            "baudrate": 9600,
        },
    },
    "camera": {
        "resolution": (640, 480),
        "fps": 30,
    },
    "navigation": {
        "safe_distance": 1500,
        "max_speed": 2.0,
    },
}


class UAVMissionController:
    """Modular mission controller for perception-driven UAV navigation."""

    def __init__(self, object_detector, path_planner, navigator):
        self.od = object_detector
        self.path_planner = path_planner
        self.navigator = navigator
        self.mission_state = "SEARCH"

    def detect_mango(self) -> bool:
        """Return True if at least one Mango (Class ID 0) is detected."""
        detections = self.od.detections
        return any(d[5] == 0 for d in detections)

    def update_mission_state(self) -> str:
        """Transition between SEARCH and NAVIGATE based on target detection."""
        if self.detect_mango():
            self.mission_state = "NAVIGATE"
        else:
            self.mission_state = "SEARCH"
        return self.mission_state

    def navigate_to_target(self, gps_position, target_position) -> None:
        """Compute a collision-free path using hybrid A*/RRT* planning."""
        path = self.path_planner.hybrid_plan(gps_position, target_position)
        if path:
            self.navigator.follow_path(path)
        else:
            logging.warning("No safe path available")

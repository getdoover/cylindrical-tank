from pydoover.docker import run_app

from .application import CylindricalTankApplication
from .app_config import CylindricalTankConfig

def main():
    """
    Run the application.
    """
    run_app(CylindricalTankApplication(config=CylindricalTankConfig()))

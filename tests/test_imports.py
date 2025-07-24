"""
Basic tests for an application.

This ensures all modules are importable and that the config is valid.
"""

def test_import_app():
    from cylindrical_tank.application import CylindricalTankApplication
    assert CylindricalTankApplication

def test_config():
    from cylindrical_tank.app_config import CylindricalTankConfig

    config = CylindricalTankConfig()
    assert isinstance(config.to_dict(), dict)

def test_ui():
    from cylindrical_tank.app_ui import CylindricalTankUI
    assert CylindricalTankUI

def test_state():
    from cylindrical_tank.app_state import CylindricalTankState
    assert CylindricalTankState
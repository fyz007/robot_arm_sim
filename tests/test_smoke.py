"""Smoke tests: the package imports and the SO-101 pick-cube env builds."""
import pytest


def test_import():
    import mujoco_playground  # noqa: F401
    import robot_arm_sim  # noqa: F401


@pytest.mark.slow
def test_env_builds():
    from mujoco_playground.rl import env_registry

    env = env_registry.get("SO101PickCube").env_builder(nworld=1, device="cpu")
    env.reset()
    measurements = env.device_layer.get_measurements()

    assert "object/xpos" in measurements
    assert "target/mocap_pos" in measurements
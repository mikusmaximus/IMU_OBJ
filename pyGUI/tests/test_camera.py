
import numpy as np
import pytest

from graphics.camera import Camera


def test_default_camera():

    camera = Camera()

    np.testing.assert_allclose(
        camera.focus,
        [0.0, 0.0, 0.0]
    )

    np.testing.assert_allclose(
        camera.position,
        [0.0, -5.0, 0.0],
        atol=1e-6
    )


def test_camera_spherical_position():

    camera = Camera(
        radius=10.0,
        phi_degrees=90.0,
        theta_degrees=0.0
    )

    np.testing.assert_allclose(
        camera.position,
        [10.0, 0.0, 0.0],
        atol=1e-6
    )


def test_camera_elevation():

    camera = Camera(
        radius=5.0,
        theta_degrees=90.0
    )

    np.testing.assert_allclose(
        camera.position,
        [0.0, 0.0, 5.0],
        atol=1e-6
    )


def test_camera_pole_basis_is_valid():

    for elevation in [-90.0, 90.0]:

        camera = Camera(theta_degrees=elevation)

        assert np.all(np.isfinite(camera.right))
        assert np.all(np.isfinite(camera.up))
        assert np.all(np.isfinite(camera.forward))

        np.testing.assert_allclose(
            np.linalg.norm(camera.right),
            1.0,
            atol=1e-6
        )

        np.testing.assert_allclose(
            np.linalg.norm(camera.up),
            1.0,
            atol=1e-6
        )

        np.testing.assert_allclose(
            np.linalg.norm(camera.forward),
            1.0,
            atol=1e-6
        )


def test_focus_translation():

    camera = Camera()

    camera.translate_focus([1.0, 2.0, 3.0])

    np.testing.assert_allclose(
        camera.focus,
        [1.0, 2.0, 3.0]
    )

    np.testing.assert_allclose(
        camera.position,
        [1.0, -3.0, 3.0]
    )


def test_orbit():

    camera = Camera()

    camera.orbit(90.0, 30.0)

    assert camera.phi_degrees == pytest.approx(90.0)
    assert camera.theta_degrees == pytest.approx(30.0)


def test_elevation_clamping():

    camera = Camera()

    camera.set_angles_degrees(0.0, 120.0)

    assert camera.theta_degrees == pytest.approx(90.0)

    camera.orbit(0.0, -200.0)

    assert camera.theta_degrees == pytest.approx(-90.0)


def test_radius_validation():

    camera = Camera()

    with pytest.raises(ValueError):
        camera.set_radius(0.0)

    with pytest.raises(ValueError):
        camera.set_radius(-5.0)


def test_invalid_focus():

    camera = Camera()

    with pytest.raises(ValueError):
        camera.set_focus([1.0, 2.0])

    with pytest.raises(ValueError):
        camera.set_focus([1.0, np.nan, 3.0])


def test_view_matrix_is_finite():

    camera = Camera(
        focus=[1.0, 2.0, 3.0],
        radius=8.0,
        phi_degrees=45.0,
        theta_degrees=90.0
    )

    matrix = camera.view_matrix()

    assert matrix.shape == (4, 4)
    assert np.all(np.isfinite(matrix))

import numpy as np
from scipy.integrate import dblquad


def rect_surface_solid_angle(x_1, x_2, y_1, y_2, Z):
    omega = lambda y, x: Z / (x**2 + y**2 + Z**2)**(3/2)
    return dblquad(omega, x_1, x_2, y_1, y_2)


def rect_surface_angle_factor(x_1, x_2, y_1, y_2, Z):
    return rect_surface_solid_angle(x_1, x_2, y_1, y_2, Z)[0] / (4 * np.pi)


def total_angle_factor(L, H, x_point, y_point, Z):
    """
    Calculate the total angle factor between a point and a vertical rectangular wall. The origin of the wall is defined as the bottom left corner.

    Parameters
    ----------
    L : float
        Wall length in the horizontal (x) direction [m].
    H : float
        Wall height in the vertical (y) direction [m].
    x_point : float
        Horizontal coordinate of the evaluation point relative to the wall origin [m].
    y_point : float
        Vertical coordinate of the evaluation point relative to the wall origin [m].
    Z : float
        Perpindicular distance from the evaluation point to the wall surface [m].

    Returns
    -------
    float
        Total angle factor between the point and the wall [-].
    """

    return rect_surface_angle_factor(-x_point, L - x_point, -y_point, H - y_point, Z)
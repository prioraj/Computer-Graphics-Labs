import numpy as np


def rotation_x(angle):
    r = np.radians(angle)
    return np.array([
        [1, 0, 0, 0],
        [0, np.cos(r), -np.sin(r), 0],
        [0, np.sin(r), np.cos(r), 0],
        [0, 0, 0, 1],
    ])


def rotation_y(angle):
    r = np.radians(angle)
    return np.array([
        [np.cos(r), 0, np.sin(r), 0],
        [0, 1, 0, 0],
        [-np.sin(r), 0, np.cos(r), 0],
        [0, 0, 0, 1],
    ])


def rotation_z(angle):
    r = np.radians(angle)
    return np.array([
        [np.cos(r), -np.sin(r), 0, 0],
        [np.sin(r), np.cos(r), 0, 0],
        [0, 0, 1, 0],
        [0, 0, 0, 1],
    ])


point = np.array([1.0, 2.0, 3.0, 1.0])
composite = rotation_z(30) @ rotation_y(45) @ rotation_x(60)
rotated = composite @ point
print("Original:", point[:3])
print("Rotated (Rz * Ry * Rx):", np.round(rotated[:3], 4))

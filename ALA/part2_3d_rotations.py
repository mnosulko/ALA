import numpy as np
import matplotlib.pyplot as plt


def Rx(theta):
    return np.array([
        [1, 0, 0],
        [0, np.cos(theta), -np.sin(theta)],
        [0, np.sin(theta),  np.cos(theta)]
    ])

def Ry(theta):
    return np.array([
        [np.cos(theta), 0, np.sin(theta)],
        [0, 1, 0],
        [-np.sin(theta), 0, np.cos(theta)]
    ])

def Rz(theta):
    return np.array([
        [np.cos(theta), -np.sin(theta), 0],
        [np.sin(theta),  np.cos(theta), 0],
        [0, 0, 1]
    ])


def get_airplane():
    try:
        with open('airplane_0001.off', 'r') as f:
            if f.readline().strip() != 'OFF':
                raise ValueError('Not a valid OFF file')
            n_verts, n_faces, _ = map(int, f.readline().split())
            verts = [list(map(float, f.readline().split())) for _ in range(n_verts)]
        return np.array(verts).T
    except:
        np.random.seed(0)
        return np.random.rand(3, 500) * 300 - 150

# TASK 3
def task3():
    airplane = get_airplane()
    theta = np.pi / 4  # 45°

    Rx_m = Rx(theta)
    Ry_m = Ry(theta)
    Rz_m = Rz(theta)

    print("\n TASK 3")
    print("Rx (обертання навколо X):\n", np.round(Rx_m, 4))
    print("\nRy (обертання навколо Y):\n", np.round(Ry_m, 4))
    print("\nRz (обертання навколо Z):\n", np.round(Rz_m, 4))

    rot_x = Rx_m @ airplane
    rot_y = Ry_m @ airplane
    rot_z = Rz_m @ airplane

    fig = plt.figure(figsize=(24, 6))
    titles = ['Original', 'Rotation 45° about X-axis', 'Rotation 45° about Y-axis', 'Rotation 45° about Z-axis']
    data = [airplane, rot_x, rot_y, rot_z]
    colors = ['gray', 'r', 'g', 'b']

    for i in range(4):
        ax = fig.add_subplot(1, 4, i + 1, projection='3d')
        ax.scatter(data[i][0], data[i][1], data[i][2], s=2, c=colors[i])
        ax.set_xlim(-150, 150)
        ax.set_ylim(-150, 150)
        ax.set_zlim(-150, 150)
        ax.set_title(titles[i])
        ax.set_xlabel('x')
        ax.set_ylabel('y')
        ax.set_zlabel('z')
        ax.view_init(20, -60)

    plt.tight_layout()
    plt.show()

# TASK 4
def task4_local():
    airplane = get_airplane()

    x = np.pi / 4
    y = np.pi / 3
    z = np.pi / 2

    R1 = Rz(z) @ Ry(y) @ Rx(x)   # X→Y→Z
    R2 = Ry(y) @ Rx(x) @ Rz(z)   # Z→X→Y
    R3 = Rx(x) @ Rz(z) @ Ry(y)   # Y→Z→X

    print("\n TASK 4")
    print("\nR_X→Y→Z = Rz * Ry * Rx:\n", np.round(R1, 4))
    print("\nR_Z→X→Y = Ry * Rx * Rz:\n", np.round(R2, 4))
    print("\nR_Y→Z→X = Rx * Rz * Ry:\n", np.round(R3, 4))

    def rotate_XYZ(model):
        m = Rx(x) @ model
        m = Ry(y) @ m
        m = Rz(z) @ m
        return m

    def rotate_ZXY(model):
        m = Rz(z) @ model
        m = Rx(x) @ m
        m = Ry(y) @ m
        return m

    def rotate_YZX(model):
        m = Ry(y) @ model
        m = Rz(z) @ m
        m = Rx(x) @ m
        return m

    combo1 = rotate_XYZ(airplane)
    combo2 = rotate_ZXY(airplane)
    combo3 = rotate_YZX(airplane)

    fig = plt.figure(figsize=(18, 6))
    titles = ['X→Y→Z', 'Z→X→Y', 'Y→Z→X']
    colors = ['r', 'g', 'b']
    data = [combo1, combo2, combo3]

    for i in range(3):
        ax = fig.add_subplot(1, 3, i + 1, projection='3d')
        ax.scatter(data[i][0], data[i][1], data[i][2], s=2, c=colors[i])
        ax.set_xlim(-150, 150)
        ax.set_ylim(-150, 150)
        ax.set_zlim(-150, 150)
        ax.set_title(titles[i])
        ax.set_xlabel('x')
        ax.set_ylabel('y')
        ax.set_zlabel('z')
        ax.view_init(20, -60)

    plt.tight_layout()
    plt.show()


if __name__ == '__main__':
    print('Running Task 3...')
    task3()

    print('\nRunning Task 4...')
    task4_local()

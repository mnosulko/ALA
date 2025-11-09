import numpy as np
import matplotlib.pyplot as plt

lynx = np.array([
[209.70, 368.42], [157.63, 332.16], [118.82, 284.21], [80.95, 224.56],
[43.08, 244.44], [20.36, 266.67], [-4.26, 293.57], [2.37, 263.16],
[-20.36, 292.40], [-39.29, 299.42], [-21.30, 259.65], [-50.65, 267.84],
[-39.29, 242.11], [-55.38, 240.94], [-100.83, 300.58], [-149.11, 345.03],
[-172.78, 361.40], [-189.82, 300.58], [-192.66, 225.73], [-181.30, 145.03],
[-168.05, 104.09], [-184.14, 66.67], [-186.98, 31.58], [-183.20, 3.51],
[-208.76, -4.68], [-197.40, -29.24], [-182.25, -44.44], [-203.08, -43.27],
[-172.78, -92.40], [-131.12, -126.32], [-101.78, -147.37], [-74.32, -163.74],
[-110.30, -224.56], [-143.43, -287.72], [-161.42, -240.94], [-282.60, -221.05],
[-388.64, -205.85], [-370.65, -301.75], [-339.41, -397.66], [18.46, -397.66],
[345.09, -400.00], [359.29, -378.95], [367.81, -342.69], [346.98, -362.57],
[363.08, -302.92], [357.40, -243.27], [348.88, -266.67], [336.57, -201.17],
[290.18, -135.67], [240.00, -118.13], [258.93, -164.91], [257.99, -228.07],
[252.31, -271.35], [256.09, -333.33], [247.57, -359.06], [230.53, -307.60],
[194.56, -238.60], [160.47, -181.29], [120.71, -149.71], [165.21, -132.16],
[201.18, -100.58], [183.20, -99.42], [221.07, -73.68], [253.25, -24.56],
[222.01, -23.39], [251.36, -1.17], [262.72, 24.56], [234.32, 25.73],
[214.44, 42.11], [202.13, 60.82], [220.12, 101.75], [234.32, 160.23],
[240.00, 230.41], [232.43, 316.96]
])

def stretch(X, a, b):
    return np.array([[a, 0], [0, b]]) @ X.T

def shear(X, a, b):
    return np.array([[1, a], [b, 1]]) @ X.T

def reflection(X, a, b):
    denom = a**2 + b**2
    A = (1 / denom) * np.array([[a**2 - b**2, 2*a*b],
                                [2*a*b, b**2 - a**2]])
    return A @ X.T

def rotation(X, theta):
    return np.array([[np.cos(theta), -np.sin(theta)],
                     [np.sin(theta),  np.cos(theta)]]) @ X.T


def plot_axes(ax):
    ax.axhline(0, color='gray', lw=0.8)
    ax.axvline(0, color='gray', lw=0.8)
    ax.set_xlim(-450,450); ax.set_ylim(-450,450)
    ax.set_aspect('equal'); ax.axis('off')

# TASK 1
if __name__ == "__main__":
    transforms = [
        ("Stretch (1.5, 0.7)", stretch, (1.5, 0.7), "cornflowerblue"),
        ("Shear (0.5, 0)", shear, (0.5, 0), "lightcoral"),
        ("Reflection (line y=x)", reflection, (1, 1), "lightgreen"),
        ("Rotation (45°)", rotation, (np.deg2rad(45),), "plum")
    ]

    fig, axes = plt.subplots(2, 2, figsize=(10, 9))
    for ax, (title, f, args, color) in zip(axes.ravel(), transforms):
        Y = f(lynx, *args).T
        plot_axes(ax)
        ax.fill(lynx[:,0], lynx[:,1], color='lightgray', label='Original')
        ax.fill(Y[:,0], Y[:,1], color=color, alpha=0.8, label='Transformed')
        ax.set_title(title, fontsize=11)
        ax.legend()
    plt.tight_layout()
    plt.show()

# TASK 2
def compose(X, seq):
    res = X.copy()
    mats = []
    for func, args in seq:
        res = func(res, *args).T
        mats.append(res)
    return res

if __name__ == "__main__":
    theta = np.deg2rad(30)
    combos = [
        ("Stretch → Shear → Rotation", [(stretch,(1.5,0.7)), (shear,(0.5,0)), (rotation,(theta,))]),
        ("Rotation → Shear → Stretch", [(rotation,(theta,)), (shear,(0.5,0)), (stretch,(1.5,0.7))]),
        ("Shear → Rotation → Stretch", [(shear,(0.5,0)), (rotation,(theta,)), (stretch,(1.5,0.7))])
    ]

    fig, axes = plt.subplots(1, 3, figsize=(14, 5))
    for ax, (title, seq) in zip(axes, combos):
        Y = compose(lynx, seq)
        plot_axes(ax)
        ax.fill(lynx[:,0], lynx[:,1], color='lightgray', label='Original')
        ax.fill(Y[:,0], Y[:,1], color='paleturquoise', alpha=0.8, label='Transformed')
        ax.set_title(title, fontsize=10)
        ax.legend()
    plt.tight_layout()
    plt.show()

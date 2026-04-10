'''
import numpy as np

def ring_potential_point(x: float, y: float, z: float, a: float = 1.0, q: float = 1.0, n_phi: int = 720) -> float:
    # TODO C1: 用离散积分计算单点电势
    raise NotImplementedError("TODO C1")


def ring_potential_grid(y_grid, z_grid, x0: float = 0.0, a: float = 1.0, q: float = 1.0, n_phi: int = 720):
    # TODO C2: 在 yz 网格上计算电势矩阵
    raise NotImplementedError("TODO C2")


def axis_potential_analytic(z: float, a: float = 1.0, q: float = 1.0) -> float:
    return q / np.sqrt(a * a + z * z)
'''

import numpy as np
import matplotlib.pyplot as plt


def ring_potential_point(x: float, y: float, z: float, a: float = 1.0, q: float = 1.0, n_phi: int = 720) -> float:
    # TODO C1: 用离散积分计算单点电势
    # 将 0 到 2*pi 分割为 n_phi 个区间
    phi = np.linspace(0, 2 * np.pi, n_phi, endpoint=False)
    dphi = 2 * np.pi / n_phi

    # 环上电荷元的坐标
    ring_x = a * np.cos(phi)
    ring_y = a * np.sin(phi)
    ring_z = 0.0

    # 引入一个极小的常数避免恰好在环上时发生除零错误 (数值稳定)
    eps = 1e-12
    dist = np.sqrt((x - ring_x) ** 2 + (y - ring_y) ** 2 + (z - ring_z) ** 2 + eps)

    # 离散求和：对应积分公式
    V = (q / (2 * np.pi)) * np.sum(1.0 / dist) * dphi
    return V


def ring_potential_grid(y_grid, z_grid, x0: float = 0.0, a: float = 1.0, q: float = 1.0, n_phi: int = 720):
    # TODO C2: 在 yz 网格上计算电势矩阵
    phi = np.linspace(0, 2 * np.pi, n_phi, endpoint=False)
    dphi = 2 * np.pi / n_phi

    # 将 phi 扩展维度为 (n_phi, 1, 1) 以利用 Numpy 的广播机制 (Broadcasting)
    phi = phi[:, np.newaxis, np.newaxis]

    ring_x = a * np.cos(phi)
    ring_y = a * np.sin(phi)
    ring_z = 0.0

    eps = 1e-12
    # x0 是标量，y_grid 和 z_grid 是二维网格
    dist = np.sqrt((x0 - ring_x) ** 2 + (y_grid - ring_y) ** 2 + (z_grid - ring_z) ** 2 + eps)

    # 沿着 phi 所在的第 0 轴进行累加积分
    V_grid = (q / (2 * np.pi)) * np.sum(1.0 / dist, axis=0) * dphi
    return V_grid


def axis_potential_analytic(z: float, a: float = 1.0, q: float = 1.0) -> float:
    return q / np.sqrt(a * a + z * z)


# ==========================================
# 下方为用于生成“结果图”的绘图脚本，可放在同一文件末尾运行
# ==========================================
if __name__ == "__main__":
    # 1. 创建 yz 平面的网格
    y = np.linspace(-3, 3, 200)
    z = np.linspace(-3, 3, 200)
    y_grid, z_grid = np.meshgrid(y, z)

    # 2. 计算电势分布
    V_grid = ring_potential_grid(y_grid, z_grid, x0=0.0, a=1.0, q=1.0)

    # 3. 计算电场 (E = -grad V)
    dy = y[1] - y[0]
    dz = z[1] - z[0]
    # 注意 np.gradient 返回值顺序对应轴的顺序 (axis 0 为 z, axis 1 为 y)
    Ez, Ey = np.gradient(-V_grid, dz, dy)

    # 4. 可视化绘图
    plt.figure(figsize=(8, 6), dpi=120)

    # 等势线图 (截断高电势，方便观察整体形状)
    v_max = 5.0
    levels = np.linspace(0.1, v_max, 25)
    contour = plt.contour(y_grid, z_grid, np.clip(V_grid, 0, v_max), levels=levels, cmap='plasma')
    plt.clabel(contour, inline=True, fontsize=8)

    # 电场线流线图
    plt.streamplot(y_grid, z_grid, Ey, Ez, color='white', linewidth=0.8, density=1.2, arrowsize=1.5)

    # 标记圆环与 yz 平面的交点 (电荷位置)
    plt.plot([1.0, -1.0], [0.0, 0.0], 'ro', markersize=8, label='Ring Cross Section')

    plt.xlabel('y')
    plt.ylabel('z')
    plt.title('Electric Potential and Field of a Charged Ring (yz-plane)')
    plt.axis('equal')
    plt.legend(loc='upper right')

    # 保存结果图 (对应作业要求的至少一张图)
    plt.savefig('ring_potential_result.png')
    plt.show()
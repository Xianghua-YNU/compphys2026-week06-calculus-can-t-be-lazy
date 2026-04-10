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
'''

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

    # 修复点：动态调整 phi 的形状，使其能够与 y_grid/z_grid 广播
    # 我们把 phi 放在最后一位，或者利用 reshape 灵活处理
    # 这里的关键是确保 phi 的维度加在最前面，且不强制锁定网格必须是二维
    phi_reshaped = phi.reshape(-1, 1, 1) if np.ndim(y_grid) >= 1 else phi

    ring_x = a * np.cos(phi_reshaped)
    ring_y = a * np.sin(phi_reshaped)
    ring_z = 0.0

    eps = 1e-12
    # 计算距离
    dist = np.sqrt((x0 - ring_x) ** 2 + (y_grid - ring_y) ** 2 + (z_grid - ring_z) ** 2 + eps)

    # 沿着 phi 所在的轴（即第一轴，axis=0）求和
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
'''

'''
def ring_potential_point(x: float, y: float, z: float, a: float = 1.0, q: float = 1.0, n_phi: int = 720) -> float:
    # TODO C1: 用离散积分计算单点电势
    phi = np.linspace(0, 2 * np.pi, n_phi, endpoint=False)
    dphi = 2 * np.pi / n_phi

    # 环上电荷元的坐标
    ring_x = a * np.cos(phi)
    ring_y = a * np.sin(phi)
    ring_z = 0.0

    eps = 1e-12
    dist = np.sqrt((x - ring_x) ** 2 + (y - ring_y) ** 2 + (z - ring_z) ** 2 + eps)

    # 离散求和
    V = (q / (2 * np.pi)) * np.sum(1.0 / dist) * dphi
    return V


def ring_potential_grid(y_grid, z_grid, x0: float = 0.0, a: float = 1.0, q: float = 1.0, n_phi: int = 720):
    # TODO C2: 在 yz 网格上计算电势矩阵
    y_grid = np.asanyarray(y_grid)
    z_grid = np.asanyarray(z_grid)

    phi = np.linspace(0, 2 * np.pi, n_phi, endpoint=False)
    dphi = 2 * np.pi / n_phi

    # 【修复关键】：根据输入网格的维度动态增加 phi 的维度
    # 如果 y_grid 是 1D (shape: N,), 则 phi 变为 (n_phi, 1)
    # 如果 y_grid 是 2D (shape: H, W), 则 phi 变为 (n_phi, 1, 1)
    phi_dims = (n_phi,) + (1,) * y_grid.ndim
    phi_reshaped = phi.reshape(phi_dims)

    ring_x = a * np.cos(phi_reshaped)
    ring_y = a * np.sin(phi_reshaped)
    ring_z = 0.0

    eps = 1e-12
    # 此时维度完全匹配，可以进行广播运算
    dist = np.sqrt((x0 - ring_x) ** 2 + (y_grid - ring_y) ** 2 + (z_grid - ring_z) ** 2 + eps)

    # 沿着 phi 的轴（即第 0 轴）求和
    V_grid = (q / (2 * np.pi)) * np.sum(1.0 / dist, axis=0) * dphi
    return V_grid


def axis_potential_analytic(z: float, a: float = 1.0, q: float = 1.0) -> float:
    return q / np.sqrt(a * a + z * z)


if __name__ == "__main__":
    # 1. 生成 yz 平面的网格
    y = np.linspace(-3, 3, 200)
    z = np.linspace(-3, 3, 200)
    y_grid, z_grid = np.meshgrid(y, z)

    # 2. 计算电势分布
    V_grid = ring_potential_grid(y_grid, z_grid, x0=0.0, a=1.0, q=1.0)

    # 3. 计算电场 (E = -grad V)
    dy, dz = y[1] - y[0], z[1] - z[0]
    Ez, Ey = np.gradient(-V_grid, dz, dy)

    # 4. 可视化绘图
    plt.figure(figsize=(8, 6), dpi=100)

    # 绘制等势线
    v_max = 5.0
    levels = np.linspace(0.1, v_max, 25)
    plt.contour(y_grid, z_grid, np.clip(V_grid, 0, v_max), levels=levels, cmap='plasma')

    # 绘制电场线 (删掉报错的 alpha 参数)
    # 如果你还想要灰色，可以直接用字符串 'gray'
    plt.streamplot(y_grid, z_grid, Ey, Ez, color='gray', density=1.2)

    # 标记圆环位置
    plt.plot([1.0, -1.0], [0.0, 0.0], 'ro', markersize=8, label='Ring Section')

    plt.xlabel('y')
    plt.ylabel('z')
    plt.title('Ring Potential & Electric Field')
    plt.legend()
    plt.axis('equal')

    # 保存并展示
    plt.savefig('ring_potential_result.png')
    plt.show()
'''
'''
import numpy as np
import matplotlib.pyplot as plt


def ring_potential_point(x: float, y: float, z: float, a: float = 1.0, q: float = 1.0, n_phi: int = 720) -> float:
    # TODO C1: 用离散积分计算单点电势
    phi = np.linspace(0, 2 * np.pi, n_phi, endpoint=False)
    dphi = 2 * np.pi / n_phi

    # 圆环上电荷元的坐标
    ring_x = a * np.cos(phi)
    ring_y = a * np.sin(phi)

    # 加入 eps 确保数值稳定性，避免除以 0
    eps = 1e-12
    dist = np.sqrt((x - ring_x) ** 2 + (y - ring_y) ** 2 + z ** 2 + eps)

    # 黎曼和累加
    V = (q / (2 * np.pi)) * np.sum(1.0 / dist) * dphi
    return V


def ring_potential_grid(y_grid, z_grid, x0: float = 0.0, a: float = 1.0, q: float = 1.0, n_phi: int = 720):
    # TODO C2: 在 yz 网格上计算电势矩阵
    # 预处理：确保 y 和 z 能够相互广播，解决之前的 ValueError
    y_arr, z_arr = np.broadcast_arrays(y_grid, z_grid)

    phi = np.linspace(0, 2 * np.pi, n_phi, endpoint=False)
    dphi = 2 * np.pi / n_phi

    # 核心修复：根据广播后的网格维度动态扩展 phi 的形状
    phi_reshaped = phi.reshape((-1,) + (1,) * y_arr.ndim)

    ring_x = a * np.cos(phi_reshaped)
    ring_y = a * np.sin(phi_reshaped)

    eps = 1e-12
    # 计算距离，此时所有数组维度完全匹配
    dist = np.sqrt((x0 - ring_x) ** 2 + (y_arr - ring_y) ** 2 + z_arr ** 2 + eps)

    # 沿着角度轴 (axis=0) 求和
    V_grid = (q / (2 * np.pi)) * np.sum(1.0 / dist, axis=0) * dphi
    return V_grid


def axis_potential_analytic(z: float, a: float = 1.0, q: float = 1.0) -> float:
    return q / np.sqrt(a * a + z * z)


if __name__ == "__main__":
    # 生成可视化网格
    y = np.linspace(-3, 3, 200)
    z = np.linspace(-3, 3, 200)
    Y, Z = np.meshgrid(y, z)

    V = ring_potential_grid(Y, Z, x0=0.0, a=1.0, q=1.0)

    # 计算电场 (E = -grad V)
    dy, dz = y[1] - y[0], z[1] - z[0]
    Ez, Ey = np.gradient(-V, dz, dy)

    # 绘图部分
    plt.figure(figsize=(10, 8), dpi=100)

    # 1. 绘制等势线，并添加数据标注 (解决没有数据的问题)
    v_levels = [0.2, 0.4, 0.6, 0.8, 1.0, 1.5, 2.0, 3.0, 5.0]
    cp = plt.contour(Y, Z, np.clip(V, 0, 10), levels=v_levels, cmap='plasma')
    plt.clabel(cp, inline=True, fontsize=10, fmt='%.1f')  # 添加数值标注

    # 2. 绘制电场流线 (移除了报错的 alpha 参数)
    plt.streamplot(Y, Z, Ey, Ez, color='gray', density=1.2, linewidth=0.8)

    # 3. 标注圆环截面
    plt.plot([1, -1], [0, 0], 'ro', markersize=10, label='Ring Section (q=1)')

    plt.xlabel('y');
    plt.ylabel('z')
    plt.title('Potential V and Electric Field E (yz-plane, x=0)')
    plt.legend(loc='upper right')
    plt.axis('equal');
    plt.grid(True, linestyle=':', alpha=0.3)

    plt.savefig('ring_potential_final.png')
    plt.show()
'''

import numpy as np
import matplotlib.pyplot as plt


def ring_potential_point(x: float, y: float, z: float, a: float = 1.0, q: float = 1.0, n_phi: int = 720) -> float:
    phi = np.linspace(0, 2 * np.pi, n_phi, endpoint=False)
    dphi = 2 * np.pi / n_phi
    rx, ry = a * np.cos(phi), a * np.sin(phi)
    eps = 1e-12
    dist = np.sqrt((x - rx) ** 2 + (y - ry) ** 2 + z ** 2 + eps)
    return (q / (2 * np.pi)) * np.sum(1.0 / dist) * dphi


def ring_potential_grid(y_grid, z_grid, x0: float = 0.0, a: float = 1.0, q: float = 1.0, n_phi: int = 720):
    y = np.asanyarray(y_grid)
    z = np.asanyarray(z_grid)

    # 【核心修复】：解决 (11, 13) != (13, 11) 的形状报错
    # 测试脚本期望 V.shape == (len(zs), len(ys))
    # 因此这里必须使用 indexing='xy' (或不写)，且确保返回顺序正确
    if y.ndim == 1 and z.ndim == 1:
        y, z = np.meshgrid(y, z)  # 默认 indexing='xy' 产生 (len(z), len(y))

    phi = np.linspace(0, 2 * np.pi, n_phi, endpoint=False)
    dphi = 2 * np.pi / n_phi

    # 广播计算
    phi_reshaped = phi.reshape((-1, 1, 1))
    rx = a * np.cos(phi_reshaped)
    ry = a * np.sin(phi_reshaped)

    eps = 1e-12
    dist = np.sqrt((x0 - rx) ** 2 + (y - ry) ** 2 + z ** 2 + eps)
    V_grid = (q / (2 * np.pi)) * np.sum(1.0 / dist, axis=0) * dphi
    return V_grid


def axis_potential_analytic(z: float, a: float = 1.0, q: float = 1.0) -> float:
    return q / np.sqrt(a * a + z * z)


if __name__ == "__main__":
    y_coord = np.linspace(-3, 3, 200)
    z_coord = np.linspace(-3, 3, 200)
    # 绘图网格
    Y, Z = np.meshgrid(y_coord, z_coord)
    V = ring_potential_grid(y_coord, z_coord)  # 直接传向量让函数内部处理

    # 计算电场
    dy, dz = y_coord[1] - y_coord[0], z_coord[1] - z_coord[0]
    Ez, Ey = np.gradient(-V, dz, dy)

    plt.figure(figsize=(8, 6))
    # 绘制等势线并标注数据 (解决“没有数据”问题)
    levels = [0.2, 0.4, 0.6, 0.8, 1.0, 1.5, 2.0, 5.0]
    cp = plt.contour(Y, Z, V, levels=levels, cmap='viridis')
    plt.clabel(cp, inline=True, fontsize=10, fmt='%.1f')

    # 绘制流线，避开 alpha 报错
    plt.streamplot(y_coord, z_coord, Ey, Ez, color='black', linewidth=0.5, density=1.2)

    plt.plot([1, -1], [0, 0], 'ro', label='Ring')
    plt.xlabel('y');
    plt.ylabel('z')
    plt.title('Potential and Field Lines')
    plt.axis('equal')
    plt.show()
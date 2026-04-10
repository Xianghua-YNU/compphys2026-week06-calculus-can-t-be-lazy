'''
import numpy as np


G = 6.674e-11


def gauss_legendre_2d(func, ax: float, bx: float, ay: float, by: float, n: int = 40) -> float:
    # TODO D1: 使用二维高斯-勒让德积分实现双重积分
    raise NotImplementedError("TODO D1")


def plate_force_z(z: float, L: float = 10.0, M_plate: float = 1.0e4, m_particle: float = 1.0, n: int = 40) -> float:
    # TODO D2: 计算方板中心正上方 z 位置的 Fz
    raise NotImplementedError("TODO D2")


def force_curve(z_values, L: float = 10.0, M_plate: float = 1.0e4, m_particle: float = 1.0, n: int = 40):
    # TODO D3: 返回 z_values 对应的 Fz 数组
    raise NotImplementedError("TODO D3")
'''
import numpy as np

G = 6.674e-11


def gauss_legendre_2d(func, ax: float, bx: float, ay: float, by: float, n: int = 40) -> float:
    """
    使用二维高斯-勒让德积分计算双重积分。
    """
    # 获取标准区间 [-1, 1] 上的 n 个节点 (nodes) 和权重 (weights)
    nodes, weights = np.polynomial.legendre.leggauss(n)

    # 将 x 轴节点和权重从 [-1, 1] 映射到 [ax, bx]
    x_nodes = 0.5 * (bx - ax) * nodes + 0.5 * (bx + ax)
    x_weights = 0.5 * (bx - ax) * weights

    # 将 y 轴节点和权重从 [-1, 1] 映射到 [ay, by]
    y_nodes = 0.5 * (by - ay) * nodes + 0.5 * (by + ay)
    y_weights = 0.5 * (by - ay) * weights

    # 使用 meshgrid 生成二维网格，实现向量化计算，避免低效的嵌套循环
    X, Y = np.meshgrid(x_nodes, y_nodes)
    WX, WY = np.meshgrid(x_weights, y_weights)

    # 计算积分：函数值乘以对应的 x 权重和 y 权重，然后求和
    integral = np.sum(func(X, Y) * WX * WY)

    return integral


def plate_force_z(z: float, L: float = 10.0, M_plate: float = 1.0e4, m_particle: float = 1.0, n: int = 40) -> float:
    """
    计算方板中心正上方 z 位置的万有引力 Fz
    """
    # 计算面密度
    sigma = M_plate / (L ** 2)

    # 定义被积函数 (即公式中积分号内部的部分)
    def integrand(x, y):
        return 1.0 / (x ** 2 + y ** 2 + z ** 2) ** (1.5)

    # 方板的积分区间为 [-L/2, L/2]
    ax, bx = -L / 2, L / 2
    ay, by = -L / 2, L / 2

    # 调用二维高斯-勒让德积分
    integral_val = gauss_legendre_2d(integrand, ax, bx, ay, by, n)

    # 乘以公式前面的系数
    Fz = G * sigma * m_particle * z * integral_val

    return Fz


def force_curve(z_values, L: float = 10.0, M_plate: float = 1.0e4, m_particle: float = 1.0, n: int = 40):
    """
    返回 z_values 对应的 Fz 数组
    """
    # 遍历 z_values 中的每一个 z 并计算对应的力，返回 numpy 数组
    forces = [plate_force_z(z, L, M_plate, m_particle, n) for z in z_values]
    return np.array(forces)


# ======= 测试运行 (可选) =======
if __name__ == "__main__":
    # 测试题目要求的 z ∈ [0.2, 10] 区间
    z_test = np.linspace(0.2, 10, 50)
    Fz_curve = force_curve(z_test)

    print(f"z = 0.2m 处的引力: {Fz_curve[0]:.4e} N")
    print(f"z = 1.0m 处的引力: {plate_force_z(1.0):.4e} N")
    print(f"z = 5.0m 处的引力: {plate_force_z(5.0):.4e} N")
    print(f"z = 10m 处的引力: {Fz_curve[-1]:.4e} N")

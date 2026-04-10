import numpy as np


def rate_3alpha(T: float) -> float:
    """
    计算恒星3-α反应的温度相关部分q(T)
    输入：T - 开尔文温度（必须>0）
    输出：q(T) = 5.09e11 * T8^(-3) * exp(-44.027 / T8)，其中T8 = T / 1e8
    """
    if T <= 0:
        raise ValueError("Temperature T must be a positive value (Kelvin)")
    T8 = T / 1.0e8
    return 5.09e11 * (T8 ** (-3.0)) * np.exp(-44.027 / T8)


def finite_diff_dq_dT(T0: float, h: float = 1e-8) -> float:
    """
    用前向差分近似计算dq/dT在T0处的值
    公式：dq/dT|_{T0} ≈ [q(T0+ΔT) - q(T0)] / ΔT，其中ΔT = h*T0
    输入：T0 - 参考温度（开尔文，>0），h - 相对增量（默认1e-8，>0）
    输出：dq/dT的近似值
    """
    if h <= 0:
        raise ValueError("Relative increment h must be positive")
    delta_T = h * T0
    q0 = rate_3alpha(T0)
    q1 = rate_3alpha(T0 + delta_T)
    return (q1 - q0) / delta_T


def sensitivity_nu(T0: float, h: float = 1e-8) -> float:
    """
    计算温度敏感性指数ν(T0)
    定义：ν = (T/q) * dq/dT |_{T0}
    输入：T0 - 参考温度（开尔文，>0），h - 前向差分的相对增量（默认1e-8，>0）
    输出：ν(T0)
    """
    q0 = rate_3alpha(T0)
    dq_dT = finite_diff_dq_dT(T0, h)
    return (T0 / q0) * dq_dT


def nu_table(T_values, h: float = 1e-8):
    """
    计算一组温度点对应的温度敏感性指数，返回列表[(T, nu(T)), ...]
    输入：T_values - 温度列表（开尔文，每个元素>0），h - 前向差分的相对增量（默认1e-8，>0）
    输出：每个温度对应的(T, nu)元组组成的列表
    """
    if h <= 0:
        raise ValueError("Relative increment h must be positive")
    return [(T, sensitivity_nu(T, h)) for T in T_values]


# 测试与结果输出（严格遵循题目要求）
if __name__ == "__main__":
    # 题目要求的必算温度点
    target_temperatures = [1.0e8, 2.5e8, 5.0e8, 1.0e9, 2.5e9, 5.0e9]
    h_default = 1e-8  # 题目建议的默认h

    # 计算温度敏感性指数表
    nu_results = nu_table(target_temperatures, h=h_default)

    # 按题目要求的格式输出（保留两位小数）
    print("计算结果（温度敏感性指数ν）：")
    for T, nu in nu_results:
        print(f"{T:.2e} K : nu = {nu:.2f}")

    # 额外：输出解析解对比，验证程序正确性（符合A.5自检要求）
    print("\n--- 解析解验证（用于程序可靠性自检） ---")
    D = 44.027 * 1e8  # 解析解中的参数D = 44.027 × 10^8 K
    for T in target_temperatures:
        nu_analytic = D / T - 3
        print(f"{T:.2e} K : 解析解nu = {nu_analytic:.2f}")
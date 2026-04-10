import numpy as np


def rate_3alpha(T: float) -> float:

    if T <= 0:
        raise ValueError("Temperature T must be a positive value (Kelvin)")
    T8 = T / 1.0e8
    return 5.09e11 * (T8 ** (-3.0)) * np.exp(-44.027 / T8)


def finite_diff_dq_dT(T0: float, h: float = 1e-8) -> float:

    if h <= 0:
        raise ValueError("Relative increment h must be positive")
    delta_T = h * T0
    q0 = rate_3alpha(T0)
    q1 = rate_3alpha(T0 + delta_T)
    return (q1 - q0) / delta_T


def sensitivity_nu(T0: float, h: float = 1e-8) -> float:

    q0 = rate_3alpha(T0)
    dq_dT = finite_diff_dq_dT(T0, h)
    return (T0 / q0) * dq_dT


def nu_table(T_values, h: float = 1e-8):

    if h <= 0:
        raise ValueError("Relative increment h must be positive")
    return [(T, sensitivity_nu(T, h)) for T in T_values]



if __name__ == "__main__":

    target_temperatures = [1.0e8, 2.5e8, 5.0e8, 1.0e9, 2.5e9, 5.0e9]
    h_default = 1e-8

    nu_results = nu_table(target_temperatures, h=h_default)


    print("计算结果（温度敏感性指数ν）：")
    for T, nu in nu_results:
        print(f"{T:.2e} K : nu = {nu:.2f}")


    print("\n--- 解析解验证（用于程序可靠性自检） ---")
    D = 44.027 * 1e8
    for T in target_temperatures:
        nu_analytic = D / T - 3
        print(f"{T:.2e} K : 解析解nu = {nu_analytic:.2f}")
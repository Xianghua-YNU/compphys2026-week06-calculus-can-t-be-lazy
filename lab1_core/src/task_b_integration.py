import math


def debye_integrand(x: float) -> float:

    if abs(x) < 1e-12:
        return 0.0
    # 关键：使用化简后的公式，无exp(x)大数运算
    exp_neg_x = math.exp(-x)
    return (x ** 4) * exp_neg_x / ((1.0 - exp_neg_x) ** 2)


def trapezoid_composite(f, a: float, b: float, n: int) -> float:

    if n <= 0:
        raise ValueError(f"分段数n必须为正整数，输入n={n}")
    h = (b - a) / n
    total = f(a) + f(b)
    for i in range(1, n):
        x = a + i * h
        total += 2 * f(x)
    return total * h / 2.0


def simpson_composite(f, a: float, b: float, n: int) -> float:
    """
    【Task B2】复合Simpson积分法（强制n为偶数）
    """
    if n <= 0:
        raise ValueError(f"分段数n必须为正整数，输入n={n}")
    if n % 2 != 0:
        raise ValueError(f"复合Simpson法要求n为偶数，输入n={n}")
    h = (b - a) / n
    total = f(a) + f(b)
    # 奇数项系数4
    for i in range(1, n, 2):
        x = a + i * h
        total += 4 * f(x)
    # 偶数项系数2
    for i in range(2, n, 2):
        x = a + i * h
        total += 2 * f(x)
    return total * h / 3.0


def debye_integral(T: float, theta_d: float = 428.0, method: str = "simpson", n: int = 200) -> float:
    """
    【Task B3】计算Debye积分 I(θ_D/T)
    """
    if T <= 0.0:
        raise ValueError(f"温度T必须为正，输入T={T}K")
    if theta_d <= 0.0:
        raise ValueError(f"德拜温度theta_d必须为正，输入theta_d={theta_d}K")

    y = theta_d / T  # 积分上限

    method_lower = method.lower()
    if method_lower == "trapezoid":
        return trapezoid_composite(debye_integrand, 0.0, y, n)
    elif method_lower == "simpson":
        return simpson_composite(debye_integrand, 0.0, y, n)
    else:
        raise ValueError(f"不支持的积分方法'{method}'，可选：trapezoid/simpson")


# ------------------------------
# 测试代码（无修改，直接运行）
# ------------------------------
if __name__ == "__main__":
    print("=" * 60)
    print("=== Task B 修复版 - 无溢出运行 ===")
    print("=" * 60)

    # 1. 低温极限验证（T=1K，y=428，现在无溢出）
    print("\n【1. 低温极限验证】")
    ref_limit = 4 * (math.pi ** 4) / 15
    print(f"理论极限值：{ref_limit:.8f}")
    T_low = 1.0
    I_low = debye_integral(T_low, theta_d=428.0, method="simpson", n=10000)
    print(f"T=1K 计算值：{I_low:.8f}，误差：{abs(I_low - ref_limit):.2e}")

    # 2. 误差对比测试
    print("\n【2. 积分方法误差对比（T=10K, n=200）】")
    T_test = 10.0
    trap_val = debye_integral(T_test, method="trapezoid", n=200)
    simp_val = debye_integral(T_test, method="simpson", n=200)
    print(f"复合梯形法结果：{trap_val:.8f}")
    print(f"复合Simpson法结果：{simp_val:.8f}")

    # 3. 批量温度计算
    print("\n【3. 不同温度下的Debye积分】")
    T_list = [10, 50, 100, 200, 428, 1000]
    for T in T_list:
        res = debye_integral(T, n=200)
        print(f"T={T:<4}K | 积分值 = {res:.8f}")
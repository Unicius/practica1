"""Спецификации модуля аварийной диагностики скважины (Вариант Б)."""

W_CRITICAL: float = 85.0
W_EXTREME: float = 98.0
DP_MIN_ACTIVE: float = 0.5
J_NORM_DEFAULT: float = 7.0  # Норматив для пары N = 34 (N1 = 5, N2 = 29)


def validate_telemetry(q_liq: float, w_pct: float, p_res: float, p_bhp: float) -> bool:
    """Проверяет, что все 4 датчика находятся в допустимых физических границах.

    Args:
        q_liq (float): Дебит жидкости (0..1000 м3/сут).
        w_pct (float): Обводнённость (0..100%).
        p_res (float): Пластовое давление (5..60 МПа).
        p_bhp (float): Забойное давление (1..60 МПа).

    Returns:
        bool: True, если все показатели в норме, иначе False.
    """
    ...


def calc_hydraulics(q_liq: float, p_res: float, p_bhp: float) -> tuple[float, float]:
    """Считает депрессию dP = p_res - p_bhp и продуктивность J = q_liq / dP.
    Если dP <= 0, то J принимается равным 0.0 (защита от деления на ноль).

    Args:
        q_liq (float): Дебит жидкости, м3/сут.
        p_res (float): Пластовое давление, МПа.
        p_bhp (float): Забойное давление, МПа.

    Returns:
        tuple[float, float]: Пара чисел (dP, J).
    """
    dp = p_res - p_bhp
    if dp <= 0.0:
        return dp, 0.0
    j = q_liq / dp
    return dp, j


def determine_status_code(
    drawdown: float, w_pct: float, prod_index: float, j_norm: float = J_NORM_DEFAULT
) -> str:
    """Определяет код состояния скважины по приоритетной цепочке условий.
    Учитывает экстренное условие: при W >= 98.0% возвращается 'CRITICAL_WATER'.

    Args:
        drawdown (float): Депрессия dP, МПа.
        w_pct (float): Обводнённость W, %.
        prod_index (float): Коэффициент продуктивности J.
        j_norm (float): Нормативный коэффициент J_norm.

    Returns:
        str: Код состояния ('BLOWOUT', 'IDLE', 'CRITICAL_WATER', 'WATERED', 'CLOGGED' или 'NORMAL').
    """
    if drawdown < 0.0:
        return "BLOWOUT"
    elif drawdown <= DP_MIN_ACTIVE:
        return "IDLE"
    elif w_pct >= W_EXTREME:
        return "CRITICAL_WATER"
    elif w_pct >= W_CRITICAL:
        return "WATERED"
    elif prod_index < j_norm:
        return "CLOGGED"
    else:
        return "NORMAL"


def route_dispatcher_action(status_code: str) -> str:
    """Переводит код состояния в текстовую команду диспетчеру через match-case.

    Args:
        status_code (str): Код состояния скважины.

    Returns:
        str: Текст команды для диспетчера.
    """
    ...


if __name__ == "__main__":
    # Проверка Челленджа 1: встроенная справка
    # (для выхода из интерактивного просмотра в терминале нажмите Q)
    # help(calc_hydraulics)

    # Расчёт для индивидуальных значений пары (N = 34)
    q_liq_val, w_val, p_res_val, p_bhp_val = 96.0, 38.0, 24.0, 20.4
    my_dp, my_j = calc_hydraulics(q_liq_val, p_res_val, p_bhp_val)
    code = determine_status_code(my_dp, w_val, my_j)
    print(f"Вход: dp={my_dp:.2f}, W={w_val}%, J={my_j:.2f} -> Код: {code}")

    # Проверка Челленджа 2: экстренное условие (W >= 98.0%)
    crit_code = determine_status_code(my_dp, 98.5, my_j)
    print(f"Тест Челлендж 2 (W=98.5%) -> Код: {crit_code}")
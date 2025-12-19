from .coefficients import ENGINE_COEFFICIENTS, REGION_COEFFICIENTS
from .exceptions import AutoCivilkaError

BASE_RATE = 1800  

def calculate_price(
    engine_type: str,
    region: str,
    is_legal_entity: bool = False,
    benefit: float = 1.0
) -> float:
    """
    Розрахунок вартості автоцивілки
    """

    if engine_type not in ENGINE_COEFFICIENTS:
        raise AutoCivilkaError("Невірний тип двигуна")

    if region not in REGION_COEFFICIENTS:
        raise AutoCivilkaError("Невірний регіон")

    engine_k = ENGINE_COEFFICIENTS[engine_type]
    region_k = REGION_COEFFICIENTS[region]
    legal_k = 1.2 if is_legal_entity else 1.0

    price = BASE_RATE * engine_k * region_k * legal_k * benefit
    return round(price, 2)

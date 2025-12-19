from autocivilka import calculate_price

def test_price_calculation():
    price = calculate_price("small", "city")
    assert price > 0

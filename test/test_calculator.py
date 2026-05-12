from app.calculator import add, subtract, product, divide

def test_add():

    assert add(2, 3) == 5

def test_sub():

    assert subtract(5, 4) == 1

def test_product():

    assert product(2, 4) == 8

def test_div():

    assert divide(10, 2) == 5
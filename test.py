# Added new test in test.py

from script import calculate_tax

def test_calculate_tax():
    assert calculate_tax(1000, 20) == 200
    assert calculate_tax(500, 10) == 50
    assert calculate_tax(0, 20) == 0
    print("Tax calculation tests passed!")

def test_subtraction():
    assert 5 - 3 == 2
    assert 10 - 7 == 3
    print("Subtraction tests passed!")

if __name__ == "__main__":
    test_calculate_tax()
    test_subtraction()
    print("All tests passed!")

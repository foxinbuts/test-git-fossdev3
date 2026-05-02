# Added subtraction and tests for it

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def test_subtraction():
    assert subtract(5, 3) == 2
    assert subtract(10, 7) == 3
    assert subtract(0, 5) == -5
    print("Subtraction tests passed!")

def test_multiply():
    assert multiply(2, 3) == 6
    assert multiply(0, 5) == 0
    print("Multiplication tests passed!")

if __name__ == "__main__":
    test_subtraction()
    test_multiply()
    print("All tests passed!")

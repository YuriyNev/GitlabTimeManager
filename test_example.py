import unittest

class Calculator:
    """Пример класса для тестирования"""
    
    def add(self, a, b):
        return a + b
    
    def subtract(self, a, b):
        return a - b
    
    def multiply(self, a, b):
        return a * b
    
    def divide(self, a, b):
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b


class TestCalculator(unittest.TestCase):
    """Класс для тестирования функций калькулятора"""
    
    def setUp(self):
        """Метод, который запускается перед каждым тестом"""
        self.calculator = Calculator()
    
    def test_add(self):
        """Тест метода сложения"""
        result = self.calculator.add(3, 5)
        self.assertEqual(result, 8)
        
        result = self.calculator.add(-1, 1)
        self.assertEqual(result, 0)
        
        result = self.calculator.add(-5, -3)
        self.assertEqual(result, -8)
    
    def test_subtract(self):
        """Тест метода вычитания"""
        result = self.calculator.subtract(10, 3)
        self.assertEqual(result, 7)
        
        result = self.calculator.subtract(0, 5)
        self.assertEqual(result, -5)
        
        result = self.calculator.subtract(-2, -3)
        self.assertEqual(result, 1)
    
    def test_multiply(self):
        """Тест метода умножения"""
        result = self.calculator.multiply(4, 5)
        self.assertEqual(result, 20)
        
        result = self.calculator.multiply(-2, 3)
        self.assertEqual(result, -6)
        
        result = self.calculator.multiply(0, 100)
        self.assertEqual(result, 0)
    
    def test_divide(self):
        """Тест метода деления"""
        result = self.calculator.divide(10, 2)
        self.assertEqual(result, 5)
        
        result = self.calculator.divide(9, 3)
        self.assertEqual(result, 3)
        
        result = self.calculator.divide(-12, 3)
        self.assertEqual(result, -4)
    
    def test_divide_by_zero(self):
        """Тест деления на ноль"""
        with self.assertRaises(ValueError):
            self.calculator.divide(10, 0)


if __name__ == '__main__':
    unittest.main()
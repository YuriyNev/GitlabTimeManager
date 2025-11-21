using NUnit.Framework;
using MathLibrary;

namespace MathLibrary.Tests
{
    [TestFixture]
    public class CalculatorTests
    {
        private Calculator calculator;

        [SetUp]
        public void Setup()
        {
            calculator = new Calculator();
        }

        [Test]
        public void Add_WhenCalled_ReturnsCorrectResult()
        {
            // Arrange & Act
            int result = calculator.Add(2, 3);

            // Assert
            Assert.AreEqual(5, result);
        }

        [Test]
        public void Add_WithNegativeNumbers_ReturnsCorrectResult()
        {
            // Arrange & Act
            int result = calculator.Add(-2, -3);

            // Assert
            Assert.AreEqual(-5, result);
        }

        [Test]
        public void Subtract_WhenCalled_ReturnsCorrectResult()
        {
            // Arrange & Act
            int result = calculator.Subtract(5, 3);

            // Assert
            Assert.AreEqual(2, result);
        }

        [Test]
        public void Multiply_WhenCalled_ReturnsCorrectResult()
        {
            // Arrange & Act
            int result = calculator.Multiply(3, 4);

            // Assert
            Assert.AreEqual(12, result);
        }

        [Test]
        public void Divide_WhenCalledWithValidNumbers_ReturnsCorrectResult()
        {
            // Arrange & Act
            double result = calculator.Divide(10, 2);

            // Assert
            Assert.AreEqual(5.0, result);
        }

        [Test]
        public void Divide_WhenCalledWithZeroDivisor_ThrowsDivideByZeroException()
        {
            // Assert
            Assert.Throws<DivideByZeroException>(() => calculator.Divide(10, 0));
        }
    }
}
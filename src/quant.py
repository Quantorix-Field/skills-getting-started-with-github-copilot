# Quant branch code
def calculate_sum(a, b):
    """Calculate the sum of two numbers."""
    return a + b

def calculate_product(a, b):
    """Calculate the product of two numbers."""
    return a * b

def calculate_average(numbers):
    """Calculate the average of a list of numbers."""
    return sum(numbers) / len(numbers)

if __name__ == "__main__":
    print("Sum:", calculate_sum(5, 3))
    print("Product:", calculate_product(5, 3))
    print("Average:", calculate_average([5, 3, 7, 2]))

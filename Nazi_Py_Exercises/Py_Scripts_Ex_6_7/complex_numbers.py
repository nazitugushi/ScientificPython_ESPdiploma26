class Complex_Numbers:
    def __init__(self, real, imaginary):
        self.real = real
        self.imaginary = imaginary

    def __add__(self, operation): # +
        real_add = (self.real + operation.real)
        imaginary_add = (self.imaginary + operation.imaginary)
        return Complex_Numbers(real_add, imaginary_add)


    def __sub__(self, operation): # -
        real_sub = (self.real - operation.real)
        imaginary_sub = (self.imaginary - operation.imaginary)
        return Complex_Numbers(real_sub, imaginary_sub)

    def __mul__(self, operation): # *
        real_mul = self.real * operation.real - self.imaginary * operation.imaginary
        imaginary_mul = self.real * operation.imaginary + self.imaginary * operation.real
        return Complex_Numbers(real_mul,imaginary_mul)

    def __truediv__(self, operation): # /
        denominator = operation.real**2 + operation.imaginary**2
        real_div = (self.real * operation.real + self.imaginary * operation.imaginary) / denominator
        imaginary_div = (self.imaginary * operation.real - self.real * operation.imaginary) / denominator
        return Complex_Numbers(real_div, imaginary_div)

    def __str__(self):
        return f"{self.real} + {self.imaginary}i"

z1 = Complex_Numbers(1, 2)
print(z1)
z2 = Complex_Numbers(3, 4)
print(z2)

print(z1 + z2) # Addition
print(z1 - z2) # Subtraction
print(z1 * z2) # multiply
print(z1 / z2) # division



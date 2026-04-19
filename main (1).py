# First, we will define the function to convert decimal to binary
def decimal_into_binary(decimal_1):
    decimal = int(decimal_1)
    
    # then, print the equivalent decimal
    print("The given decimal number", decimal, "in Binary number is: ", bin(decimal))
# we will define the function to convert decimal to octal
def decimal_into_octal(decimal_1):
    decimal = int(decimal_1)
    
    # then, print the equivalent decimal
    print("The given decimal number", decimal, "in octal number is: ", oct(decimal))
# we will define the function to convert decimal to hexadecimal
def decimal_into_hexadecimal(decimal_1):
    decimal = int(decimal_1)
    
    # then, print the equivalent decimal
    print("The given decimal number", decimal, "in hexadecimal number is: ", hex(decimal))
# Driver program
decimal_1 = int(input (" Enter the Decimal Number: "))
# The program converts decimal to binary number, octal number, and hexadecimal number. First, you define the function by using def and you use name = integer(value). Then, you print the decimal number and the converted number using print
decimal_into_octal(decimal_1)
decimal_into_hexadecimal(decimal_1)

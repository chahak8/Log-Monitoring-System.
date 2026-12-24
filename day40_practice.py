try:
    number = int(input("Enter a number: "))

    result = 100 / number

except ValueError:
    print("Please enter a valid number.")

except ZeroDivisionError:
    print("Number cannot be zero.")

else:
    print("Result:", result)gt

finally:
    print("Program execution completed.")
def add(a,b):
    return a + b
def subtraction(a,b):
    return a - b
def multiply(a,b):
    return a * b
def division(a,b):
    return a / b

while True:
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multplication")
    print("4. Division")
    print("5. exit")
    try:
        option = input('Enter your choice: ')
    
    
        if option == '5':
            print('Exit the program')
            break
        num1 = float(input('Enter the first number: '))
        num2 = float(input('Enter the Second number: '))
        if option == '1':
            print(f'{num1} + {num2} = {add(num1,num2)}')
        elif option == '2':
            print(f'{num1} - {num2} = {subtraction(num1,num2)}')
        elif option == '3':
            print(f'{num1} * {num2} = {multiply(num1,num2)}')
        elif option == '4':
            if num2 == 0:
                print('Division by zero is not allowed')
            else:
                print(f'{num1} / {num2} = {division(num1,num2)}')
    except:
        print('Invalid input please enter valid input')
def Calculator():
   result = None
   while True:
        try:
            if result is None:
                first_number = int(input("Enter first number: "))
            else:
                use_prev = input(f"Use previous result ({result})? (y/n): ")
                if use_prev.lower() == "y":
                    first_number = result
                else:
                    first_number = int(input("Enter first number: "))
            second_number = int(input("Enter second number: "))
            operator = input("Enter operator: ")
        except ValueError:
            print("invalid input")
            continue

        match operator:
            case '+':
                 result=first_number+second_number
            case '-':
                result=first_number-second_number
            case '*':
                result=first_number*second_number
            case '/':
                if second_number!=0:
                    result=first_number/second_number
                else:
                    print("cannot divide by zero")
                    continue
            case '//':
                if second_number!=0:
                    result=first_number//second_number
                else:
                    print("cannot divide by zero")
                    continue
            case '**':
                result=first_number**second_number
            case '%':
                if second_number!=0:
                    result=first_number%second_number
                else:
                        print("cannot divide by zero")
                        continue
            case _:
                print("Invalid operator")
        print("Result",result)
        if input("Exit? (type exit): ") == "exit":
            break
    
Calculator()
        






        




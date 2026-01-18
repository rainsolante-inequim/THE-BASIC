def calculator():
    print("""
    Menu
    1. Addition
    2. Subraction
    3. Multiplication
    4. Division""")
   
    choice = input("Choice  :")
    n1 = int(input("First Nummber  :"))
    n2 = int(input("Second Nummber  :"))
    if choice == "1":
            result = n1+n2
            print(f'the result is  : {result}')
    elif choice == "2":
            result = n1-n2
            print(f'the result is  : {result}')
    elif choice == "3":
            result = n1*n2
            print(f'the result is  : {result}')
    elif choice == "4":
        result = n1/n2
        print(f'the result is  : {result}')
    else:
          print('invalid input')

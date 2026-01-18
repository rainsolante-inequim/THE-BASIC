def greet(a):
    if a < 12:
        print('Hey kiddo, welcome!')
    elif 12 <= a < 20:
        print('yo teenaagers')
    else:
        print('Helloo Adult')
age = int(input("Enter your age:")) 
greet(age)
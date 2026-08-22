grade = []
while True:
 try:
        print("""
          ===menu===
          1. add
          2. view
          3. average
          4. high
          5. lowest
          6. exit""")
    
        choose = int(input('pick  :'))
        if choose >6 or choose<1:
            print('invalid')
        elif choose == 1:
            try:
                sub = int(input('GRADE: '))
                if sub>1 or sub < 101:
                  grade.append(sub)
                  print('the grade has been added')
                else:
                    print('invalid')
            except ValueError: print('only number')
        elif choose == 2:
            if len(grade) == 0: print('no grade available')
            else:
                for i in grade:
                 print(i)
            
        elif choose == 3:
            try:
                average = sum(grade)/len(grade)
                print(f'the total average is {average} ')
            except ZeroDivisionError: print('cannot be divise by 0')

        elif choose == 4:
            print(max(grade))
        elif choose == 5:
            print(min(grade))
        else:
            print('thank you')
            break
 except ValueError: print('cannot be letter')

            
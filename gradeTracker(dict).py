student = {}
def add():
    while True:
        name = input('Student name: ')
        if name.isalpha():
         while True:
            try:    
                grade = int(input('Students grade: '))
                student[name] = {"grade":grade}
                print('student has been added'); print(student); break
         
            except ValueError: print('cannoot be student')
         break
        else: print('needed to be letters')
        
def update():
   while True:
      change = input('Students name:')
      if change.isalpha():
        if change in student:
           try:
                grade = int(input('Grade change:'))
                student[change]['grade'] = grade
                print('students has been updated'); break
           except ValueError: print('cannot be student')
        else: print('cant find student')
      else: print('no numbers')

def search():
   while True:
      search = input('students name:')
      if search.isalpha():
         if search in student:
            print(f'{student[search]}'); break
         else: print('student cannot be find')
      else: print('cannot be with number')

def high():
   return  print(f'{max(info['grade'] for info in student.values())}')


def av():
   grades = [le['grade'] for le in student.values()]
   return print(sum(grades)/len(grades))

while True:
   print('''
   1. add
   2. update
   3. search
   4. high
   5. average
   . exit ''')
   choice = int(input('choose:'))
   match choice:
        case 1:
            add()
        case 2:
            update()
        case 3:
            search()
        case 4:
            high()
        case 5:
            av()
        case _:
         print('goodbye'); break
        
    



               

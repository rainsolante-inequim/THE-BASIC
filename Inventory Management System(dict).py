store = {}

def add():
        product = input('product name:')
        while True:
                try:
                    price = int(input('price:'))
                    while True:
                           try:
                                stock = int(input('stocks:'))
                                store[product] = {'price': price, 'stock':stock}
                                print('product has been established'); break
                    
                           except ValueError: print('cannot be string')
                    break
                except ValueError: print('cannot be string')
        

def remove():
      while True:
            product = input('remmoving a product:')
            if product in store:
                  del store[product]
                  print(f'{product} has been deleted'); break
            else: print('product cannot be found')

def update():
      while True:
            print('''
            UPDATE?
            1.) price
            2.) stock
            3.) exit''')
            choice = int(input('choose:'))
            match choice:
                    case 1:
                        while True:
                               product = input('what product?:')
                               if product in store:
                                    while True:
                                         try:
                                            price = int(input('updated price:'))
                                            store[product]['price'] = price
                                            print('price has been updated'); break
                                         except ValueError: print('cannot be str')
                               else: print('cannot br found')
                               break
                    case 2:
                        product = input('what product?:')
                        if product in store:
                            while True:
                                    try:
                                        stock = int(input('updated stock:'))
                                        if stock<1:
                                             print('cannot be less than1'); break
                                        else:
                                            store[product]['stock'] = stock
                                            print('stock has been updated'); break
                                    except ValueError: print('cannot be str')
                        else: print('cannot br found')
                        break
                    case 3:
                        print('OKAY!....i...its..n..not...like..i..ww..want..u.you..HERE!..you IDIOT!'); break
                    case _:
                      print('invalid')

                 

def search():
     while True:
          print('''
          SEARCH
          1. all
          2. specific
          3. exit''')
          choice = int(input('choose:'))
          match choice:
                case 1:
                    print(store); break
                case 2:
                    while True:
                         product = input('product name:')
                         if product in store:
                              print(store[product]); break
                         else: print('product canot be found')
                case 3:
                    print('OKAY!....i...its..n..not...like..i..ww..want..u.you..HERE!..you IDIOT!'); break
                case _:
                    print('invalid')

def inv():
     while True:
            try:
                print('''
                STOCK MENU
                1.total stocks
                2.highest stock
                3.lowest stock
                4.exit''')
                choice = int(input('choose:'))
                match choice:
                     case 1:
                            le = [ij['stock'] for ij in store.values()]
                            if not le:
                                 print('empty?')
                            else:
                                print(sum(le)); break
                     case 2:
                            le = [ij['stock'] for ij in store.values()]
                            if not le:
                                 print('empty?')
                            else:
                                print(max(le)); break
                     case 3:
                            le = [ij['stock'] for ij in store.values()]
                            if not le:
                                 print('empty?')
                            else:
                                print(min(le)); break
                     case 4:
                        print('OKAY!....i...its..n..not...like..i..ww..want..u.you..HERE!..you IDIOT!'); break
            except ValueError: print('cannot be str')
                        


                                                  
while True:  
    print('''
    MAIN MENU
    1. add
    2. remove
    3. update
    4. search
    5. inventory status
    6.exit''')
    choice = int(input('choose:'))
    match choice:
        case 1:
            add()
        case 2:
            remove()
        case 3:
            update()
        case 4:
            search()
        case 5:
            inv()
        case 6:
              print('okieee')
        case _:
              print('invalid')
      

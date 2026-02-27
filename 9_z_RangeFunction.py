# range() function in Python
# range(10)     >> 0..10 >> 0..9
# range(1,10)   >> 1..9
# range(1,10,2) >> 1,3..9

#1: Print range values
print(range(10))
print(list(range(10)))                      #[0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

print(range(5,10))
print(list(range(5,10)))                    #[5, 6, 7, 8, 9]

#2: Print only odd numbers between 1-10
print(range(1,10,2))
print(list(range(1,10,2)))                  #[1, 3, 5, 7, 9]

#3: Print only even numbers between 1-10
print(list(range(0,10,2)))                  #[0, 2, 4, 6, 8]

#4: Print reverse list
print(list(range(10,1,-1)))                 #[10, 9, 8, 7, 6, 5, 4, 3, 2]
print(list(range(10,1,1)))                  #[] >> Need to check it
print(list(range(10,1)))                    #[] >> Need to check it

#5: Print negative numbers
print(list(range(-10,-5)))                  #[-10, -9, -8, -7, -6]
print(list(range(-10,-5,1)))                #[-10, -9, -8, -7, -6]
print(list(range(-10,-5,-1)))               #[] >> Need to check it
print(list(range(-10,-5,2)))                #[-10, -8, -6]

#6: Print positive and negative numbers
print(list(range(10,-10,-1)))               #[10, 9, 8, 7, 6, 5, 4, 3, 2, 1, 0, -1, -2, -3, -4, -5, -6, -7, -8, -9]



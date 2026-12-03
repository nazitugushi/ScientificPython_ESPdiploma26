class Exercises:

    def ex1(self):
    
        def solve_quadratic_eq(a, b, c):

            D = b**2 - 4*a*c # discriminant
            if a == 0:
               print("Error")    
            elif D < 0:
               print("No Solution")
            elif D == 0:
                x = -b/ (2*a)
                print("One real solution: x=", x)
            else:
                x1 = (-b + D**0.5) / (2*a) # D**0.5 is the square root
                x2 = (-b - D**0.5) / (2*a) 
                print("Two real solutions: x1 =", x1, " x2 =", x2)

        solve_quadratic_eq(0, 3, 2)     
        solve_quadratic_eq(1, 2, 1)      
        solve_quadratic_eq(1, 3, 2) 

    def ex2(self):

        def recaman_sequence(N):
            a_n = 0  # a_0 = 0 
            sequence = [a_n]                          
            for n in range(1, N): # n = 1, 2, ..., N-1
                if a_n - n > 0 and (a_n - n) not in sequence:
                  a_n = a_n - n
                else:
                  a_n = a_n + n
                sequence.append(a_n)
            return sequence

        print(recaman_sequence(3))
        print(recaman_sequence(20))   

    def ex3(self):

        mylist=[1,-99,89,0,234,77,-748,11]
        print(mylist)
        new_list = mylist.copy()
        new_list.sort()
        print(new_list)     

    def ex4(self):

        list1 = {1,3,4,6,7,8,9,10,12,17,68}
        list2 = {3,4,6,7,9, 17}
        print(len(list1))
        print(len(list2))
        common = list1.intersection(list2)
        print(common)

    def ex5(self):

        list1 = []
        tuple1 = (1, 6, 9, 0, 76, 45, 24, 65, 78)
 
        def function(x):
           for y in tuple1:
                print([x,y])

        function(45) 
     
    def ex6(self):

        # Method 1 - Naive
        mylist1 = []
        for x in range(1000):    
            if x % 3 == 0:
                 mylist1.append(x)
        #print(mylist1)

        # Method 2 - List Comprehension 
        mylist2 = []
        #print( [x for x in range(1000) if x % 3 == 0])

        # Method 3 - range()
        init_list = list(range(1000))
        divisible_by_3 = init_list[::3] # Slice starting at 0, ending at the end, skipping by 3
        #print(divisible_by_3)
        

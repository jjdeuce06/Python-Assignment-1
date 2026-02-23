"""
CMSC3380_Assignment1
John Gerega

Program begins with declarations of 2 functions: printup and printdown
    -both functions take x as a parameter
    -both function use the global total variable to keep track of * characters
     printed
    -both functions use a for loop to print * characters

printall(x)
 -starts by making the global total variable and printc equal to the * character
 -starts for loop starting at 1, incrementing by 2, and ending at x+1
 -print statement prints the printc character i times, centers the string, and
  gives the field a width of x
 -total is incremented within the for loop
 -starts another for loop starting at x-2, incrementing by -2, and ending at 0
 -print statement prints the printc character i times, centers the string, and
  gives the field a width of x
 -total is incremented within the for loop
 -total is printed after the loop

main loop
 -run boolean is set to true to start
 -a while loop starts, that will run as long as the run boolean is true
 -user is prompted for an integer
 -total is set to 0
 - using a try statement, make sure the user entered a number
 -check to make sure number is odd and greater than 0, display error message
  if this is true
 -if the user enters nothing, quit the loop and print message
 -otherwise, call printall and pass in x
 -The except message prints an error message and asks the user if they want to keep going
 -Program will either continue or terminate based on user answer
"""



def printall(x):        #Print all function
    global total        #get global total variable
    printc = '*'        #set printc to the * character
    for i in range(1, x+1, 2):  #first for loop, start at one, end at x
        print(f'{printc * (i):^{x}}')   #print i number of printc characters, formatted in the middle, width of x
        total += i                      #add i to the total
    for z in range(x-2, 0, -2):     #second for loop, start at the end-2, end at 0
        print(f'{printc * (z):^{x}}')   #print z number of printc characters, formatted in the middle, width of x
        total += z                      #add z to the total
    print(total)                    #print the total


run = True          #set the run flag to true for the while loop

while (run):
    x = input("Enter an odd number: ")  #prompt user for a number
    total = 0   #declartion of total
    try:
        x = int(x)  #try making x an integer
        if (x % 2 == 0 or x < 0):
            print("Not a valid number, try again")  #number is even, do not continue
        else:
            printall(x)     #call to printall, passing in x
    except:
        print("Not a valid entry")  #Message for the user if a number was not entered
        decision = input("Keep going? (y/n): ") #prompt if the want to continue
        if decision == 'n':             #if they choose no
            run = False                 # Break the loop

print("Done!")  #message for the end of the program




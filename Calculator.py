print ("<--- Main Menu --->")
print ("1:Addition:")
print ("2:Subtraction:")
print ("3:Multiplication:")
print ("4:Division:")

case = int(input("Enter your choice...."))
num1 = int(input("Enter 1 value"))
num2 = int(input("Enter 2 value"))
match case :
 case 1 :
     print("<...Addition...>")
     Addition = num1 + num2
     print(Addition )
 case 2 :
    print ("<...Subtraction...>")
    Subtract = num1 - num2
    print(Subtract)
 case 3 :
    print ("<...Multiplication...>")
    Multiplication = num1 * num2
    print(Multiplication)
 case 4 : 
    print ("<...Division...>")
    Division = num1 / num2
    print(Division)
 case _:
    print("Enter Correct Case")
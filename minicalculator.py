from pandas.core.indexes import multi

number1=int(input("Enter a number: "))
number2=int(input("Enter a number: "))
print("press 1 for addition")
print("press 2 for subtraction")
print("press 3 for multiplication")
print("press 4 for division")

choice=int(input("Enter your choice: 1 to 4"))
if choice==1:
    sum=number1+number2
    print("The sum of",number1,"and",number2,"is",sum)
elif choice==2:
    minus=number1-number2
    print("The minimum of",number1,"and",number2,"is",minus)
elif choice==3:
    multi=number1*number2
    print("The product of",number1,"and",number2,"is",multi)
elif choice==4:
    devide=number1/number2
    print("The product of",number1,"and",number2,"is",devide)
else:
    print("Invalid choice")
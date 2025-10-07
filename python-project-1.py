print()
print()
print("Wecome to the Interctive personal Data Collector")
print("")

name=input("please enter your name :-")

age=int(input("please enter your age:-" ))

height=float(input("please enter your height:-"))


favourite=int(input("please entr your favourite number:-"))

print("Thank you! Here is the information we collected:-")
print()
print()



print("Name:",name,end=" ")
print("(Type:",type(name),end="")
print(",Memory Address:",id(name),end=' ')
print(')')

print("Age:", age,end=" ")
print("(Type:",type(age),end="")
print(",Memory Address:",id(age),end=' ')
print(')')

print("Number:", favourite,end=" ")
print("(Type:",type(favourite),end="")
print(",Memory Address:",id(favourite),end=' ')
print(')')

print("Height:", height,end=" ")
print("(Type:",type(height),end="")
print(",Memory Address:",id(height),end=' ')
print(')')


agesum= 2025 - age
print()
print()
print('Your Birth Yera Is :- ',agesum,end=' ')
print('According to your age !!')
print()
print()



print('Thank you for using the personal Data Collector. Goodbye!')


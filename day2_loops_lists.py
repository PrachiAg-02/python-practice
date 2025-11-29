print("=== Day 2 : Loops and Lists ===")

#-----FOR LOOP-----
print("\nFor loop:Print numbers from 1 to 5")
for i in range(1,6):
    print(i)

#-----WHILE LOOP----
print("\nWhile loop: Countdown from 5 to 1 ")
count = 5
while count > 0:
    print(count)
    count -=1

#----LIST BASICS----
print("\nWorking with lists")

fruits =["apple","mango", "banana"]
print("My fruits list:",fruits)

#add an item
fruits.append("orange")
print("After adding orange:",fruits)

#loop through list
print("\nPrinting each fruit:")
for fruit in fruits:
    print("-",fruits)

#------MINI PROJECT------
#SIMPLE STUDENT MARKS ANALYZER

print("\n====MINI PROJECT: Student Marks Analyzer ====")

marks=[] 

n=int(input("How many subjects"))

for i in range(n):
    m=float(input(f"Enter marks for subject{i+1}:"))
    marks.append(m)

print("\nYour marks:",marks)

total=sum(marks)
average=total/n

print("Total marks:",total)
print("Average marks:",average)

if average >=75:
    print("Result:distinction")
elif average >=60:
    print("Result: First class")
elif average >=40:
    print("Result: Pass")
else:
    print("Result: FAIL")


import random
num=int(input("guess the number:"))
random_number = random.randint(1,10)
print("random number is:" + str(random_number))
if (num==random_number):
    print("Great ! you have find the exact match")
elif (num<random_number):
    print("Too low , try again!")
else:
    print("Too high , try again!")

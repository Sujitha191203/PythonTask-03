import random
ls = ['python','javascript','java','automation','pytest','guvi','selenium']
word = random.choice(ls)
scrambles = ''.join(random.sample(ls,len(ls)))
print("unscramble the word:", scrambles)
guess = input("enter the word:")
if guess == ls:
    print("correct!")
else:
    print("wrong, try again")
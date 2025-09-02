# Problem Statement:
#  You have to write a Word Puzzle Game in which the user has to form
# the correct word out of a given set of characters. In the game the user has to solve this
# puzzle for 5 words, one at a time. Problem words are stored in a list and appear to the user
# in random sequence. Give the user score +1 for each correct answer and give -1 for each
# wrong answer. At last print the final score. You can store any number of words in the list, but
# in each round of the game only 5 words are shown to the user.

import random

my_list=["orange","python","yadav","notice","airoplane","notebook","sequance"]

# select the word of 5 times
select_word=random.sample(my_list,5)
score=0
print ("WELCOME TO WORD PUZZEL GAME")

for word in select_word:
    scramble="".join(random.sample(word,len(word)))
    print ("Rearrange from the valid word")
    print (scramble)


    USER_INPUT= input().strip().lower()

    if  USER_INPUT==word:
        print("correct\n")
        score+=1
    else:
        print ("wrong\n")
        score-=1
print (f"Final score-:{score}") 


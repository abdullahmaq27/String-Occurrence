word = input("please enter a word of your own choice ")
char = input("please type a character that you want to check the occurrence of: ")
a = 0
count = 0
while (a < len(word)):
    if(word[a]==char):
        count = count+1
    a = a+1
print("the total number of times ",char,"has occurred = ",count)
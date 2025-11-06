string = input("plese enter your own word: ")
char = input("input your own character: ")
i = 0
count = 0
while (i < len(string)):
    if (string[i]== char):
        count = count + 1
    i = i + 1 
print("the total number of times ",char,"has occored ",count)
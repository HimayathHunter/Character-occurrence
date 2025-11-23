string = input("Please enter a word for us to check:")
char=input("Please enter the letter you want us to count:")
i=0
count=0
while(i<len(string)):
    if(string[i]==char):
        count=count+1
    i=i+1

print("The total number of time your letter has come in the given word is=", count)
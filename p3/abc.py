def listItems(n):
    index=len(n)-1
    listItems=""
    while(index>=0):
        listItems=listItems+n[index]
        index=index-1
    return listItems
print(listItems("abcdefghi"))

def listItems(n):
    index=0
    listItems=""
    while(index<len(n)):
        listItems=listItems+n[index]+""
        index=index+2
    return listItems
print(listItems("abcdefghi"))

def word(n):
    index=0
    newWord=""
    while(index<len(n)):
        if((index%2)==1):
            newWord=newWord+""
        else:
            newWord=newWord+n[index]
        index=index+1
    return newWord
print(word("abcdefghi"))

def word(n):
    index=0
    length=0
    while(index<len(n)):
        if((index%2)==0):
            length=length+1
        index=index+1
    return length
print(word("a c e g i"))

def list(n):
    wordlist=n.split(" ")
    newword=""
    index=0
    while(index<len(wordlist)):
        newword=newword+listItems(wordlist[index])+""
        index=index+1
    return newword
print(list("abc def ghi"))

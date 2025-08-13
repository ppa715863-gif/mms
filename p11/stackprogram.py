class stack:
    def __init__(self):
        self.items=[]
    def isempty(self):
        return len(self.items)==0
    def push(self,item):
        self.items.append(item)
    def pop(self):
        if self.isempty():
            print("list is empty")
        else:
            item=self.items[-1]
            del(self.items[-1])
            print("the poped item is:",item)
    def display(self):
        if self.isempty():
            print("list is empty")
        else:
            for i in reversed(self.items):
                print(i)
    def peek(self):
        if self.isempty():
            print("list is empty")
        else:
            print("top item is :",self.items[-1])
s=stack()
while (True):
    print("1: push,2:pop,3:display,4:peek,5:exit")
    choice=int(input("enter your chois"))
    if choice==1:
        item=input("enter the item")
        s.push(item)
    elif choice==2:
        s.pop()

    elif choice==3:
        s.display()
    elif choice ==4:
        s.peek()
    else:
        break

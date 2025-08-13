class node:
    def __init__(self,data=None):
        self.data=data
        self.next=None

class singallist:
    def __init__(self):
        self.first=None
    def insetrfirst(self,data):
        temp=node(data)
        if(self.first==None):
            self.first=temp
        else:
            tem.next=self.first
            self.first=temp
    def remvefirst(self):
        if(self.first==None):

            print("list is empty")

        else:
            cur=self.first
            self.first=self.first.next
            print("the deleted item is ",cur.data)

    def display(self):
        if(self.first==None):
            print("list is empty")
            return
        curent=self.first
        while (curent):
            print(curent.data,end="")
            curent=cyrent.next
    def search(self,item):
        if(self.first==None):
            print("list is empty")
            return
        curent=self.first
        found=False
        while curent != None and not found:
            if curent.data==item:
                found=True
            else:
                cutent=curet.next
        if(fount):
            print("item present in the list")
        else:
            print("item not present in the list")
ll=singallist()
while(True):
    c1=int(input("enter your chouns 1:insert,2:remove,3 display 4:search 5:exte"))
    if(c1==1):
        item=int(input("enter your item"))
                 
        ll.insetrfirst(item)
        ll.display()
    elif(c1==2):
        ll.removefirst()
        ll.display()
    elif(c1==3):
        item=int(input("entet the item to surch"))
        ll.search(item)
    elif(c1==4):
        ll.display()
    else:
        break
           






























                                     

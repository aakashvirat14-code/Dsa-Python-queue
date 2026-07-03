
#DAY 5
#QUEUE

#1 enque

queue=[]
queue.append(10)
queue.append(20)
queue.append(30)
queue.append(40)

print(queue)

# 2 pop (dequeue)

print("before pop",queue)
popped=queue.pop(0)
print("after pop",popped)

#3 front
front=queue[0]
print(front)

# 4 rear
rear=queue[-1]
print(rear)

#5 is empty
##1st example
if len(queue) == 0:
    print("empty")
else:
    print("not empty")
    
#2nd example
queue1=[]
if len(queue1) == 0:
    print("empty")
else:
    print("not empty")

#6 reverse a element in a queue

queue=[10,20,30,40]

stack=[]

while queue:
    stack.append(queue.pop(0))
print(stack)
while stack:
    queue.append(stack.pop())
print(queue)

#7 generate binary number using queue

n=5
queue=["1"]

for i in range(n):
    front=queue.pop(0)
    print(front,end=",")
    queue.append(front+"0")
    queue.append(front+"1")

# 8 circular queue

queue=[10,20,30,40]

front=0
rear =len(queue)-1
rear
rear=(rear+1)%(len(queue))
print(rear)

# queue using linked list

class node:
    def __init__(self,data):
        self.data=data
        self.next=None
        
front=None
rear=None

new_node=node(10)
front=rear=new_node

new_node=node(20)
rear.next=new_node
rear=new_node

new_node=node(30)
rear.next=new_node
rear=new_node

temp=front

while temp:
    print(temp.data)
    temp=temp.next

# 10 queue using 2 stack
s1=[]
s2=[]

s1.append(10)
s1.append(20)
s1.append(30)

while s1:
    s2.append(s1.pop())
print(s2.pop())




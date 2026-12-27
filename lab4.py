# # stack
# # stack is lifo

stack = []

# use append to add an item

# empty list
print(stack)
# using append
stack.append(22)
stack.append(11)
stack.append(2)
stack.append(17)
stack.append(3)

print(stack)

# use pop to remove an item in the stack

# pop
stack.pop()
print(stack)
stack.pop()
print(stack)


# peek means to see the last item without removing it 
print(stack[-1])

# to check if stack is empty or not

if len(stack) == 0:
    print("the  stack is empty")
else:
    print("the  stack is not empty")


if not(stack):
    print("the stack is empty")    


# choice program with stack concept

stack = []

 
while True:

    print("---------------------- menu of stack ---------------------")
    print('press "1" for add value')
    print('press "2" for remove value')
    print('press "3" for peek')
    print('press "4" for display stack values')
    print('press "5" for reversing')
    print('press "6" for exit')

    choice = int(input("enter your choice"))
    if choice == 1:
        value = int(input("enter value : "))
        stack.append(value)
        print(value," : pushed into the stack")

    elif choice == 2:
        if not stack:
            print("stack underflow")
        else:
            value = stack.pop()
            print(value," popped from stack")


    elif choice == 3:
        if not stack:
            print("stack is empty")
        else:
            print("top element is ",stack[-1])

    elif choice == 4:
        if not stack:
            print("stack is empty")
        else:
            print("stack values are : ",stack)
    elif choice == 5:
        print(stack[::-1])

    elif choice == 6:
        print("program is ended")
        break
else:
    print("invalid choice")    

# stack with oops

class stack:

    def __init__(self,size):
        self.stack = []
        self.size = size

    def pushval(self,value):
        if len(self.stack) == self.size:
            print("stack overflow")
        else:
            self.stack.append(value)
            print(value," : value is pushed")    


    def popval(self):
        if not self.stack:
            print("stack underflow")
        else:
            print(self.stack.pop()," : value is popped")  

    def topval(self):
        if not self.stack:
            print("stack underflow")
        else:
            print(self.stack[-1]," : value is at top") 

    def displayval(self):
        print(self.stack," : values") 



s = stack(6)

s.pushval(6)
s.pushval(2)
s.pushval(8)
s.pushval(3)

s.displayval()

s.popval()
s.displayval()

s.topval()




# queue

queue = []

# empty list
print(queue)
#endqueue using append
queue.append(22)
queue.append(11)
queue.append(2)
queue.append(17)
queue.append(3)

print(queue)

# peek queue
print(queue[-1])

# dequeue

queue.pop(0)
print(queue)


# choice program with queue concept

queue = []

 
while True:

    print("---------------------- menu of queue ---------------------")
    print('press "1" for add value')
    print('press "2" for remove value')
    print('press "3" for frontvalues')
    print('press "4" for display queue values')
    print('press "5" for exit')

    choice = int(input("enter your choice : "))
    if choice == 1:
        value = int(input("enter value : "))
        queue.append(value)
        print(value," : pushed into the queue")

    elif choice == 2:
        if not queue:
            print("queue underflow")
        else:
            value = queue.pop(0)
            print(value," popped from queue")


    elif choice == 3:
        if not queue:
            print("queue is empty")
        else:
            print("front element is ",queue[0])

    elif choice == 4:
        if not queue:
            print("queue is empty")
        else:
            print("queue values are : ",queue)

    elif choice == 5:
        print("program is ended")
        break
else:
    print("invalid choice") 


# queue with oops concept

class queue:

    def __init__(self,size):
        self.queue = []
        self.size = size

    def endqueue(self,value):
        if len(self.queue) == self.size:
            print("queue overflow")
        else:
            self.queue.append(value)
            print(value," : value is added to the queue")    


    def dequeue(self):
        if not self.queue:
            print("queue underflow")
        else:
            print(self.queue.pop(0)," : value is popped")  

    def frontval(self):
        if not self.queue:
            print("queue underflow")
        else:
            print(self.queue[0]," : value is at front") 

    def displayval(self):
        print(self.queue," : values") 



q = queue(6)

q.endqueue(6)
q.endqueue(2)
q.endqueue(8)
q.endqueue(3)

q.displayval()

q.dequeue()
q.displayval()

q.frontval()


# ---------------------------------------------------------------------------------------------------------------
# binary search
print(" ---------------------------------------------------------------------------------------------------------------")
numbers = [8,33,51,9,21,55,77,90,91,66,44]
numbers.sort()
low = 0
high = len(numbers)-1

search = int(input("enter number to search : "))
# search = 33
while (low <= high):
    mid = (low+high)//2

    print("lowest index is : ",low ,"mid index number is : ",mid ,"highest number index is : ",high)

    if numbers[mid] == search:
        print("you have successfully found the number : ",search ,"found at index : ",mid)
        break
    elif numbers[mid] < search :
        low = mid + 1
    else:
        high = mid-1
else:
    print("invalid number to search") 

print(" ---------------------------------------------------------------------------------------------------------------")              
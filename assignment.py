# You can remove 'pass' if you written code in the function
# Do NOT use .append() or .pop() inside Enqueue() and Dequeue() - move the pointers yourself.

# Exercise 1
Queue = []
HeadPointer = -1
TailPointer = -1
NumberItems = 0
# Write code here to fill Queue with 5 elements, all -1


def IsEmpty():
    # Write your code here
    return NumberItems == 0
 



def IsFull():
    # Write your code here
    return NumberItems == 5


# Exercise 2
def Enqueue(Data):
    # Write your code here
   TailPointer, NumberItems
    if IsFull():
        return False
    if IsEmpty():
        HeadPointer = 0
        TailPointer = 0
    else:
        TailPointer = TailPointer + 1
        if TailPointer == 5:
            TailPointer = 0
    Queue[TailPointer] = Data
    NumberItems = NumberItems + 1
    return True

# Exercise 3
def Dequeue():
    # Write your code here
    global Queue, HeadPointer, TailPointer, NumberItems
    if IsEmpty():
        return -1
    Item = Queue[HeadPointer]
    HeadPointer = HeadPointer + 1
    if HeadPointer == 5:
        HeadPointer = 0
    NumberItems = NumberItems - 1
    if IsEmpty():
        HeadPointer = -1
        TailPointer = -1
    return Item


# Exercise 4
def Peek():
    if IsEmpty():
        return -1
    return Queue[HeadPointer]

def ShowQueue():
    Result = ""
    Index = HeadPointer
    for Count in range(NumberItems):
        if Count > 0:
            Result = Result + " "
        Result = Result + str(Queue[Index])
        Index = Index + 1
        if Index == 5:
            Index = 0
    return Result

# Exercise 5
def Playlist(Songs, Plays):
    global Queue, HeadPointer, TailPointer, NumberItems
    # Start with an empty queue
    Queue = [-1, -1, -1, -1, -1]
    HeadPointer = -1
    TailPointer = -1
    NumberItems = 0
 
    for Song in Songs:
        Enqueue(Song)
 
    Played = []
    for Count in range(Plays):
        Song = Dequeue()
        if Song == -1:
            break
        Played.append(Song)
        Enqueue(Song)
    return Played

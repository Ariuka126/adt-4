# You can remove 'pass' if you written code in the function
# Do NOT use .append() or .pop() inside Enqueue() and Dequeue() - move the pointers yourself.

# Exercise 1
Queue = [-1, -1, -1, -1, -1]
HeadPointer = -1
TailPointer = -1
NumberItems = 0
# Write code here to fill Queue with 5 elements, all -1


def IsEmpty():
    return NumberItems == 0
 



def IsFull():
    # Write your code here
    return NumberItems == 5


# Exercise 2
def Enqueue(Data):
    # Write your code here
global Queue, HeadPointer, TailPointer, NumberItems
    if IsFull():
        return False
    if IsEmpty():
        HeadPointer = 0
        TailPointer = 0
    else:
        TailPointer += 1
        if TailPointer == 5:
            TailPointer = 0
    Queue[TailPointer] = Data
    NumberItems += 1
    return True
# Exercise 3
def Dequeue():
    # Write your code here
global Queue, HeadPointer, TailPointer, NumberItems
    if IsEmpty():
        return -1
    item = Queue[HeadPointer]          # save before moving pointer
    HeadPointer += 1
    if HeadPointer == 5:
        HeadPointer = 0
    NumberItems -= 1
    if NumberItems == 0:               # queue now empty
        HeadPointer = -1
        TailPointer = -1


# Exercise 4
def Peek():
if IsEmpty():
        return -1
    return Queue[HeadPointer]

def ShowQueue():
    if IsEmpty():
        return ""
    result = []
    index = HeadPointer
    for _ in range(NumberItems):
        result.append(str(Queue[index]))
        index += 1
        if index == 5:
            index = 0
    return " ".join(result)

# Exercise 5
def Playlist(Songs, Plays):
global Queue, HeadPointer, TailPointer, NumberItems
    Queue = [-1] * 5
    HeadPointer = -1
    TailPointer = -1
    NumberItems = 0

    
    for song in Songs:
        if not Enqueue(song):
            break

    played = []
    for _ in range(Plays):
        song = Dequeue()
        if song == -1:
            break
        played.append(song)
        Enqueue(song)          # put back at the end
    return played

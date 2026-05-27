#queue implementation using normal,enqueue,dequeue

# normal queue
# from collections import deque
# import queue
# queue =deque()


#enqueue
# queue.append(10)
# queue.append(20)
# queue.append(30)
# print("queue:",queue)


#dequeue
# print("dequeued:",queue.popleft())
# print("queue after dequeue:",queue)


# implementation using list
# queue=[]
# queue.append('a')
# queue.append('b')
# queue.append('c')
# print("intial queue")
# print(queue)
# print("\n elements dequeued from queue")
# print(queue.pop(0))
# print(queue.pop(0))
# print(queue.pop(0))
# print("\n queue after removing elements")
# print(queue)


#implementation using QUEUE
# from queue import Queue
# q=Queue(maxsize=3)
# print(q.qsize())
# q.put('a')
# q.put('b')
# q.put('c')
# print("\n full :",q.full())
# print("\n elements dequeued from the queue")
# print(q.get())
# print(q.get())
# print(q.get())
# print("\n empty:",q.empty())
# q.put(1)
# print("\n empty:",q.empty())
# print("full:",q.full())


#implementation of circular queue
class CircularQueue:
    def __init__(self,size):
        self.size = size
        self.queue = [None]*size
        self.front = self.rear = -1

    def  enqueue(self, data):
        if(self.rear + 1) % self.size == self.front:
            print("Queue is full")
        elif self.front == -1:
            self.front = self.rear = 0
            self.queue[self.rear] = data
        else:
            self.rear = (self.rear+1) % self.size
            self.queue[self.rear]=data

    def dequeue(self):
        if self.front == -1:
            print("Queue is empty")
        elif self.front == self.rear:
            temp = self.queue[self.front]    
            self.front = self.rear = -1
            return temp
        else:
            temp = self.queue[self.front]
            self.front = (self.front+1)%self.size
            return temp

cq=CircularQueue(5)     
cq.enqueue(10)
cq.enqueue(20)
print("Dequeued:",cq.dequeue())
   
# l=[1,2,3,4,5]
# print([None]*5)


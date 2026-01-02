#!/usr/bin/env python3

from enum import Enum
from random import choice, randint, random
from set_queue import SetQueue

MAX_SIZE = 10


class QueueAction(Enum):
    PUT = 1
    GET = 2

q = SetQueue(MAX_SIZE)

def print_queue():
    print("priority queue:", [i for i in q.priority_queue], end=' ')
    print("queue:", [i for i in q.queue])

def put_after_putpriority():
    q.put_priority(1)
    print_queue()
    q.put(2)
    print_queue()

def random_put_get(times=100):
    for _ in range(times):
        action = choice(list(QueueAction))
        print(_, len(q.queue))
        if action == QueueAction.PUT:
            print("Queue full? (q.not_full locked):", q.not_full._lock.locked())
            if len(q.queue) >= MAX_SIZE - 1:
                print("Cannot put on queue, it's full")
            else:
                v = random()
                if randint(0,1):
                    print(f"Putting {v} on the queue with priority")
                    q.put_priority(v)
                else:
                    print(f"Putting {v} on the queue")
                    q.put(v)
        elif action == QueueAction.GET:
            if len(q.queue):
                v = q.get()
                print(f"Got value from queue: {v}")
            else:
                print("Cannot get from queue, it's empty")
        else:
            raise Exception("fuck")

put_after_putpriority()

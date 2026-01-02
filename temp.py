#!/usr/bin/env python3

from enum import Enum
from random import choice, randint, random
from set_queue import SetQueue
from time import sleep

MAX_SIZE = 10


class QueueAction(Enum):
    PUT = 1
    GET = 2

q = SetQueue(MAX_SIZE)

def queuelist():
    return [i for i in q.queue]

def queuelist_prio():
    return [i for i in q.priority_queue]

def print_queue():
    print("priority queue:", queuelist_prio(), end=' ')
    print("queue:", queuelist())

tracking_queue = []
tracking_queue_prio = []
for i in range(100):
    print()
    action = choice(list(QueueAction))
    if action == QueueAction.PUT:
        print("Queue size:", q.qsize())
        if q.qsize() >= MAX_SIZE:
            print("Cannot put on queue, it's full")
        else:
            v = i#random()
            if randint(0,1):
                print(f"Putting {v} on the queue with priority")
                q.put_priority(v)
                tracking_queue_prio.insert(0,v)
            else:
                print(f"Putting {v} on the queue")
                q.put(v)
                tracking_queue.insert(0,v)
    elif action == QueueAction.GET:
        if q.qsize():
            v = q.get()
            if len(queuelist_prio()) > 0:
                expected = tracking_queue_prio[-1]
                assert v == expected, f"Expected {expected} (prio), got {v}"
                tracking_queue_prio.pop()
            else:
                expected = tracking_queue[-1]
                assert v == expected, f"Expected {expected}, got {v}"
                tracking_queue.pop()
            print(f"Got value from queue: {v}")
        else:
            print("Cannot get from queue, it's empty")
    else:
        raise Exception("fuck")
    print_queue()

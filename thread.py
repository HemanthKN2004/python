# import threading
#
# # Shared condition and number
# condition = threading.Condition()
# number = 1
# MAX = 100
#
# def print_odd():
#     global number
#     while number <= MAX:
#         with condition:
#             if number % 2 == 0:  # Wait if it's even
#                 condition.wait()
#             print("Odd:", number)
#             number += 1
#             condition.notify()  # Wake up the even thread
#
# def print_even():
#     global number
#     while number <= MAX:
#         with condition:
#             if number % 2 != 0:  # Wait if it's odd
#                 condition.wait()
#             print("Even:", number)
#             number += 1
#             condition.notify()  # Wake up the odd thread
#
# # Create threads
# t1 = threading.Thread(target=print_odd)
# t2 = threading.Thread(target=print_even)
#
# # Start threads
# t1.start()
# t2.start()
#
# # Wait for both threads to finish
# t1.join()
# t2.join()
#
# print("Done!")
#

import time
from threading import Thread
from time import sleep


class Demo(Thread):
    def run(self):
        for i in range(1,100):
            if i%2!=0:
                print(i)
                time.sleep(3)
class Demo1(Thread):
    def run(self):
        for i in range(1,100):
            if i%2==0:
                print(i)
                time.sleep(3)
d1 = Demo()
d2 = Demo1()
d1.start()
d2.start()

# Your name: Oli Cruise
# Your student ID: 201823825
# You state that the code submitted is wholly written by yourself. 
# Date: 21/10/2025

states = { "red":4, "red_amber":3, "green":5, "amber":3 }
import sys

maxtime = int(input())  # read an integer number of steps (>0)

systime = 000
state = "red"



# Simulate the traffic light system up to time=maxtime in 1-second steps

while systime <= maxtime:
    for state,time in states.items():
        for i in range(time):
            if systime > maxtime:
                sys.exit()
            else:
                print(f"Time {systime:03} State {state}")
                systime += 1


    

# At the end of each step you should output the time and state using the statement on line 14

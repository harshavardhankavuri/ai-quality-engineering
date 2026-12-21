"""Week 1 assignment: your first script.

Run it from the python-foundations folder:
    python week01_environment/hello.py
"""

# TODO 1: print a welcome message.
print("Welcome to week01")
# TODO 2: read the user's name with input().
name = input("User's name: ")
# TODO 3: print a formatted greeting that includes the name.
print('Welcome to week01: '+name)
# TODO 4: print the Python version you are running (hint: the sys module).
import sys
print('Python Version:', sys.version)
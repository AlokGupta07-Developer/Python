# Write a python program to print the contents of a directory using the OS module. Search online for the function which does  that.

import os

directory = "/Backend"

contents = os.listdir(directory)

for item in contents:
    print(item)

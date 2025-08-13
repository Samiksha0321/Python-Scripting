import os
import json
import shutil # Used for copy, override operations
from subprocess import PIPE, run # Used to compile and run the GO code
import sys # Used to get access to command line arguments

if __name__ == "__main__":
    args = sys.argv
    print(args)
    
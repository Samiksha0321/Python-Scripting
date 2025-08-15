import os
import json
import shutil # Used for copy, override operations
from subprocess import PIPE, run # Used to compile and run the GO code
import sys # Used to get access to command line arguments


GAME_DIR_PATTERN = "game"


def find_all_game_paths(source):
    pass

def main(source, target):
    cwd = os.getcwd()
    source_cwd = os.path.join(cwd, source)
    target_cwd = os.path.join(cwd, target)

if __name__ == "__main__":
    args = sys.argv
    
    # print(args)
        # run: python3 get_game_data.py data new_data ('data' 'new_data' are the command line arguments)
        # -> ['get_game_data.py', 'data', 'new_data']
        
    if len(args) != 3:
        raise Exception("You must pass a source and a target directory - only.")
    
    source, target = args[1:]
    main(source, target)
    
import sys
import shlex
from pathlib import Path

def batch_execution(filepath):
    path = Path(__file__).with_name(filepath)
    cmd_file_path = str(path.absolute())
    try:
         cmd_file = open(cmd_file_path)
    except IOError:
        print("file Not Found")
        sys.exit(1)
    for line in cmd_file:
        line = line.rstrip()
        split = shlex.split(line, comments=True)
        if len(split) > 0:
            print(line)
            # add execution logic
            continue
        else:
           continue
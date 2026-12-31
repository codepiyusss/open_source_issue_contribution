import sys
import shlex

def batch_execution(filepath):
    try:
         cmd_file = open(filepath)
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
           
    

batch_execution("commands.txt")
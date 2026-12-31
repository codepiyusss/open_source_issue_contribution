import sys
import shlex
from pathlib import Path
import io
from contextlib import redirect_stderr

import io
from contextlib import redirect_stderr


def batch_execution(filepath):
    import contextlib
    import io
    from fixit.cli import main, build_parser

    parser = build_parser()
    import contextlib
    import io
    from fixit.cli import main, build_parser

    parser = build_parser()
    path = Path(__file__).with_name(filepath)
    cmd_file_path = str(path.absolute())


    try:
        cmd_file = open(cmd_file_path)
        cmd_file = open(cmd_file_path)
    except IOError:
        print("file Not Found")
        sys.exit(1)


    for line in cmd_file:
        unsplit_line = line
        unsplit_line = line
        line = line.rstrip()
        lexer = shlex.split(line, posix=True, comments=True)
        line = lexer
        if line:
            try:
                with contextlib.redirect_stderr(io.StringIO()):
                    parser.parse_args(line)

                result = main(line)

            except SystemExit:
                print(f"Invalid command: {unsplit_line}")

            
                
            
                
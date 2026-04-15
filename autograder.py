### section11/autograder.py

import sys
import subprocess
import re

if len(sys.argv) != 3:
    sys.exit('Usage: python3 autograder.py python_script text_file')

# Uncomment this statement for a refresher on what sys.argv contains
# print(sys.argv)

python_script = sys.argv[1]
text_file = sys.argv[2]

sys.argv = ['python3', python_script]

# Run the python_script with text_file as user input
result = subprocess.run(sys.argv, input=text_file, text=True, capture_output=True)
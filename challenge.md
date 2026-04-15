### Build an autograder

An autograder is a program that runs some other program on one or more inputs and then returns information about that program's output. That information might be feedback or a score that describes how well the input program achieves its specification. 

For this team project, you are going to write an autograder that determines whether or not a Python script correctly implements the first task of Pset #1. It will print a simple message that says whether or not the input script does this. In the case where it does not meet the specification, your autograder's message should include some helpful information about why the script's output is incorrect.

Here are examples of what your autograder's feedback could look like. First, on a correct script:

```
section11/ $ python3 autograder.py pset1a.py Cat11.txt
1 The sun did not shine.
2 It was too wet to play.
3 So we sat in the house
4 All that cold, cold wet day.
5 
6 I sat there with Sally.
7 We sat there, we two.
8 And I said, "How I wish
9 We had something to do!"
10 
11 Too wet to go out
✅ AUTOGRADER: Output looks great!
```

And then on a script with a design error:

```
section11/ $ python3 autograder.py pset1a.py Cat11.txt
The sun did not shine.
It was too wet to play.
So we sat in the house
All that cold, cold wet day.

I sat there with Sally.
We sat there, we two.
And I said, "How I wish
We had something to do!"

Too wet to go out
‼️ AUTOGRADER: Expected each line to start with a line number, followed by one space.
```

**Step 1.** The first task of Pset #1 was to write a script that asked for a text file as input, and then printed the lines of that file to the Terminal with a line number appended to the start of each line. To remember what that looks like, run the version of `pset1a.py` in this directory, which is a correct implementation of that task.

**Step 2.** Open `autograder.py`. This script takes two command-line inputs: the name of a Python script and the name of a text file. It uses the `subprocess` module to run the input Python script on the input text file. You can run it with a command like this, although it doesn't print anything yet.

```
python3 autograder.py pset1a.py Cat11.txt
```

In this script, the `subprocess.run` method returns an object named `result`, which contains information about what happened when the input Python script (e.g., `pset1a.py`) was run on the input text file (e.g., `Cat11.txt`).

**Step 3.** Chapter 13 classifies the types of errors we make in our scripts into syntax errors, runtime errors, design errors, and missed constraints. The first two of those categories always stop the interpreter dead in its tracks and produce error messages. Thanks to the input parameters in the call to `subprocess.run`, any error message gets saved as text to `result.stderr`. 

Add some code to `autograder.py` that checks the if `result.stderr` is not empty. If it is not empty:
- Print a message explaining that the input program has a syntax or runtime error. (This makes it more clear that the error message that follows came from `pset1a.py` rather than your `autograder.py` script.)
- Print the contents of `result.stderr`. 
- Terminate the autograder script using `sys.exit()`.

Test it by modifying `pset1a.py` so that it has a syntax or runtime error. Here's an example of what your script's output could look like:

```
section11/ $ python3 autograder_sol.py pset1a.py Cat11.txt
‼️ AUTOGRADER: Program terminated with a syntax or runtime error. Message reproduced below.
  File "/workspaces/190783897/section11/pset1a.py", line 7
    with open('txts/' + my_book) as my_open_book
                                                ^
SyntaxError: expected ':'
```

**Step 4.** Now it's time to handle design errors -- instances where the interpreter runs the code without errors, but the result doesn't solve the problem as specified. (This is the last category of error that your autograder will check for. Missed constraints, like time or memory usage, were not relevant to this problem set, but could definitely be something worth checking for if you were writing an autograder for an Act II problem set.) Brainstorm versions of output that you might see if `pset1a.py` had design errors. Feel free to modify `pset1a.py` to try to reproduce those errors you think of.

> **Answer on Gradescope:** List 3-5 possible design errors that you might want your autograder to be able to identify in `pset1a.py`'s output.

**Step 5**. The `input` prompt in `pset1a.py`'s output (e.g. "What book would you like to print with line numbers?") requires special handling. To understand why, print out `result.stdout` in `autograder.py`. Notice that the `input` prompt gets printed on the same line as the first line of the story:

```
section11/ $ python3 autograder.py pset1a.py Cat11.txt
What book would you like to print with line numbers? 1 The sun did not shine.
2 It was too wet to play.
```

Compare that to the printouts you see when you run `pset1a.py` directly:
```
section11/ $ python3 pset1a.py                        
What book would you like to print with line numbers? Cat11.txt
1 The sun did not shine.
2 It was too wet to play.
```
When you run `pset1a.py` directly, everything that was printed to the Terminal as the program ran was what operating systems call *standard output*, with one exception. Anything that you typed using your keyboard (e.g., 'Cat11.txt'), is *standard input*.

But when `pset1a.py` is run as a *subprocess* from `autograder.py`, standard input comes not from your keyboard but from the `input` parameter to `subprocess.run`. That's why you don't see "Cat11.txt" or a newline printed before "1 The sun did not shine." 

When checking the output of `pset1a.py`, your autograder should ignore this prompt that appears on the first line of `results.stdout`. One way to do this is to remove it from `result.stdout` altogether. The tricky part of this is that the first line of `result.stdout` can look different depending on how `pset1a.py` is written (think about the design errors your autograder will catch). When you want to match a *pattern* instead of an exact string, regular expressions are handy! Add this code to `autograder.py` to remove the prompt from `result.stdout`. Test it by printing `result.stdout` after it.

```python
prompt_match = re.match(r'(.*?)(?:1.*)?The sun did not shine\.$', result.stdout)
if prompt_match:
    result.stdout = result.stdout.replace(prompt_match.group(1), '')
```

**Step 6.** It's time for you write code that analyzes the output of `result.stdout` for design errors in `pset1a.py`. Write some comments in `autograder.py` that describe the cases your autograder might encounter. For each possible design error you brainstormed in the earlier step, write what the message the autograder should print to the Terminal in response. Think about what message you would have found most helpful to yourself in the first week of class. Obviously, your autograder should instead print a success message when the output in `result.stdout` is completely correct.

If you need some inspiration, some commmon design errors we saw on this pset task include:
- the simplest: not printing line numbers at the start of each line
- printing the same line number (like 1) at the start of every line
- printing more than one space between a line number and the text
- printing an extra blank line after each line of the story
- printing one more line number than there are lines in the story
- printing 0 as the first line number (instead of 1)

You may be tempted to solve this problem by creating a file containing `pset1a.py`'s expected output on `Cat11.txt` and then comparing that file's contents to `result.stdout`. But `pset1a.py` works on any input text file, and so your autograder should, too. You can use `Cat85.txt` to test your work.

You'll need to consider what pattern appears in a correct line of output, as well as what patterns appear in incorrect lines of output. Hopefully by now you are realizing that regular expressions are (again) a helpful tool for some of these patterns!

Test your code incrementally and frequently. You can do this by introducing design errors to `pset1a.py` and then running `python3 autograder.py pset1a.py Cat11.txt` to see what message your autograder prints.

> **TIP:** an easy way to test different regular expressions is with the interactive interpreter. You'll need to first type `import re`. Define some string for which you are trying to match (or not match) with a regular expression. Then, play with whatever regular expression function you are working on, like in this example:

```
section11/ $ python3
>>> import re
>>> the_line = 'What book would you like to print with line numbers? 1 The sun did not shine.'
>>> the_prompt = re.match(r'(.*?)(?:1.*)?The sun did not shine\.$', the_line)
>>> the_prompt
<re.Match object; span=(0, 77), match='What book would you like to print with line numbe'>
>>> the_prompt.group(1)
'What book would you like to print with line numbers? '
```
> When your autograder catches what you think are the most common possible design errors, **upload** your final version of `autograder.py` to the last question on Gradescope.

**Going beyond (optional).** If you are interested in taking this work further, you could try turning your Python script into a shell script so that the command line that you run in the Terminal is shorter. For example, instead of typing `python3 autograde.py pset1a.py Cat11.txt`, can you make a shell script that allows you to run something shorter like `autograde pset1a.py Cat11.txt`. See the end of Chapter 13 in the textbook to find out how!

Version 20260415
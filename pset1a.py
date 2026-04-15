""" A correct solution for pset #1, part a """

my_book = input('What book would you like to print with line numbers? ')

# Walk through each line in the book and print it with its line number.
line_num = 0
with open('txts/' + my_book) as my_open_book:
    while True:
        the_line = my_open_book.readline()
        if the_line == '':
            break

        line_num += 1
        print(line_num, the_line, end='')

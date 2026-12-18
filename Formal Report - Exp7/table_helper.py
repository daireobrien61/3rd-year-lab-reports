# Helper script to convert the data from excel into seperate latex tables.
import re

with open("Experiment 7.csv") as file:
    text = file.read().split("\n") # Splits the data at each line.
    
condition = re.compile("[^,]")
# Regex that checkss if theres any number of non comma characters
# As excel saves every line with the same number of commas

tables = [[], [], [], [], [], [], [], [], []]
index = 0
last_empty = False
for line in text:
    if not condition.search(line) and not last_empty:
        index += 1
        # If it finds an empty line move onto the next table.
        last_empty = True
    elif not condition.search(line):
        pass
    else:
        last_empty = False
        tables[index].append(line.split(","))


def remove_empty(arr_in):
    arr_out = []
    for line in table:
        new_line = []
        for seq in line:
            if len(seq) != 0:
                try:
                    float(seq)
                except Exception:
                    new_line.append(seq)
                else:
                    new_line.append("$" + seq + "$")

            else:
                pass
        arr_out.append(new_line)
    return arr_out

for table in tables:
    
    table = remove_empty(table)
    lens = []
    for i in table:
        lens.append(len(i))
    print("\\begin{tabular}{|c|" + "c|"*max(lens) + "}")
    for line in table:
        print("\t\\hline")
        print("\t", end = "")
        to_print = ""
        for item in line:
            to_print = to_print + item + " & "
        print(to_print[:-2], end = " \\\\\n")
    print("\\end{tabular}")
    print("*"*16)

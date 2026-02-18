import math
def digits(line):
	return list(filter(lambda x: x.isdecimal(), list(line)))

out = 0
with open("p4.txt", "r") as file:
	lines = list(map(lambda x: x.strip(), file.readlines()))
	counts = [1 for i in range(len(lines))]

	for row, line in enumerate(lines):
		line_new = line.split(": ")[1]
		wins = line_new.split(" | ")[0].split(" ")
		mine = line_new.split(" | ")[1].split(" ")
		count = 0
		for num in mine:
			if num.isdecimal() and num in wins:
				count += 1
		for i in range(row+1, min(row+1+count, len(lines))):
			counts[i] += counts[row]

print(sum(counts))

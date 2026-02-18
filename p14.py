from utils import *
out = 0

def count_weight(board):
	tot = 0
	counts = [0 for i in range(len(board)+1)]
	for i, row in enumerate(board):
		# print(row)
		for char in row:
			if char == "O":
				counts[len(board) - i] += 1
				tot += len(board) - i
	# print(counts)
	return tot

def cycle(board):
	board = list(map(lambda x: [board[i][x] for i in range(len(board))], range(len(board[0]))))
	for col in board:
		fall = 0
		for i in range(len(col)):
			if col[i] == "#":
				fall = i+1
				continue
			if col[i] == "O":
				col[i] = "."
				col[fall] = "O"
				fall += 1
	return list(map(lambda x: [board[i][x] for i in range(len(board))], range(len(board[0]))))

with open("p14.txt", "r") as file:
	lines = file.read().split("\n")
	counts = []
	checks = []
	found = -1
	for c in range(1000000000):
		for i in range(4):
			lines = cycle(lines)
			
			# print(count)
			lines = list(zip(*lines[::-1]))
			count = count_weight(lines)
		
		modifiedlines = "".join(list(map(lambda x: "".join(x), lines)))

		if modifiedlines in checks:
			found = checks.index(modifiedlines)
			break
		counts.append(count)
		checks.append(modifiedlines)
		# print(len(checks))
		# print(count)
	cycle_start = found
	cycle_ind = (1000000000 - cycle_start+1) % (len(counts)-cycle_start)
	print(counts[cycle_ind])

	print(counts)
# print(counts)
# print(out)
from utils import *
out = 0

energized = []
visited = []
moves = [(0,1), (-1,0), (0, -1), (1, 0)]
def beam(pos, dir, board):
	while 0 <= pos[0] < len(board) and 0 <= pos[1] < len(board[0]) and not visited[pos[0]][pos[1]][dir]:
		curr_tile = board[pos[0]][pos[1]]
		energized[pos[0]][pos[1]] = True
		visited[pos[0]][pos[1]][dir] = True
		new_dir = 0
		if curr_tile == ".":
			new_dir = dir
		if curr_tile == "\\":
			if dir == 0:
				new_dir = 3
			if dir == 1:
				new_dir = 2
			if dir == 2:
				new_dir = 1
			if dir == 3:
				new_dir = 0
		if curr_tile == "/":
			if dir == 0:
				new_dir = 1
			if dir == 1:
				new_dir = 0
			if dir == 2:
				new_dir = 3
			if dir == 3:
				new_dir = 2
		if curr_tile == "-":
			if dir % 2 == 0:
				new_dir = dir
			else:
				new_dir = 0
				beam([pos[0], pos[1]-1], 2, board)
		if curr_tile == "|":
			if dir % 2 == 1:
				new_dir = dir
			else:
				new_dir = 3
				beam([pos[0]-1, pos[1]], 1, board)
		pos = [pos[0] + moves[new_dir][0], pos[1] + moves[new_dir][1]]
		dir = new_dir



with open("p16.txt", "r") as file:
	lines = file.read().split("\n")
	for d in range(2):
		for r in range(len(lines)):
			count = 0
			energized = [[False for i in lines[0]] for j in lines]
			visited = [[[False for i in range(4)] for j in lines[0]] for o in lines]
			beam([r,d*(len(lines[0])-1)], 2*d, lines)
			for row in energized:
				count += row.count(True)
			out = max(out, count)

	for d in range(2):
		for c in range(len(lines[0])):
			count = 0
			energized = [[False for i in lines[0]] for j in lines]
			visited = [[[False for i in range(4)] for j in lines[0]] for o in lines]
			beam([d*(len(lines)-1), c], 2*(1-d)+1, lines)
			for row in energized:
				count += row.count(True)
			out = max(out, count)
print(out)
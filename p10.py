from utils import *
out = 0

max_loop = 0
def bfs(x,y, board):
	global max_loop
	visited = [[0 for x in board[0]] for y in board]
	ind = 0
	q = [(y,x, 0)]
	while ind < len(q):
		r,c,d = q[ind]
		ind += 1
		if board[r][c] == "S":
			max_loop = max(max_loop, d)
		if visited[r][c]:
			continue
		visited[r][c] = 1
		moves = {"|": [(1,0), (-1,0)],
				 "-": [(0, 1), (0, -1)],
				 "L": [(-1, 0), (0, 1)],
				 "J": [(-1, 0), (0, -1)],
				 "7": [(1, 0), (0, -1)],
				 "F": [(1, 0), (0, 1)],
				 ".": [],
				 "S": [(1,0), (-1,0), (0, 1), (0, -1)]
		}

		for move in moves[board[r][c]]:
			new_pos = (r+move[0], c+move[1], d+1)
			if 0 <= new_pos[0] < len(board[0]) and 0 <= new_pos[1] < len(board):
				q.append(new_pos)
	print(visited)


with open("p10.txt", "r") as file:
	board = file.read().split("\n")
	
	for i in range(len(board)):
		for j in range(len(board[i])):
			if board[i][j] == "S":
				bfs(i, j, board)
				break


print(max_loop)
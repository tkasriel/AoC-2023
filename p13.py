from utils import *
out = 0

def listMirrors(board):
	out = []
	for col in range(len(board)-1):
		isMirror = True
		# print (col, range(0, min(len(transposeboard) - col-1, col+1)))
		for i in range(0, min(len(board) - col-1, col+1)):
			# print(col+i, len(transposeboard))
			# if col == 0:
				# print(col+i+1, len(transposeboard))
				# print(col-i, len(transposeboard))
			if board[col-i] != board[col+i+1]:
				isMirror = False
				break
		if isMirror:
			# print(col)
			out.append(col+1)
	return out

with open("p13.txt", "r") as file:
	blocks = file.read().split("\n\n")
	for block in blocks:
		board = list(map(list, block.split("\n")))

		transposeboard = list(map(lambda x: [board[i][x] for i in range(len(board))], range(len(board[0]))))
		colMi = listMirrors(transposeboard)
		rowMi = listMirrors(board)
		exit = False
		for i in range(len(board)):
			for j in range(len(board[0])):
				board[i][j] = "#" if board[i][j] == "." else "."
				transposeboard[j][i] = board[i][j]
				newCol = listMirrors(transposeboard)
				newRow = listMirrors(board)
				for col in newCol:
					if col not in colMi:
						out += col
						exit = True
				for row in newRow:
					if row not in rowMi:
						out += 100*row
						exit = True
				if exit:
					break
				# if newCol != colMi or newRow != rowMi:
				# 	out += sum(newCol)
				# 	out += 100*sum(newRow)
				# 	exit = True
				# 	break
				board[i][j] = "#" if board[i][j] == "." else "."
				transposeboard[j][i] = board[i][j]
			if exit:
				break
		# out += sum(listMirrors(transposeboard))
		# out += 100*sum(listMirrors(board))

print(out)
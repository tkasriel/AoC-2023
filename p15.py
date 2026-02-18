from utils import *
out = 0

def hash(part):
	count = 0
	for char in part:
		count += ord(char)
		count = (count * 17) % 256
	return count

boxes = [[] for i in range(256)]
box_foc = [[] for i in range(256)]
with open("p15.txt", "r") as file:
	lines = file.read().strip().split(",")
	for part in lines:
		if part[-1] == "-":
			name = part[:-1]
			ind = hash(part[:-1])
			if name in boxes[ind]:
				index = boxes[ind].index(name)
				boxes[ind][index] = -1
				box_foc[ind][index] = -1
		else:
			name = part.split("=")[0]
			ind = hash(name)
			if name in boxes[ind]:
				index = boxes[ind].index(name)
				box_foc[ind][index] = int(part.split("=")[1])
			else:
				boxes[ind].append(name)
				box_foc[ind].append(int(part.split("=")[1]))
	
	for i in range(len(boxes)):
		boxes[i] = list(filter(lambda x: x != -1, boxes[i]))
		box_foc[i] = list(filter(lambda x: x != -1, box_foc[i]))


	# print(box_foc)
	for i in range(len(boxes)):
		for j in range(len(boxes[i])):
			out += (1+i) * (j+1) * box_foc[i][j]



print(out)
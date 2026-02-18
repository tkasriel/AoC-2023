from utils import *
out = 0

with open("p9.txt", "r") as file:
	lines = file.read().split("\n")
	for line in lines:
		numline = list(map(int, line.split()))
		adds = [numline]
		while any(adds[-1]):
			temp = []
			for i in range(len(adds[-1][:-1])):
				temp.append(adds[-1][i+1]-adds[-1][i])
			adds.append(temp)
		
		sout = 0
		# print(adds)
		for i in range(len(adds)):
			sout = adds[-i-1][0] - sout
			# print(sout)
		# print(sout)
		out += sout




print(out)
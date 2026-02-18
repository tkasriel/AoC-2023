import itertools
from utils import *
out = 0

adj = {}
counts = {}

def mul(x):
	a = 1
	for i in x:
		a = math.lcm(a, i)
	return a

with open("p8.txt", "r") as file:
	lines = file.read().split("\n")
	inst = lines[0]
	for line in lines[2:]:
		aline = line.split(" = ")
		a = aline[0]
		b = aline[1].split(", ")[0][1:]
		c = aline[1].split(", ")[1][:-1]
		adj[a] = [b, c]
		if a[-1] == "A":
			counts[a] = []

	for start in counts.keys():
		dist = 0
		curr = start
		seen = [[] for i in range(len(inst))]
		insts = []
		ind = 0
		while curr not in seen[ind]: 
			# print(curr)
			if curr[-1] == "Z":
				counts[start].append(dist)

			seen[ind].append(curr)
			if inst[ind] == "L":
				curr = adj[curr][0]
			else:
				curr = adj[curr][1]
			ind = (ind + 1) % len(inst)
			dist+=1
	print(counts)
	print(list(map(mul, itertools.product(*counts.values()))))




# print(out)
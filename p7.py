
keys = ["A", "K", "Q", "T", "9", "8","7", "6", "5", "4", "3", "2", "J"]
def convert(a):
	out = {}
	# print(a)
	jcount = 0
	for key in keys:
		out[key] = 0
	for elem in a:
		if elem == "J":
			jcount +=1
			continue
		out[elem]+=1
	jout = sorted(list(out.values()))
	print(jout)
	if not jout:
		print(a)
	jout[-1] += jcount
	return jout

def key(a):
	out = 0
	conv = convert(a[0])
	if conv[-1] == 5:
		out = 10
	elif conv[-1] == 4:
		out = 9
	elif len(conv) > 1 and conv[-2] == 2 and conv[-1] == 3:
		out = 8
	elif conv[-1] == 3:
		out = 7
	elif len(conv) > 1 and conv[-2] == 2 and conv[-1] == 2:
		out = 6
	elif conv[-1] == 2:
		out = 5
	for elem in a[0]:
		out *= len(keys)+1
		out += len(keys)-keys.index(elem)
	
	

	return out

from utils import *
out = 0

with open("p7.txt", "r") as file:
	lines = file.read().split("\n")
	games = []
	for line in lines:
		games.append(line.split())
	games.sort(key=key)
	print(games)
	for i in range(len(games)):
		# print (int(games[i][1]), (i+1))
		out += int(games[i][1]) * (i+1)
print(out)
from utils import *
out = 0

with open("p5.txt", "r") as file:
	lines = list(map(lambda x: x.strip(), file.readlines()))
	curr_ind = -1
	first_line = nums(lines[0])
	seeds = []
	for i in range(0, len(first_line), 2):
		seeds.append((int(first_line[i]), int(first_line[i]) + int(first_line[i+1])-1))
	new_seeds = seeds[:]
	line_ind = 1
	while line_ind < len(lines[1:]):
		if len(lines[line_ind]) == 0:
			line_ind+=1

		seeds = new_seeds[:]
		# print()
		# print(lines[line_ind])
		# print(seeds, curr_ind)
		line_ind+=1

		lineNums = []
		while line_ind < len(lines) and (len(lines[line_ind]) == 0 or lines[line_ind].split()[1] != "map:"):
			if len(lines[line_ind]) == 0:
				line_ind+=1
				continue
			lineNums.append(list(map(int, nums(lines[line_ind]))))
			line_ind+=1
		i = 0
		while i < len(seeds):
			seed = seeds[i]
			# print ("consider", seed)
			for lineNum in lineNums:

				if seed[1] >= lineNum[1] and seed[0] <= lineNum[1] + lineNum[2]:
					if (seed[0]-lineNum[1] < 0):
						seeds.append((seed[0], lineNum[1]-1))
						# print("adding", seeds[-1])
						new_seeds.append((seed[0], lineNum[1]-1))
					if seed[1] > lineNum[1] + lineNum[2]:
						seeds.append((lineNum[1] + lineNum[2]+1, seed[1]))
						# print("adding", seeds[-1])
						new_seeds.append((lineNum[1] + lineNum[2]+1, seed[1]))
					new_seeds[i] = ((max(0, seed[0]-lineNum[1])+lineNum[0], min(lineNum[1] + lineNum[2], seed[1] - lineNum[1]) + lineNum[0]))
					# print (seed, lineNum, "w/", (max(seed[0],lineNum[1]), min(seed[1], lineNum[1] + lineNum[2])), "->", new_seeds[i])
					break
			i+=1

		
		
# print(new_seeds)
print (min(list(map(lambda x: x[0] if x[0] > 0 else 1000000000, new_seeds))))

# print(out)



import math
def getNumsInLine(line):
	return list(filter(lambda x: x.isnumeric(), list(line)))




out = 0


with open("p3.txt", "r") as file:
	lines = list(map(lambda x: x.strip(), file.readlines()))
	nums = [[] for i in range(len(lines))]
	stars = [[] for i in range(len(lines))]
	for row, line in enumerate(lines):
		i = 0
		while i < len(line):
			if line[i].isnumeric():
				tot = 0
				ind = i
				while line[i].isnumeric():
					tot = tot*10 + int(line[i])
					i +=1
					if (i >= len(line)):
						break
				nums[row].append((ind, tot, i-ind))
				# print (nums[row][-1])
			if (i >= len(line)):
				break
			if line[i] == "*":
				stars[row].append([i, 1, 0])
			i+=1
	print(stars)
	for i, line in enumerate(nums):
		for num in line:
			counted = False
			# print("test:", num[1])
			for star_line in stars[max(i-1, 0):min(i+2, len(stars))]:
				# print (star_line)
				for j, star in enumerate(star_line):
					if num[0] - star[0] <= 1 and star[0] <= num[0] + num[2]:
						star_line[j][1] *= num[1];
						star_line[j][2] += 1
						counted = True
						break
				if counted:
					break

	for star_line in stars:
		for star in star_line:
			if star[2] == 2:
				out+= star[1]
	print(out)
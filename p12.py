from utils import *
out = 0

def check(line, nums):
	curr = 0
	ind = 0
	for char in line:
		if char == "#":
			curr += 1
		elif curr > 0:
			if ind >= len(nums):
				return False
			if curr == nums[ind]:
				curr = 0
				ind += 1
			else:
				return False
	if curr > 0:
		if ind < len(nums) and curr == nums[ind]:
			curr = 0
			ind += 1
		else:
			return False
	return ind == len(nums)

def perm(line, j):
	curr = 1
	newline = ""
	for i in range(len(line)):
		if line[i] == "?":
			newline += "#" if (curr & j > 0) else "."
			# print(curr)
			curr = curr << 1
		else:
			newline += line[i]
	# print(newline)
	return newline

# print(check (".#.###.#.######", [1,3,1,6]))


with open("p12.txt", "r") as file:
	lines = file.read().split("\n")
	for i, line in enumerate(lines):
		a = line.split()[0]
		b = list(map(int, line.split()[1].split(",")))
		count = a.count("?")
		if count == 0 and check(a, b):
			out += 1
		for i in range(1 << count):
			if check(perm(a, i), b):
				# print(perm(a, i))
				out += 1
		print(i)

print(out)
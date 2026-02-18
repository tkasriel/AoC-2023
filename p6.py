from utils import *
from math import isqrt
out = 1

with open("p6.txt", "r") as file:
	lines = file.read().split("\n")
	times = nums(lines[0])
	dists = nums(lines[1])

	for race in range(len(times)):
		t = times[race]
		d = dists[race]
		val1 = math.ceil((t - math.ceil(math.sqrt(t**2 - 4*d))) / 2)
		val2 = (t + isqrt(t**2 - 4*d)) // 2
		print(val1, val2)
		out *= val2-val1+1
		
		# for time in range(int(line1[race])):
		# 	if (int(line1[race]) - time) * time > int(line2[race]):
		# 		count += 1
		# out *= count

print(out)
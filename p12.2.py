# out = 0
# def _(a, b, ind, curr, currchar):
# 	if ind < len(b) and curr > b[ind]:
# 		return 0
# 	if ind >= len(b) and curr > 0:
# 		return 0
# 	if currchar == len(a):
# 		return ind == len(b)
# 	if a[currchar] == ".":
# 		if ind < len(b) and curr == b[ind]:
# 			return _(a,b,ind+1,0, currchar+1)
# 		elif curr == 0:
# 			return _(a,b,ind,0, currchar+1)
# 		else:
# 			return 0
# 	if a[currchar] == "#":
# 		return _(a,b,ind,curr+1,currchar+1)
# 	if ind < len(b) and curr == b[ind]:
# 		return _(a,b,ind+1,0, currchar+1)
# 	if curr > 0:
# 		return _(a,b,ind,curr+1,currchar+1)
# 	tag = _(a,b,ind,curr+1,currchar+1)
# 	dot = _(a,b,ind,curr,currchar+1)
# 	return tag+dot

with open("p12.txt", "r") as file:
	lines = file.read().split("\n")
	for i, line in enumerate(lines):
		a = (line.split()[0] + "?") * 5
		b = list(map(int, line.split()[1].split(","))) * 5
		count = a.count("?")
		# cc = _(a,b,0,0,0)
		# print(i)
		# out += cc

		# dp[char_index][b_index][curr_length]
		dp = [[[0 for o in range(len(a)+1)] for i in range(len(b)+1)] for j in range(len(a)+1)]
		dp[0][0][0] = 1

		for i in range(len(a)):
			for j in range(len(b)):
				for o in range(len(a)):
					if a[i] == "#" or a[i] == "?":
						if o < b[j]:
							dp[i+1][j][o+1] += dp[i][j][o]

					if a[i] == "." or a[i] == "?":
						if o == b[j]:
							dp[i+1][j+1][o] += dp[i][j][o]
						if o == 0:
							dp[i+1][j][o] += dp[i][j][o]
		print(dp)


# print(out)
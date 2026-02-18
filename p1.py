tot = 0;
nums = {"one": "1", "two": "2", "three": "3", "four": "4", "five": "5", "six": "6", "seven": "7", "eight": "8", "nine": "9"}
with open("p2.txt", "r") as file:
	for line in file.readlines():
		for key in nums.keys():
			line = line.replace(key, key+nums[key]+key)
		ints = list(filter(lambda x: x.isnumeric(), list(line)))
		print(ints[0], ints[-1])
		tot += int(ints[0] + ints[-1])
print(tot)
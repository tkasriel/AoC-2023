out = 0

with open("p2.txt", "r") as file:
	for line in file.readlines():
		line_matter = line.split("\n")[0].split(": ")[1]
		imp = False
		mins = {"red": 0, "green": 0, "blue":0}
		for game in line_matter.split("; "):
			for color in game.split(", "):
				mins[color.split(" ")[1]] = max(int(color.split(" ")[0]), mins[color.split(" ")[1]])
		out += mins["red"] * mins["green"] * mins["blue"]
print(out)
def run(dorun = None):
	if dorun == None:
		def t():
			return True
		dorun = t
		
	while dorun():
		for x in range(get_world_size()):
			for y in range(get_world_size()):
				harvest()
				move(North)
			move(East)

while __name__ == '__main__':
	clear()
	run()
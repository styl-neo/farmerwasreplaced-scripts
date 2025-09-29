from utils_lib import do_watering

def run(dorun = None):
	if dorun == None:
		def t():
			return True
		dorun = t
	while dorun():
		for x in range(get_world_size()):
			for y in range(get_world_size()):
				if can_harvest():
					harvest()
					if (get_pos_y() + get_pos_x())%2 == 0:
						do_watering()
						plant(Entities.Tree)
					else:
						plant(Entities.Bush)
				move(North)
			move(East)

clear()
while __name__ == '__main__':
	run()
	
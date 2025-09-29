from utils_lib import has_mats

def farm_carrots():
	for x in range(get_world_size()):
		for y in range(get_world_size()):
			if can_harvest():
				harvest()
				if get_ground_type() != Grounds.Soil:
					till()
				plant(Entities.Carrot)
			move(North)
		move(East)

def run(dorun = None):
	if dorun == None:
		def t():
			return True
		dorun = t
	while dorun() and has_mats(Entities.Carrot):
		farm_carrots()

clear()
while __name__ == '__main__':
	run()
	
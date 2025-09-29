from movement_lib import at_origin, at_end
from utils_lib import has_mats

def farm_pumpkins():
	startid = -1
	for x in range(get_world_size()):
		for y in range(get_world_size()):
			if at_origin() and get_entity_type() == Entities.Pumpkin:
				startid = measure()
			if get_ground_type() != Grounds.Soil:
				till()
			if get_entity_type() == None:
				plant(Entities.Pumpkin)	
			if at_end() and Entities.Pumpkin and can_harvest() and measure() == startid:
				harvest()
				
			move(North)
		move(East)

def run(dorun = None):
	if dorun == None:
		def t():
			return True
		dorun = t
	while dorun() and has_mats(Entities.Pumpkin):
		farm_pumpkins() 

clear()
while __name__ == '__main__':
	run()
	
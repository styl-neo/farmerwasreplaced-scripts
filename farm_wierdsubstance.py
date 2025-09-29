from utils_lib import do_watering
from movement_lib import go_to

def farm_weirdsubstance():
	# Get center pos
	center = (get_world_size()//2, get_world_size()//2)
	harvest_spots = (
		(center[0], center[1]+1), 
		(center[0]+1, center[1]), 
		(center[0]-1, center[1]), 
		(center[0], center[1]-1)
		)
	
	# Do once if no weird substance at all
	go_to(center[0], center[1])
	if num_items(Items.Weird_Substance) == 0:
		if can_harvest():
			harvest()
		use_item(Items.Fertilizer)
		while not can_harvest():
			do_a_flip()
		harvest()
	
	go_to(center[0], center[1])
	harvest()
	use_item(Items.Weird_Substance)
	for pos in harvest_spots:
		go_to(pos[0], pos[1])
		while not can_harvest():
			do_a_flip()
		
		nplant, (x, y) = get_companion()
		if (x, y) not in harvest_spots and (x, y) != center:
			go_to(x, y)
			harvest()
			if nplant == Entities.Carrot and get_ground_type() != Grounds.Soil:
				till()
			plant(nplant)
			go_to(pos[0], pos[1])
		do_watering(0.9)
		harvest()
	
		
		
def run(dorun = None):
	if dorun == None:
		def t():
			return True
		dorun = t
	while dorun() and num_items(Items.Fertilizer) > 0:
		farm_weirdsubstance()
	
while __name__ == "__main__":
	clear()
	run()
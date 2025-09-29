from utils_lib import has_mats, plant_all
from movement_lib import go_to

use_fertilizer = False

def search_sunflowers():
	sun_list = []
	go_to(0, 0)
	for x in range(get_world_size()):
		for y in range(get_world_size()):
			sun_list.append((measure(), get_pos_x(), get_pos_y()))
			move(North)
		move(East)
		
	def sort(l):
		# Radix Sort
		buckets = []
		for _ in range(9): # Can have between 7 and 15 petals, 9 values
			buckets.append([])
		for i in l:
			buckets[i[0]-7].append(i)
		out = []
		for bucket in buckets:
			for item in bucket:
				out.insert(0, item)
		return out		
		
	return sort(sun_list)	 

def farm_sunflowers():
	plant_all(Entities.Sunflower, True)
	pos = search_sunflowers()
	
	for i in pos:
		go_to(i[1], i[2])
		while not can_harvest():
			if use_fertilizer and num_items(Items.Fertilizer) > 0:
				use_item(Items.Fertilizer)
			else:
				do_a_flip()
		harvest()

def run(dorun = None):
	if dorun == None:
		def t():
			return True
		dorun = t
	
	while dorun() and has_mats(Entities.Sunflower, get_world_size()**2):
		farm_sunflowers()

clear()
while __name__ == '__main__':
	run()
	
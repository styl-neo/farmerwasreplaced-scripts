from utils_lib import do_watering

def make_maze():
	plant(Entities.Bush)
	n_substance = get_world_size() * num_unlocked(Unlocks.Mazes)
	if n_substance <= num_items(Items.Weird_Substance):
		use_item(Items.Weird_Substance, n_substance)
		return True
	else:
		return False

def farm_treasure():
	if not make_maze():
		return False
	dirs = (North, West, South, East)
	facing = 0
	# Hand on wall algorithm
	while not get_entity_type() == Entities.Treasure:
		new_facing = (facing+1) % 4
		moved = move(dirs[new_facing])
		if moved:
			facing = new_facing
			continue
		moved = move(dirs[facing])
		if moved:
			continue
		new_facing = (facing+3) % 4
		moved = move(dirs[new_facing])
		if moved:
			facing = new_facing
			continue
		new_facing = (facing+2) % 4
		moved = move(dirs[new_facing])
		if moved:
			facing = new_facing
			continue
	
	harvest()
	return True

def run(dorun = None):
	if dorun == None:
		def t():
			return True
		dorun = t
	has_mats = True
	while dorun() and has_mats:
		has_mats = farm_treasure() 

while __name__ == "__main__":
	clear()
	run()
	
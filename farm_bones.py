from movement_lib import go_to, get_pos, tuple_to_dir
from utils_lib import has_mats
from bfs import *

def update_tail(tail, new_val, max_size):
	tail.append(new_val)
	if len(tail) > max_size:
		tail = tail[1:]
	return tail

def farm_bones_dumb():
	# You cant have full sapace-filling paths on a odd sized grid
	
	
	# FIXME: Unfortunally I have not found a way to block apples
	# spawning on those last rows on odd grids. 
	# Even if I plant something else there the apple just 
	# dosent spawn isnted of spawnign somewhere else. 
	# So this only works well on even sised grids.
	# So we make it even
	wz = get_world_size() % 2
	if wz:
		set_world_size(get_world_size()-1)
	
	change_hat(Hats.Dinosaur_Hat)
	do_a_flip()
	next_x, next_y = measure()
	
	move(North)
	run = True
	while run and has_mats(Entities.Apple):
		dir = None
		if get_pos_x()%2 == 0:
			dir = North
		else:
			dir = South
		for _ in range(get_world_size()-(2+wz)):
			move(dir)
		if get_pos_x() == (get_world_size()-(1+wz)):
			run = False
		else:
			run = move(East)
		# Move back to origin
		if not run:
			move(South)
			go_to(0, 0)
			run = move(North)
					
	change_hat(Hats.Straw_Hat)

def farm_bones(tail = []):
	
	tail_size = len(tail)
	
	# Get next apple pos
	napple = measure()
	
	path = bfs(get_pos(), napple, tail)
	
	if path[0][0] == None: # Couldnt find a path
		return None
	
	moves = extract_moves(path)
	tail_size += 1

	quick_print(measure())

	for m in moves:
		dir = tuple_to_dir(m)
		tail = update_tail(tail, get_pos(), tail_size)
		move(dir)
		
	quick_print(get_pos())
	quick_print("m ", measure())
	
	return tail

def run_farm_bones():
	clear()
	tail = []
	change_hat(Hats.Dinosaur_Hat)
	while has_mats(Entities.Apple):
		tail = farm_bones(tail)
		if tail == None:
			change_hat(Hats.Straw_Hat)
			break

# Only works on even sided grids
def run(dorun = None):
	if dorun == None:
		def t():
			return True
		dorun = t
	
	while dorun() and has_mats(Entities.Apple):
		farm_bones_dumb()
	
while __name__ == '__main__':
	clear()
	run()
	
def at_origin():
	return get_pos_x() == 0 and get_pos_y() == 0

def at_end():
	return get_pos_x() == get_world_size()-1 and get_pos_y() == get_world_size()-1
	
def get_pos():
	return (get_pos_x(), get_pos_y())

# Add toroidal awerness
def go_to(x, y):
	dx = x - get_pos_x()
	dy = y - get_pos_y()
	
	for _ in range(abs(dx)):
		if dx > 0:
			move(East)
		else:
			move(West)
			
	for _ in range(abs(dy)):
		if dy > 0:
			move(North)
		else:
			move(South)
			
def go_to_end():
	go_to(get_world_size()-1, get_world_size()-1)

def tuple_to_dir(t):
	if t[0] == 1:
		return East
	elif t[0] == -1:
		return West
	elif t[1] == 1:
		return North
	elif t[1] == -1:
		return South
	return None
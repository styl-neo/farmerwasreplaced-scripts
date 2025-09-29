from movement_lib import go_to

def clamp(x, l = 0, h = 1):
	return min(max(x, l), h)
	
def do_watering(limit = 0.5):
	if num_items(Items.Water) > 0 and get_water() < limit:
		use_item(Items.Water)
						
def has_mats(entity, n = 1):
	costs = get_cost(entity)
	for k in costs:
		if num_items(k) < costs[k]*n:
			return False
	return True
	
def iter_field(func):
	go_to(0, 0)
	for x in range(get_world_size()):
		for y in range(get_world_size()):
			func()
			move(North)
		move(East)

def plant_all(entity, needs_soil = False):
	def doit():
		if needs_soil and get_ground_type() != Grounds.Soil:
			till()
		if get_entity_type() != entity:
			plant(entity)
	iter_field(doit)

def seq_sum(a, b):
	out = []
	for i in range(len(a)):
		out.insert(i, a[i]+b[i])
	return out
	
def seq_sub(a, b):
	out = []
	for i in range(len(a)):
		out.insert(i, a[i]-b[i])
	return out
	
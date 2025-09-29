def pprint_path(path):
	for p in path:
		quick_print(p)

def pprint_field(field):
	for f in field[::-1]:
		quick_print(f)
		
def make_field(invalid_cells):
	# 0 available, 1 blocked
	field = []
	for y in range(get_world_size()):
		field.append([])
		for x in range(get_world_size()):
			if invalid_cells and (x, y) in invalid_cells:
				field[y].append(1)
			else:
				field[y].append(0)
	return field

def extract_moves(path, with_origin = False):
	moves = []
	origin_start = 1
	if with_origin:
		origin_start = 0
	
	for i in range(origin_start, len(path)):
		moves.append(path[i][1])
	return moves

def bfs(start, end, invalid_cells = []):
	if start == end:
		return [(start, [0,0])] 
	
	mx = get_world_size()
	my = get_world_size()

	# Paths are a list of steps
	# A step is a tuple of the form:
	# ((position), [direction_from_last])
	start_path = [(start, [0,0])]
	frontier = [start_path]
	explored = [start]
	while frontier:
		current = frontier.pop(0)
		for i in ([1, 0], [-1, 0], [0, 1], [0, -1]):
			curr_cell = current[-1][0]	

			nx = (curr_cell[0] + i[0]) #% mx
			ny = (curr_cell[1] + i[1]) #% my
			
			# Check in bounds
			if 0 > nx or nx >= mx or 0 > ny or ny >= my:
				continue

			nloc = (nx, ny)
			if nloc in explored or nloc in invalid_cells:
				continue
			else:
				explored.append(nloc)
			
			new_path = current + [(nloc, i)]

			if nloc == end:
				return new_path
			else:
				frontier.append(new_path)
				
	return [(None, None)]


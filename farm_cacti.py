from utils_lib import has_mats
from movement_lib import go_to, go_to_end

def plant_all():
	for x in range(get_world_size()):
		for y in range(get_world_size()):
			if get_ground_type() != Grounds.Soil:
				till()
			plant(Entities.Cactus)
			move(North)
		move(East)

def sort_row(nrow):
	go_to(0, nrow)
	for i in range(get_world_size()):
		swapped = False
		for j in range(get_world_size() - i - 1):
			go_to(j, nrow)
			if measure() > measure(East):
				swap(East)
				swapped = True
		if not swapped:
			break
			
def sort_col(ncol):
	go_to(ncol, 0)
	for i in range(get_world_size()):
		swapped = False
		for j in range(get_world_size() - i - 1):
			go_to(ncol, j)
			if measure() > measure(North):
				swap(North)
				swapped = True
		if not swapped:
			break
			
def sort_all():
	for i in range(get_world_size()):
		sort_row(i)
	for i in range(get_world_size()):
		sort_col(i)
	
def harvest_all():
	go_to(0, 0)
	harvest()

def farm_cacti():
	plant_all()
	sort_all()
	harvest_all()

def run(dorun = None):
	if dorun == None:
		def t():
			return True
		dorun = t
	
	while dorun() and has_mats(Entities.Cactus, get_world_size()**2):
		farm_cacti()

clear()
while __name__ == '__main__':
	run()
	
		
			
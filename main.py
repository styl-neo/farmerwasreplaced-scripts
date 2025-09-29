import farm_hay
import farm_wood
import farm_carrots
import farm_trees
import farm_pumpkins
import farm_cacti
import farm_sunflowers
import farm_bones
import farm_wierdsubstance
import farm_treasure

# The ammount of each reesource you want to farm
limits = {
	Items.Hay: 				1000000,
	Items.Wood: 			1000000,
	Items.Carrot: 			500000,
	Items.Pumpkin: 			500000,
	Items.Cactus: 			500000,
	Items.Bone: 			500000,
	Items.Weird_Substance:	50000,
	Items.Power: 			10000,
	Items.Gold: 			500000
}

funcs = {
	Items.Hay: 				farm_hay.run,
	Items.Wood: 			farm_trees.run,
	Items.Carrot: 			farm_carrots.run,
	Items.Pumpkin: 			farm_pumpkins.run,
	Items.Cactus: 			farm_cacti.run,
	Items.Bone: 			farm_bones.run,
	Items.Weird_Substance:	farm_wierdsubstance.run,
	Items.Power: 			farm_sunflowers.run,
	Items.Gold: 			farm_treasure.run
}

# Farming priorities
itemorder = [
	Items.Hay, 
	Items.Wood, 
	Items.Carrot,
	Items.Power,
	Items.Pumpkin, 
	Items.Cactus, 
	Items.Bone, 
	Items.Weird_Substance,
	Items.Gold
	]

def limits_met():
	for item in limits:
		if num_items(item) < limits[item]:
			return False
	return True

while not limits_met():	
	for item in itemorder:
		if num_items(item) < limits[item]:
			def t():
				return num_items(item) < limits[item]
			funcs[item](t)
			clear()
			
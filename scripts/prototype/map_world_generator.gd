extends RefCounted
## Experimental native port of world.py and geography.py. No persistence ownership.
const DIRECTIONS = [Vector2i.RIGHT, Vector2i.LEFT, Vector2i.DOWN, Vector2i.UP]

static func rank(seed: String, label: String) -> String:
	var bytes := seed.to_utf8_buffer()
	bytes.append(0)
	bytes.append_array(label.to_utf8_buffer())
	var ctx := HashingContext.new()
	ctx.start(HashingContext.HASH_SHA256)
	ctx.update(bytes)
	return ctx.finish().hex_encode()

static func sample(seed: String, label: String) -> float:
	return float(rank(seed,label).substr(0,8).hex_to_int()) / 4294967295.0

static func generate(seed: String, count: int = 8) -> Dictionary:
	if seed.is_empty() or count < 3 or count > 32:
		return {}
	var ids: Array = []
	for i in range(count):
		ids.append("region-%02d" % i)
	var order := ids.duplicate()
	order.sort_custom(func(a,b): return rank(seed,a)<rank(seed,b))
	var cells := {Vector2i.ZERO:true}
	var positions := {order[0]:Vector2i.ZERO}
	for id in order.slice(1):
		var frontier := {}
		for cell in cells:
			for direction in DIRECTIONS:
				var p: Vector2i = cell+direction
				if not cells.has(p):
					frontier[p]=true
		var candidates := frontier.keys()
		candidates.sort_custom(func(a,b): return rank(seed,id+":(%d, %d)" % [a.x,a.y])<rank(seed,id+":(%d, %d)" % [b.x,b.y]))
		var chosen: Vector2i = candidates[0]
		cells[chosen]=true
		positions[id]=chosen
	var connections: Array = []
	for i in range(ids.size()):
		for j in range(i+1,ids.size()):
			var delta: Vector2i = positions[ids[i]]-positions[ids[j]]
			if absi(delta.x)+absi(delta.y)==1:
				connections.append([ids[i],ids[j]])
	var regions: Array = []
	var by_id := {}
	for id in ids:
		var p: Vector2i = positions[id]
		var coast := false
		for direction in DIRECTIONS:
			if not cells.has(p+direction):
				coast=true
		var height := 0.0
		var wet := 0.0
		var x := floori(p.x/2.0)
		var y := floori(p.y/2.0)
		for i in [x,x+1]:
			for j in [y,y+1]:
				height+=sample(seed,"height:%d:%d" % [i,j])
				wet+=sample(seed,"wet:%d:%d" % [i,j])
		height=snappedf(height/4.0,0.001)
		wet=snappedf(wet/4.0,0.001)
		var dominant := "mountain" if height>=0.65 else "wetland" if wet>=0.65 and height<0.5 else "forest" if wet>=0.45 else "plain"
		var palette: Array = []
		for biome in [dominant,"forest","plain","coast" if coast else "mountain" if height>=0.55 else "wetland"]:
			if not palette.has(biome):
				palette.append(biome)
		var region := {"id":id,"position":[p.x,p.y],"dominant_biome":dominant,"biomes":palette,"elevation":height,"moisture":wet,"coastal":coast}
		regions.append(region)
		by_id[id]=region
	var transitions: Array = []
	var adjacency := {}
	for id in ids:
		adjacency[id]=[]
	for edge in connections:
		adjacency[edge[0]].append(edge[1])
		adjacency[edge[1]].append(edge[0])
		var shared: Array = []
		for biome in by_id[edge[0]]["biomes"]:
			if by_id[edge[1]]["biomes"].has(biome):
				shared.append(biome)
		shared.sort()
		transitions.append({"regions":edge,"shared_biomes":shared})
	var sources := ids.duplicate()
	sources.sort_custom(func(a,b): return a<b if by_id[a]["elevation"]==by_id[b]["elevation"] else by_id[a]["elevation"]>by_id[b]["elevation"])
	var rivers: Array = []
	for source in sources:
		if by_id[source]["coastal"]:
			continue
		var route: Array = [source]
		while not by_id[route.back()]["coastal"]:
			var lower: Array = []
			for neighbor in adjacency[route.back()]:
				if by_id[neighbor]["elevation"]<by_id[route.back()]["elevation"]:
					lower.append(neighbor)
			if lower.is_empty():
				break
			lower.sort_custom(func(a,b): return a<b if by_id[a]["elevation"]==by_id[b]["elevation"] else by_id[a]["elevation"]<by_id[b]["elevation"])
			route.append(lower[0])
		if route.size()>1 and by_id[route.back()]["coastal"]:
			rivers.append(route)
		if rivers.size()>=maxi(1,floori(count/8.0)):
			break
	return {"version":3,"seed":seed,"regions":regions,"connections":connections,"transitions":transitions,"rivers":rivers,"geography_version":2}

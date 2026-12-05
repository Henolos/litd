extends RefCounted
## Experimental port of region.py graph generation; session lifecycle remains separate.
static func rank(seed: String, region: String, departure: String, label: String) -> String:
	var bytes := PackedByteArray()
	for part in [seed, region, departure]:
		bytes.append_array(part.to_utf8_buffer())
		bytes.append(0)
	bytes.append_array(label.to_utf8_buffer())
	var ctx := HashingContext.new()
	ctx.start(HashingContext.HASH_SHA256)
	ctx.update(bytes)
	return ctx.finish().hex_encode()

static func root(parent: Dictionary, a: String) -> String:
	while parent[a] != a:
		a = parent[a]
	return a

static func generate(seed: Variant, region: Variant, departure: Variant, quests: Variant) -> Dictionary:
	for value in [seed, region, departure]:
		if not value is String or value.is_empty():
			return {}
	if not quests is Array:
		return {}
	var unique: Array = []
	for q in quests:
		if not q is String or q.is_empty():
			return {}
		if not unique.has(q):
			unique.append(q)
	unique.sort()
	if unique.size() > 3:
		return {}
	var ranked := func(a,b): return rank(seed,region,departure,a) < rank(seed,region,departure,b)
	var roles := ["entry","gate","forest","bridge","village","altar","crossroads","marsh","pagoda","dungeon","tower","exit_gate","secret"]
	var numbers: Array = []
	for i in range(1,13):
		numbers.append("n%02d" % i)
	numbers.sort_custom(ranked)
	numbers.push_front("n00")
	var ids := {}
	var nodes: Array = []
	var parent := {}
	for i in range(roles.size()):
		ids[roles[i]] = numbers[i]
		parent[roles[i]] = roles[i]
		nodes.append({"id":numbers[i]})
	nodes[0]["exit"] = true
	nodes[5]["add_discoveries"] = ["hidden_route"]
	var pool := [["entry","gate"],["gate","forest"],["gate","bridge"],["gate","village"],["forest","altar"],["forest","crossroads"],["bridge","crossroads"],["village","marsh"],["village","crossroads"],["altar","pagoda"],["altar","crossroads"],["crossroads","dungeon"],["crossroads","marsh"],["marsh","tower"],["pagoda","dungeon"],["pagoda","exit_gate"],["dungeon","tower"],["tower","exit_gate"],["forest","village"],["bridge","pagoda"],["marsh","exit_gate"]]
	pool.sort_custom(func(a,b): return ranked.call("edge:"+a[0]+":"+a[1],"edge:"+b[0]+":"+b[1]))
	var links: Array = []
	var remaining: Array = []
	for pair in pool:
		var x := root(parent,pair[0])
		var y := root(parent,pair[1])
		if x != y:
			parent[x] = y
			links.append(pair)
		else:
			remaining.append(pair)
	links.append_array(remaining.slice(0,5))
	var edges: Array = []
	for pair in links:
		edges.append({"from":ids[pair[0]],"to":ids[pair[1]]})
		edges.append({"from":ids[pair[1]],"to":ids[pair[0]]})
	for pair in [["altar","secret"],["secret","exit_gate"]]:
		edges.append({"from":ids[pair[0]],"to":ids[pair[1]],"require_discoveries":["hidden_route"]})
		edges.append({"from":ids[pair[1]],"to":ids[pair[0]],"require_discoveries":["hidden_route"]})
	var slots := ["pagoda","dungeon","tower"]
	slots.sort_custom(ranked)
	var objectives := {}
	for i in range(unique.size()):
		objectives[unique[i]] = ids[slots[i]]
	var graph := {"schema_version":5,"map_id":"region:"+departure,"expedition_id":departure,"region_id":region,"entry_id":ids["entry"],"nodes":nodes,"edges":edges,"objectives":objectives.values()}
	return {"graph":graph,"roles":ids,"quest_objectives":objectives,"secret_node":ids["secret"]}

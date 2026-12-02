extends RefCounted
const Region = preload("res://scripts/prototype/map_region_generator.gd")

# Python repr for printable ASCII identities; unsupported identities fail closed.
static func quoted(s: String) -> String:
	var q := "'" if not s.contains("'") or s.contains('"') else '"'
	return q+s.replace("\\","\\\\").replace(q,"\\"+q).replace("\n","\\n").replace("\r","\\r").replace("\t","\\t")+q

static func tuple_repr(parts: Array) -> String:
	var out: PackedStringArray = []
	for p in parts:
		out.append(quoted(p))
	return "("+", ".join(out)+")"

static func attach_dungeon(seed: String, input: Dictionary) -> Dictionary:
	var result := input.duplicate(true)
	var g: Dictionary = result["graph"]
	var site: String = result["roles"]["dungeon"]
	var prefix := [seed,g["region_id"],g["expedition_id"],site]
	for p in prefix:
		for c in p:
			if c.unicode_at(0)<32 or c.unicode_at(0)>126:
				return {}
	var rank := func(s): return tuple_repr(prefix+[s]).sha256_text()
	var roles := ["entry","gallery","guardroom","ossuary","altar","cistern","archive","crossroads","prison","shrine","bridge","guardian","reliquary","side_exit","secret"]
	var numbers: Array = []
	for i in range(1,15):
		numbers.append("d%02d" % i)
	numbers.sort_custom(func(a,b): return rank.call(a)<rank.call(b))
	numbers.push_front("d00")
	var ids := {}
	var parent := {}
	var nodes: Array = []
	for i in range(roles.size()):
		ids[roles[i]]=numbers[i]
		parent[roles[i]]=roles[i]
		nodes.append({"id":numbers[i]})
	nodes[0]["exit"]=true
	nodes[4]["add_discoveries"]=["dungeon_hidden_route"]
	var pool: Array = []
	for i in range(13):
		pool.append([roles[i],roles[i+1]])
	pool.append_array([["entry","ossuary"],["gallery","altar"],["guardroom","cistern"],["ossuary","archive"],["altar","crossroads"],["cistern","prison"],["archive","shrine"],["crossroads","bridge"],["prison","guardian"],["shrine","reliquary"],["bridge","side_exit"]])
	pool.sort_custom(func(a,b): return rank.call(tuple_repr(a))<rank.call(tuple_repr(b)))
	var links: Array = []
	var extra: Array = []
	for pair in pool:
		var x := Region.root(parent,pair[0])
		var y := Region.root(parent,pair[1])
		if x!=y:
			parent[x]=y
			links.append(pair)
		else:
			extra.append(pair)
	links.append_array(extra.slice(0,5))
	var edges: Array = []
	for pair in links:
		edges.append({"from":ids[pair[0]],"to":ids[pair[1]]})
		edges.append({"from":ids[pair[1]],"to":ids[pair[0]]})
	for pair in [["altar","secret"],["secret","reliquary"]]:
		edges.append({"from":ids[pair[0]],"to":ids[pair[1]],"require_discoveries":["dungeon_hidden_route"]})
		edges.append({"from":ids[pair[1]],"to":ids[pair[0]],"require_discoveries":["dungeon_hidden_route"]})
	var dg := {"schema_version":5,"map_id":"dungeon:"+g["expedition_id"]+":"+site,"expedition_id":g["expedition_id"],"region_id":g["region_id"],"entry_id":ids["entry"],"nodes":nodes,"edges":edges,"objectives":[ids["reliquary"]]}
	var exits := {}
	exits[ids["entry"]]=site
	var digest: String = rank.call("alternate-exit")
	if digest.right(1).hex_to_int()%2==0:
		exits[ids["side_exit"]]=result["roles"]["tower"]
		nodes[13]["exit"]=true
	var dungeons := {}
	dungeons[site]={"graph":dg,"roles":ids,"regional_site":site,"return_node":site,"exits":exits}
	result["dungeons"]=dungeons
	return result

static func enter_dungeon(result: Dictionary, regional_node: String) -> Dictionary:
	return result.get("dungeons",{}).get(regional_node,{}).duplicate(true)

static func exit_dungeon(dungeon: Dictionary, node: String) -> Variant:
	return dungeon.get("exits",{}).get(node,null)

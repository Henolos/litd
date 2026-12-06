extends Node2D

## Temporary visual harness for checking equipment attachment points.
## It is not a production character scene and its mannequin is not canonical art.

const WIDTH := 1280.0
const HEIGHT := 720.0
const MATHILDE_HELMET := preload("res://art/candidates/litd1_equipment_rig/mathilde_open_helmet.png")
const SETH_HEADGUARD := preload("res://art/candidates/litd1_equipment_rig/seth_open_headguard.png")
const KATANA_LEFT := preload("res://art/candidates/litd1_equipment_rig/mathilde_katana_tip_left.png")
const KATANA_RIGHT := preload("res://art/candidates/litd1_equipment_rig/mathilde_katana_tip_right.png")

const PANEL_CENTERS := [150.0, 470.0, 810.0, 1130.0]
const HEAD_Y := -286.0
const WEAPON_HAND_Y := -192.0
const Z_WEAPON_BEHIND_TORSO := 1
const Z_TORSO := 2
const Z_COAT := 3
const Z_FRONT_ARM := 4
const Z_HAND := 6
const Z_HEAD_EQUIPMENT := 8

func _ready() -> void:
    _make_background()
    _add_label("LITD 1 — Banc d’essai des équipements 2D", Vector2(28, 18), Vector2(800, 38), 25, Color("efe6d3"))
    _add_label("Rig provisoire • mannequin schématique • pièces candidates, non canoniques", Vector2(30, 56), Vector2(950, 28), 14, Color("c2b8a6"))

    var panels := [
        {"character": "MATHILDE", "facing": "GAUCHE", "x": PANEL_CENTERS[0]},
        {"character": "MATHILDE", "facing": "DROITE", "x": PANEL_CENTERS[1]},
        {"character": "SETH", "facing": "GAUCHE", "x": PANEL_CENTERS[2]},
        {"character": "SETH", "facing": "DROITE", "x": PANEL_CENTERS[3]},
    ]
    for item: Dictionary in panels:
        _make_panel(String(item["character"]), String(item["facing"]), float(item["x"]))

    if "--art-lab-check" in OS.get_cmdline_user_args():
        call_deferred("_check_art_lab")

    _add_label("Ancres dorées : tête / main   •   Katana derrière le torse, bras et main devant • contrôle alpha visuel", Vector2(30, 680), Vector2(1220, 24), 13, Color("c2b8a6"))

func _make_background() -> void:
    queue_redraw()

func _draw() -> void:
    draw_rect(Rect2(Vector2.ZERO, Vector2(WIDTH, HEIGHT)), Color("11151d"), true)
    draw_rect(Rect2(Vector2(0, 120), Vector2(WIDTH, 500)), Color("171d27"), true)
    for x in [310.0, 630.0, 950.0]:
        draw_line(Vector2(x, 110), Vector2(x, 630), Color("303541"), 1.0)
    draw_line(Vector2(20, 620), Vector2(1260, 620), Color("65513a"), 2.0)
    for x in PANEL_CENTERS:
        draw_circle(Vector2(x, 621), 5.0, Color("d1a45c"))

func _make_panel(character_id: String, facing: String, center_x: float) -> void:
    var is_mathilde := character_id == "MATHILDE"
    var is_left := facing == "GAUCHE"
    var direction := -1.0 if is_left else 1.0
    var actor := Node2D.new()
    actor.name = "%s_%s" % [character_id.to_lower(), facing.to_lower()]
    # Leave room in front of the fighter for the weapon's full silhouette.
    actor.position = Vector2(center_x - direction * 100.0, 620)
    add_child(actor)

    _add_label("%s — %s" % [character_id, facing], Vector2(center_x - 130, 100), Vector2(260, 28), 17, Color("e8d5b4"))
    _add_label("APERÇU — PAS UN SPRITE FINAL", Vector2(center_x - 130, 128), Vector2(260, 20), 10, Color("8f9299"))

    var skeleton := Skeleton2D.new()
    skeleton.name = "Skeleton2D"
    actor.add_child(skeleton)

    var pelvis := _bone("pelvis", Vector2.ZERO)
    skeleton.add_child(pelvis)
    _shape(pelvis, "TorsoProxy", PackedVector2Array([
        Vector2(-38, -267), Vector2(38, -267), Vector2(48, -135),
        Vector2(25, -104), Vector2(-25, -104), Vector2(-48, -135)
    ]), Color("34343b"), Z_TORSO)
    _shape(pelvis, "CoatAccent", PackedVector2Array([
        Vector2(-28, -233), Vector2(28, -233), Vector2(18, -140),
        Vector2(0, -118), Vector2(-18, -140)
    ]), Color("704b3d") if is_mathilde else Color("4a5149"), Z_COAT)

    for side in ["front", "rear"]:
        var sign_x := 1.0 if side == "front" else -1.0
        var thigh := _bone(side + "_thigh", Vector2(sign_x * 18, -112))
        pelvis.add_child(thigh)
        var shin := _bone(side + "_shin", Vector2(0, 52))
        thigh.add_child(shin)
        var foot := _bone(side + "_foot", Vector2(0, 52))
        shin.add_child(foot)
        var tint := Color("383a42") if side == "front" else Color("272b35")
        _shape(thigh, "ThighProxy", PackedVector2Array([Vector2(-13, 0), Vector2(13, 0), Vector2(10, 52), Vector2(-10, 52)]), tint, 1)
        _shape(shin, "ShinProxy", PackedVector2Array([Vector2(-10, 0), Vector2(10, 0), Vector2(8, 52), Vector2(-8, 52)]), tint, 1)
        _shape(foot, "FootProxy", PackedVector2Array([Vector2(-9, -5), Vector2(9, -5), Vector2(direction * 23, 8), Vector2(-9, 8)]), tint, 1)
        for limb in [thigh, shin, foot]:
            limb.set_rest(limb.transform)

    var spine := _bone("spine", Vector2(0, -178))
    pelvis.add_child(spine)
    var neck := _bone("neck", Vector2(0, -70))
    spine.add_child(neck)
    var head := _bone("head", Vector2(0, -38))
    neck.add_child(head)
    _make_face(head, character_id, direction)

    var head_anchor := Marker2D.new()
    head_anchor.name = "anchor_head_equipment"
    head_anchor.position = Vector2(0, -2)
    head.add_child(head_anchor)
    _anchor_dot(head_anchor, Color("e4b65f"))
    var headgear := Sprite2D.new()
    headgear.name = "HeadEquipment"
    headgear.texture = MATHILDE_HELMET if is_mathilde else SETH_HEADGUARD
    headgear.scale = Vector2(0.14, 0.14)
    headgear.position = Vector2(0, -1)
    headgear.flip_h = is_left
    headgear.z_index = Z_HEAD_EQUIPMENT
    head_anchor.add_child(headgear)

    var rear_shoulder := _bone("rear_shoulder", Vector2(-direction * 35, -15))
    spine.add_child(rear_shoulder)
    var rear_forearm := _bone("rear_forearm", Vector2(-direction * 39, 18))
    rear_shoulder.add_child(rear_forearm)
    var rear_hand := _bone("rear_hand", Vector2(-direction * 25, 12))
    rear_forearm.add_child(rear_hand)
    _shape(rear_shoulder, "RearUpperArmProxy", PackedVector2Array([Vector2(-8, -8), Vector2(8, -8), Vector2(-direction * 39, 18), Vector2(-direction * 32, 27)]), Color("34343b"), 0)
    _shape(rear_forearm, "RearForearmProxy", PackedVector2Array([Vector2(-8, -8), Vector2(8, -8), Vector2(-direction * 25, 12), Vector2(-direction * 20, 20)]), Color("484a3e"), 0)
    _shape(rear_hand, "RearHandProxy", PackedVector2Array([Vector2(-7, -7), Vector2(7, -7), Vector2(7, 7), Vector2(-7, 7)]), Color("9c947a"), 0)
    var rear_anchor := Marker2D.new()
    rear_anchor.name = "anchor_weapon_hand"
    rear_hand.add_child(rear_anchor)
    for limb in [rear_shoulder, rear_forearm, rear_hand]:
        limb.set_rest(limb.transform)

    var weapon_shoulder := _bone("weapon_shoulder", Vector2(direction * 35, -15))
    spine.add_child(weapon_shoulder)
    _shape(weapon_shoulder, "UpperArmProxy", PackedVector2Array([
        Vector2(-12, -10), Vector2(12, -10), Vector2(direction * 41, 18),
        Vector2(direction * 31, 34), Vector2(direction * 6, 20)
    ]), Color("4b3b37") if is_mathilde else Color("484a3e"), Z_FRONT_ARM)
    var forearm := _bone("weapon_forearm", Vector2(direction * 39, 18))
    weapon_shoulder.add_child(forearm)
    _shape(forearm, "ForearmProxy", PackedVector2Array([
        Vector2(-10, -8), Vector2(12, -8), Vector2(direction * 28, 17),
        Vector2(direction * 20, 31), Vector2(-3, 15)
    ]), Color("685044") if is_mathilde else Color("595a4d"), Z_FRONT_ARM + 1)
    var hand := _bone("weapon_hand", Vector2(direction * 25, 12))
    forearm.add_child(hand)
    var hand_mark := Marker2D.new()
    hand_mark.name = "anchor_weapon_hand"
    hand.add_child(hand_mark)
    _anchor_dot(hand_mark, Color("78b8ca"))
    _shape(hand, "HandProxy", PackedVector2Array([
        Vector2(-8, -8), Vector2(8, -8), Vector2(12, 8), Vector2(-6, 12)
    ]), Color("b99370") if is_mathilde else Color("9c947a"), Z_HAND)

    if is_mathilde:
        var katana := Sprite2D.new()
        katana.name = "KatanaModule"
        katana.texture = KATANA_LEFT if is_left else KATANA_RIGHT
        # The source has a very wide transparent canvas; keep the held katana
        # proportional to the mannequin and inside its orientation panel.
        katana.scale = Vector2(0.065, 0.065)
        katana.z_index = Z_WEAPON_BEHIND_TORSO
        # Offsets place the hilt near the hand while the blade points toward the facing.
        # The transparent source canvas is 2172 px wide. Its hilt sits near
        # the far edge, so move the source canvas until the grip meets the hand.
        katana.offset.x = -990.0 if is_left else 990.0
        katana.offset.y = 0.0
        hand_mark.add_child(katana)
    else:
        _add_label("arme de Seth : à définir", Vector2(center_x - 110, 625), Vector2(220, 20), 10, Color("b6a98e"))

    for bone in [pelvis, spine, neck, head, weapon_shoulder, forearm, hand]:
        bone.set_rest(bone.transform)
    _add_lab_animations(actor, weapon_shoulder, rear_shoulder)

func _make_face(head: Bone2D, character_id: String, direction: float) -> void:
    var skin := Color("c79b7d") if character_id == "MATHILDE" else Color("927b5d")
    var face := Polygon2D.new()
    face.name = "FaceProxy"
    face.polygon = _ellipse(Vector2.ZERO, Vector2(36, 45), 24)
    face.color = skin
    face.z_index = 3
    head.add_child(face)

    var eye := Polygon2D.new()
    eye.name = "EyeProxy"
    eye.polygon = _ellipse(Vector2(direction * 13, -5), Vector2(4, 3), 10)
    eye.color = Color("17151a")
    eye.z_index = 4
    head.add_child(eye)
    if character_id == "SETH":
        var beak := Polygon2D.new()
        beak.name = "BeakProxy"
        beak.polygon = PackedVector2Array([
            Vector2(direction * 24, 0), Vector2(direction * 48, 8), Vector2(direction * 23, 18)
        ])
        beak.color = Color("c99b48")
        beak.z_index = 4
        head.add_child(beak)

func _bone(bone_name: String, local_position: Vector2) -> Bone2D:
    var value := Bone2D.new()
    value.name = bone_name
    value.position = local_position
    value.set_autocalculate_length_and_angle(false)
    return value

func _shape(parent: Node, shape_name: String, points: PackedVector2Array, tint: Color, layer: int) -> void:
    var polygon := Polygon2D.new()
    polygon.name = shape_name
    polygon.polygon = points
    polygon.color = tint
    polygon.z_index = layer
    parent.add_child(polygon)

func _anchor_dot(parent: Node2D, tint: Color) -> void:
    var marker := Polygon2D.new()
    marker.name = "AnchorDebugDot"
    marker.polygon = _ellipse(Vector2.ZERO, Vector2(5, 5), 12)
    marker.color = tint
    marker.z_index = 20
    parent.add_child(marker)

func _ellipse(center: Vector2, radii: Vector2, steps: int) -> PackedVector2Array:
    var points := PackedVector2Array()
    for index in range(steps):
        var angle := TAU * float(index) / float(steps)
        points.append(center + Vector2(cos(angle) * radii.x, sin(angle) * radii.y))
    return points

func _add_label(text_value: String, at: Vector2, dimensions: Vector2, font_size: int, tint: Color) -> Label:
    var label := Label.new()
    label.text = text_value
    label.position = at
    label.size = dimensions
    label.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
    label.vertical_alignment = VERTICAL_ALIGNMENT_CENTER
    label.add_theme_font_size_override("font_size", font_size)
    label.add_theme_color_override("font_color", tint)
    add_child(label)
    return label

func _check_art_lab() -> void:
    var failures: Array[String] = []
    for character in ["mathilde", "seth"]:
        for facing in ["gauche", "droite"]:
            var rig := get_node_or_null(character + "_" + facing + "/Skeleton2D") as Skeleton2D
            if rig == null:
                failures.append("missing rig " + character + facing)
                continue
            if rig.get_bone_count() != 16:
                failures.append("bone count " + character + facing)
            var hand := rig.get_node("pelvis/spine/weapon_shoulder/weapon_forearm/weapon_hand") as Bone2D
            var shoulder := hand.get_parent().get_parent() as Bone2D
            var before := hand.global_position
            var old_rotation := shoulder.rotation
            shoulder.rotation += 0.3
            if before.distance_to(hand.global_position) < 1.0:
                failures.append("articulation " + character + facing)
            shoulder.rotation = old_rotation
            for pair in [["pelvis/front_thigh", "front_shin/front_foot"], ["pelvis/rear_thigh", "rear_shin/rear_foot"], ["pelvis/spine/rear_shoulder", "rear_forearm/rear_hand"]]:
                var parent_bone := rig.get_node(pair[0]) as Bone2D
                var endpoint := parent_bone.get_node(pair[1]) as Bone2D
                var initial := endpoint.global_position
                parent_bone.rotation += 0.3
                if initial.distance_to(endpoint.global_position) < 1.0:
                    failures.append("limb articulation " + character + facing + pair[0])
                parent_bone.rotation -= 0.3
            var player := rig.get_parent().get_node("LabAnimations") as AnimationPlayer
            player.play("attack_light")
            player.advance(0.5)
            if absf(shoulder.rotation) < 0.1:
                failures.append("animation " + character + facing)
            player.stop()
            shoulder.rotation = old_rotation
            if character == "mathilde":
                var katana := hand.get_node("anchor_weapon_hand/KatanaModule") as Sprite2D
                var expected := KATANA_LEFT if facing == "gauche" else KATANA_RIGHT
                if katana.texture != expected:
                    failures.append("katana orientation " + facing)
                katana.texture = null
                if katana.texture != null:
                    failures.append("katana removal " + facing)
                katana.texture = expected
            for clip_name in ["idle", "attack_light", "attack_heavy", "guard", "dodge", "hit", "death", "tactical_step"]:
                if not player.has_animation(clip_name):
                    failures.append("missing clip " + clip_name)
                    continue
                player.play(clip_name)
                player.advance(0.5)
                for limb_path in ["pelvis/front_thigh", "pelvis/front_thigh/front_shin", "pelvis/rear_thigh", "pelvis/rear_thigh/rear_shin", "pelvis/spine/weapon_shoulder/weapon_forearm", "pelvis/spine/rear_shoulder/rear_forearm"]:
                    var animated_limb := rig.get_node(limb_path) as Bone2D
                    if absf(animated_limb.rotation) < 0.01:
                        failures.append("missing limb motion " + clip_name + facing + limb_path)
                var moving_helmet := rig.get_node("pelvis/spine/neck/head/anchor_head_equipment/HeadEquipment") as Sprite2D
                var helmet_texture := moving_helmet.texture
                var helmet_transform := moving_helmet.transform
                moving_helmet.texture = null
                player.advance(0.05)
                moving_helmet.texture = helmet_texture
                if helmet_texture == null or moving_helmet.texture != helmet_texture or moving_helmet.transform != helmet_transform:
                    failures.append("animated helmet lifecycle " + clip_name + facing)
                var anchor := hand.get_node("anchor_weapon_hand") as Marker2D
                if character == "mathilde":
                    var weapon := anchor.get_node("KatanaModule") as Sprite2D
                    var saved := weapon.texture
                    weapon.texture = null
                    player.advance(0.1)
                    weapon.texture = saved
                    if saved == null or weapon.texture != saved or weapon.global_position.distance_to(anchor.global_position) > 0.01:
                        failures.append("animated equipment " + clip_name + facing)
                player.stop()
            var helmet := rig.get_node("pelvis/spine/neck/head/anchor_head_equipment/HeadEquipment") as Sprite2D
            var original := helmet.texture
            helmet.texture = null
            if helmet.texture != null:
                failures.append("unequip " + character + facing)
            helmet.texture = original
            if helmet.texture == null:
                failures.append("reequip " + character + facing)
    if failures.is_empty():
        print("ART_LAB_STRUCTURE_OK")
        get_tree().quit(0)
    else:
        for failure in failures:
            push_error(failure)
        get_tree().quit(1)

func _add_lab_animations(actor: Node2D, front: Bone2D, rear: Bone2D) -> void:
    var player := AnimationPlayer.new()
    player.name = "LabAnimations"
    actor.add_child(player)
    var library := AnimationLibrary.new()
    var poses := {"idle": Vector2(0.05, 0.05), "attack_light": Vector2(0.45, -0.15), "attack_heavy": Vector2(0.85, -0.3), "guard": Vector2(-0.4, 0.4), "dodge": Vector2(-0.25, -0.25), "hit": Vector2(0.2, 0.3), "death": Vector2(0.6, 0.6), "tactical_step": Vector2(0.2, -0.2)}
    for clip_name in poses:
        var clip := Animation.new()
        clip.length = 1.0
        if clip_name == "idle":
            clip.loop_mode = Animation.LOOP_LINEAR
        for bone in [front, rear]:
            var track := clip.add_track(Animation.TYPE_VALUE)
            clip.track_set_path(track, NodePath(str(actor.get_path_to(bone)) + ":rotation"))
            clip.track_insert_key(track, 0.0, 0.0)
            var pose: Vector2 = poses[clip_name]
            clip.track_insert_key(track, 0.5, pose.x if bone == front else pose.y)
            clip.track_insert_key(track, 1.0, 0.0)
        # Experimental mirrored leg and elbow motion; not canonical choreography.
        var direction := -1.0 if actor.name.ends_with("gauche") else 1.0
        var rig := actor.get_node("Skeleton2D") as Skeleton2D
        var limb_paths := ["pelvis/front_thigh", "pelvis/front_thigh/front_shin", "pelvis/rear_thigh", "pelvis/rear_thigh/rear_shin", "pelvis/spine/weapon_shoulder/weapon_forearm", "pelvis/spine/rear_shoulder/rear_forearm"]
        var amplitudes := [0.35, -0.5, -0.25, 0.4, 0.55, -0.35]
        var strength := 0.15 if clip_name == "idle" else 1.0
        for index in range(limb_paths.size()):
            var limb := rig.get_node(limb_paths[index]) as Bone2D
            var track := clip.add_track(Animation.TYPE_VALUE)
            clip.track_set_path(track, NodePath(str(actor.get_path_to(limb)) + ":rotation"))
            clip.track_insert_key(track, 0.0, 0.0)
            clip.track_insert_key(track, 0.5, float(amplitudes[index]) * direction * strength)
            clip.track_insert_key(track, 1.0, 0.0)
        library.add_animation(clip_name, clip)
    player.add_animation_library("", library)

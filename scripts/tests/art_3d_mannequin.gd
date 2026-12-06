extends SceneTree
# Isolated rigid-segment proxy, not canonical artwork or a skinned mesh.
var rig: Skeleton3D
var attachments: Array[BoneAttachment3D] = []
func _initialize() -> void:
    call_deferred("_build")
func _build() -> void:
    rig = Skeleton3D.new()
    root.add_child(rig)
    var names := ["pelvis","spine","head","upper_arm","forearm","hand","thigh","shin","foot"]
    var parents := [-1,0,1,1,3,4,0,6,7]
    var offsets := [Vector3(0,1,0),Vector3(0,0.4,0),Vector3(0,0.45,0),Vector3(0.25,0.2,0),Vector3(0.3,0,0),Vector3(0.25,0,0),Vector3(0,-0.1,0),Vector3(0,-0.4,0),Vector3(0,-0.4,0)]
    for i in range(names.size()):
        rig.add_bone(names[i])
        rig.set_bone_parent(i, parents[i])
        rig.set_bone_rest(i, Transform3D(Basis.IDENTITY, offsets[i]))
    for entry in [["rear_upper_arm",1,Vector3(-0.25,0.2,0)],["rear_forearm",9,Vector3(-0.3,0,0)],["rear_hand",10,Vector3(-0.25,0,0)],["rear_thigh",0,Vector3(-0.15,-0.1,0)],["rear_shin",12,Vector3(0,-0.4,0)],["rear_foot",13,Vector3(0,-0.4,0)],["neck",1,Vector3(0,0.3,0)]]:
        rig.add_bone(entry[0])
        var index := rig.get_bone_count() - 1
        rig.set_bone_parent(index, entry[1])
        rig.set_bone_rest(index, Transform3D(Basis.IDENTITY, entry[2]))
        names.append(entry[0])
    rig.reset_bone_poses()
    for i in range(names.size()):
        var attachment := BoneAttachment3D.new()
        attachment.bone_name = names[i]
        rig.add_child(attachment)
        attachments.append(attachment)
        var proxy := MeshInstance3D.new()
        var mesh := BoxMesh.new()
        mesh.size = Vector3(0.18,0.25,0.18)
        proxy.mesh = mesh
        attachment.add_child(proxy)
    var sword := MeshInstance3D.new()
    var blade := BoxMesh.new()
    blade.size = Vector3(0.035,0.8,0.035)
    sword.mesh = blade
    var material := StandardMaterial3D.new()
    material.albedo_color = Color(0.025,0.025,0.025)
    sword.material_override = material
    sword.position.y = 0.4
    attachments[5].add_child(sword)
    var helmet := MeshInstance3D.new()
    var cap := BoxMesh.new()
    cap.size = Vector3(0.24,0.12,0.24)
    helmet.mesh = cap
    helmet.position.y = 0.12
    attachments[2].add_child(helmet)
    var equipment := {"armor":1,"gloves":5,"leggings":6,"boots":8,"necklace":15,"rings":11}
    for slot in equipment:
        var module := MeshInstance3D.new()
        module.name = slot
        var shape := BoxMesh.new()
        shape.size = Vector3(0.21,0.09,0.21)
        module.mesh = shape
        attachments[equipment[slot]].add_child(module)
    await process_frame
    var initial := rig.get_bone_global_pose(5).origin
    rig.set_bone_pose_rotation(3, Quaternion(Vector3.FORWARD, 0.6))
    rig.force_update_all_bone_transforms()
    await process_frame
    if initial.distance_to(rig.get_bone_global_pose(5).origin) < 0.01:
        push_error("3D proxy articulation failed")
        quit(1)
        return
    sword.hide()
    helmet.hide()
    sword.show()
    helmet.show()
    if sword.get_parent() != attachments[5] or helmet.get_parent() != attachments[2]:
        quit(1)
        return
    if rig.get_bone_count() != 16:
        quit(1)
        return
    for slot in equipment:
        var module := attachments[equipment[slot]].get_node(slot) as MeshInstance3D
        module.hide()
        if module.visible:
            quit(1)
            return
        module.show()
        if not module.visible:
            quit(1)
            return
    print("ART_3D_PROXY_OK")
    quit(0)

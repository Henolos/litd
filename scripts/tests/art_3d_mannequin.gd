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
    print("ART_3D_PROXY_OK")
    quit(0)

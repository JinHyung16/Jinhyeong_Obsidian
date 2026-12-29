string rigPath = @"C:\...\rig.txt";
string artFolder = "Assets/_Art/Characters/Glacia/";
string prefabName = "Glacia";
string stylePath = "Assets/Scriptables/Character/GlaciaSwayStyle.asset";
string[][] chainBones = {
  new[] { "wing_left_upper", "wing_left_forearm", "wing_left_outer_1", "wing_left_outer_2" },
  new[] { "wing_right_upper", "wing_right_forearm", "wing_right_outer_1", "wing_right_outer_2" },
  new[] { "tail_bone_0", "tail_bone_1", "tail_bone_2", "tail_bone_3", "tail_bone_4", "tail_bone_5", "tail_bone_6" },
  new[] { "hair_left_bone_0", "hair_left_bone_1" },
  new[] { "hair_right_bone_0", "hair_right_bone_1" } };
string[] pivots = { "wing_left_elbow", "wing_right_elbow", null, null, null };

var ci = System.Globalization.CultureInfo.InvariantCulture;
var lines = System.IO.File.ReadAllLines(rigPath);
var skinType = System.Type.GetType("UnityEngine.U2D.Animation.SpriteSkin, Unity.2D.Animation.Runtime");
var mat = AssetDatabase.LoadAssetAtPath<Material>("Assets/_Art/_Materials/HitFlashSprite.mat");
var style = AssetDatabase.LoadAssetAtPath<ScriptableObject>(stylePath);
var root = new GameObject(prefabName);
var sg = root.AddComponent<UnityEngine.Rendering.SortingGroup>();
var cv = root.AddComponent(typeof(Game.World.CharacterVisual));
var sway = root.AddComponent<Game.World.CharacterSwayVisual>();
var parts = new System.Collections.Generic.List<string[]>();
var partBones = new System.Collections.Generic.Dictionary<string, System.Collections.Generic.List<string[]>>();
foreach (var l in lines) {
  var q = l.Split('|');
  if (q[0] == "P") { parts.Add(q); partBones[q[1]] = new System.Collections.Generic.List<string[]>(); }
  else if (q[0] == "B") partBones[parts[parts.Count - 1][1]].Add(q);
}
parts.Sort((a, b) => { int oa = a[2] == "body" ? 999 : int.Parse(a[3]); int ob = b[2] == "body" ? 999 : int.Parse(b[3]); return oa.CompareTo(ob); });
var nodes = new System.Collections.Generic.Dictionary<string, Transform>();
foreach (var p in parts) {
  string file = p[1], node = p[2];
  float rx = float.Parse(p[4]), ry = float.Parse(p[5]), rw = float.Parse(p[6]), rh = float.Parse(p[7]), dx = float.Parse(p[8]), dy = float.Parse(p[9]);
  var go = new GameObject(node); go.transform.SetParent(root.transform, false);
  go.transform.localPosition = new Vector3((rx + rw / 2f - 128f + dx) / 100f, (ry + rh / 2f - 128f - dy) / 100f, 0f);
  var sr = go.AddComponent<SpriteRenderer>();
  sr.sprite = AssetDatabase.LoadAssetAtPath<Sprite>(artFolder + file + ".png");
  sr.sharedMaterial = mat; sr.sortingOrder = int.Parse(p[3]);
  var bl = partBones[file];
  if (bl.Count == 0) continue;
  bool wing = node.StartsWith("wing_");
  var bt = new Transform[bl.Count];
  for (int k = 0; k < bl.Count; k++) {
    var b = bl[k]; int par = int.Parse(b[2]);
    string bname = wing ? node + "_" + b[1] : b[1];
    var t = new GameObject(bname).transform;
    t.SetParent(par < 0 ? go.transform : bt[par], false);
    float px = float.Parse(b[3], ci), py = float.Parse(b[4], ci);
    t.localPosition = par < 0 ? new Vector3((px - rw / 2f) / 100f, (py - rh / 2f) / 100f, 0f) : new Vector3(px / 100f, py / 100f, 0f);
    t.localRotation = Quaternion.Euler(0f, 0f, float.Parse(b[5], ci));
    bt[k] = t; nodes[bname] = t;
  }
  if (wing) {
    var upper = bt[0]; var forearm = bt[1];
    var flap = new GameObject(node + "_flap").transform; flap.SetParent(go.transform, false); flap.localPosition = upper.localPosition;
    upper.SetParent(flap, true);
    var elbow = new GameObject(node + "_elbow").transform; elbow.SetParent(upper, false);
    elbow.localPosition = forearm.localPosition; elbow.rotation = go.transform.rotation;
    forearm.SetParent(elbow, true);
    nodes[node + "_elbow"] = elbow;
  }
  var skin = go.AddComponent(skinType);
  var sso = new SerializedObject(skin);
  sso.FindProperty("m_RootBone").objectReferenceValue = bt[0];
  var arr = sso.FindProperty("m_BoneTransforms"); arr.arraySize = bt.Length;
  for (int k = 0; k < bt.Length; k++) arr.GetArrayElementAtIndex(k).objectReferenceValue = bt[k];
  sso.FindProperty("m_AlwaysUpdate").boolValue = true;
  sso.ApplyModifiedPropertiesWithoutUndo();
}
var cso = new SerializedObject(cv); cso.FindProperty("_sortingGroup").objectReferenceValue = sg; cso.ApplyModifiedPropertiesWithoutUndo();
var wso = new SerializedObject(sway);
wso.FindProperty("_style").objectReferenceValue = style;
var chains = wso.FindProperty("_chains"); chains.arraySize = chainBones.Length;
for (int c = 0; c < chainBones.Length; c++) {
  var ch = chains.GetArrayElementAtIndex(c);
  var bs = ch.FindPropertyRelative("_bones"); bs.arraySize = chainBones[c].Length;
  for (int k = 0; k < chainBones[c].Length; k++) bs.GetArrayElementAtIndex(k).objectReferenceValue = nodes[chainBones[c][k]];
  ch.FindPropertyRelative("_pivot").objectReferenceValue = pivots[c] != null ? nodes[pivots[c]] : null;
}
wso.ApplyModifiedPropertiesWithoutUndo();
PrefabUtility.SaveAsPrefabAsset(root, "Assets/Prefabs/Character/" + prefabName + ".prefab");
UnityEngine.Object.DestroyImmediate(root);
return "저장";

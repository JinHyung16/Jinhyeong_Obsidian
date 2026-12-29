string folder = "Assets/_Art/Characters/Glacia";

System.Type gen = null, f2 = null, i2 = null;
foreach (var asm in System.AppDomain.CurrentDomain.GetAssemblies()) {
  var t = asm.GetType("UnityEditor.U2D.Animation.BoundedBiharmonicWeightsGenerator"); if (t != null) gen = t;
  var a = asm.GetType("Unity.Mathematics.float2"); if (a != null) f2 = a;
  var b = asm.GetType("Unity.Mathematics.int2"); if (b != null) i2 = b;
}
var calc = gen.GetMethod("Calculate", System.Reflection.BindingFlags.Instance | System.Reflection.BindingFlags.Public | System.Reflection.BindingFlags.NonPublic);
var generator = System.Activator.CreateInstance(gen, true);
var factory = new UnityEditor.U2D.Sprites.SpriteDataProviderFactories(); factory.Init();
var report = new System.Text.StringBuilder();
foreach (var g in AssetDatabase.FindAssets("t:Texture2D", new[] { folder })) {
  var path = AssetDatabase.GUIDToAssetPath(g);
  var imp = AssetImporter.GetAtPath(path);
  var dp = factory.GetSpriteEditorDataProviderFromObject(imp); dp.InitSpriteEditorDataProvider();
  var rect = dp.GetSpriteRects()[0];
  var bp = dp.GetDataProvider<UnityEditor.U2D.Sprites.ISpriteBoneDataProvider>();
  var mp = dp.GetDataProvider<UnityEditor.U2D.Sprites.ISpriteMeshDataProvider>();
  var bones = bp.GetBones(rect.spriteID);
  if (bones == null || bones.Count == 0) continue;
  var wpos = new Vector2[bones.Count]; var wrot = new float[bones.Count];
  for (int k = 0; k < bones.Count; k++) {
    var b = bones[k];
    if (b.parentId < 0) { wpos[k] = b.position; wrot[k] = b.rotation.eulerAngles.z; }
    else { var pr = Quaternion.Euler(0, 0, wrot[b.parentId]); wpos[k] = wpos[b.parentId] + (Vector2)(pr * b.position); wrot[k] = wrot[b.parentId] + b.rotation.eulerAngles.z; }
  }
  var pts = new System.Collections.Generic.List<Vector2>();
  System.Func<Vector2, int> idxOf = p => { for (int q = 0; q < pts.Count; q++) if ((pts[q] - p).sqrMagnitude < 0.01f) return q; pts.Add(p); return pts.Count - 1; };
  var pairs = new int[bones.Count, 2];
  for (int k = 0; k < bones.Count; k++) {
    var end = wpos[k] + (Vector2)(Quaternion.Euler(0, 0, wrot[k]) * new Vector3(bones[k].length, 0, 0));
    pairs[k, 0] = idxOf(wpos[k]); pairs[k, 1] = idxOf(end);
  }
  var verts = mp.GetVertices(rect.spriteID); var indices = mp.GetIndices(rect.spriteID); var edges = mp.GetEdges(rect.spriteID);
  var vArr = System.Array.CreateInstance(f2, verts.Length);
  for (int k = 0; k < verts.Length; k++) vArr.SetValue(System.Activator.CreateInstance(f2, verts[k].position.x, verts[k].position.y), k);
  var eArr = System.Array.CreateInstance(i2, edges.Length);
  for (int k = 0; k < edges.Length; k++) eArr.SetValue(System.Activator.CreateInstance(i2, edges[k].x, edges[k].y), k);
  var cArr = System.Array.CreateInstance(f2, pts.Count);
  for (int k = 0; k < pts.Count; k++) cArr.SetValue(System.Activator.CreateInstance(f2, pts[k].x, pts[k].y), k);
  var bArr = System.Array.CreateInstance(i2, bones.Count);
  for (int k = 0; k < bones.Count; k++) bArr.SetValue(System.Activator.CreateInstance(i2, pairs[k, 0], pairs[k, 1]), k);
  var weights = (BoneWeight[])calc.Invoke(generator, new object[] { System.IO.Path.GetFileName(path), vArr, indices, eArr, cArr, bArr, new int[0] });
  int bad = 0;
  for (int k = 0; k < verts.Length; k++) {
    var w = weights[k]; float sum = w.weight0 + w.weight1 + w.weight2 + w.weight3;
    if (sum < 0.99f || float.IsNaN(sum)) bad++;
    verts[k].boneWeight = w;
  }
  if (bad == 0) {
    mp.SetVertices(rect.spriteID, verts); mp.SetIndices(rect.spriteID, indices); mp.SetEdges(rect.spriteID, edges);
    bp.SetBones(rect.spriteID, bones);
    dp.Apply(); ((TextureImporter)imp).SaveAndReimport();
  }
  report.AppendLine(System.IO.Path.GetFileName(path) + " 정점 " + verts.Length + " 가중치 이상 " + bad + (bad == 0 ? " 적용" : " 건너뜀"));
}
return report.ToString();

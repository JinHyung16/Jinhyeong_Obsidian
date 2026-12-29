string rigPath = @"C:\...\rig.txt";
string folder = "Assets/_Art/Characters/Glacia/";
string templatePath = "Assets/_Art/Characters/Scarlett/c_1_body.png";

AssetDatabase.Refresh();
var ci = System.Globalization.CultureInfo.InvariantCulture;
var lines = System.IO.File.ReadAllLines(rigPath);
var template = (TextureImporter)AssetImporter.GetAtPath(templatePath);
var ts = new TextureImporterSettings(); template.ReadTextureSettings(ts);
string[] platforms = { "DefaultTexturePlatform", "Standalone", "Android", "WebGL", "iOS" };
var factory = new UnityEditor.U2D.Sprites.SpriteDataProviderFactories(); factory.Init();
var report = new System.Text.StringBuilder();
int i = 0;
while (i < lines.Length) {
  var p = lines[i].Split('|'); i++;
  string file = p[1];
  var rect = new Rect(int.Parse(p[4]), int.Parse(p[5]), int.Parse(p[6]), int.Parse(p[7]));
  var bones = new System.Collections.Generic.List<UnityEngine.U2D.SpriteBone>();
  var verts = new System.Collections.Generic.List<UnityEditor.U2D.Sprites.Vertex2DMetaData>();
  int[] tris = null; Vector2Int[] edges = null;
  while (i < lines.Length && !lines[i].StartsWith("P|")) {
    var q = lines[i].Split('|'); i++;
    if (q[0] == "B") {
      var b = new UnityEngine.U2D.SpriteBone();
      b.name = q[1]; b.parentId = int.Parse(q[2]);
      b.position = new Vector3(float.Parse(q[3], ci), float.Parse(q[4], ci), 0f);
      b.rotation = Quaternion.Euler(0, 0, float.Parse(q[5], ci));
      b.length = float.Parse(q[6], ci);
      b.guid = System.Guid.NewGuid().ToString();
      bones.Add(b);
    } else if (q[0] == "V") {
      var wi = q[3].Split(','); var ww = q[4].Split(',');
      var bw = new BoneWeight();
      bw.boneIndex0 = int.Parse(wi[0]); bw.weight0 = float.Parse(ww[0], ci);
      if (wi.Length > 1) { bw.boneIndex1 = int.Parse(wi[1]); bw.weight1 = float.Parse(ww[1], ci); }
      if (wi.Length > 2) { bw.boneIndex2 = int.Parse(wi[2]); bw.weight2 = float.Parse(ww[2], ci); }
      if (wi.Length > 3) { bw.boneIndex3 = int.Parse(wi[3]); bw.weight3 = float.Parse(ww[3], ci); }
      var v = new UnityEditor.U2D.Sprites.Vertex2DMetaData();
      v.position = new Vector2(float.Parse(q[1], ci), float.Parse(q[2], ci)); v.boneWeight = bw;
      verts.Add(v);
    } else if (q[0] == "T") {
      var s = q[1].Split(','); tris = new int[s.Length]; for (int k = 0; k < s.Length; k++) tris[k] = int.Parse(s[k]);
    } else if (q[0] == "E") {
      var s = q[1].Split(','); edges = new Vector2Int[s.Length / 2]; for (int k = 0; k < edges.Length; k++) edges[k] = new Vector2Int(int.Parse(s[2 * k]), int.Parse(s[2 * k + 1]));
    }
  }
  string path = folder + file + ".png";
  var imp = (TextureImporter)AssetImporter.GetAtPath(path);
  imp.SetTextureSettings(ts);
  imp.spriteImportMode = SpriteImportMode.Multiple;
  foreach (var plat in platforms) { var src = template.GetPlatformTextureSettings(plat); src.name = plat; imp.SetPlatformTextureSettings(src); }
  EditorUtility.SetDirty(imp);
  imp.SaveAndReimport();
  var dp = factory.GetSpriteEditorDataProviderFromObject(imp);
  dp.InitSpriteEditorDataProvider();
  var sr = new UnityEditor.SpriteRect();
  sr.name = file + "_0"; sr.rect = rect; sr.alignment = SpriteAlignment.Center; sr.pivot = new Vector2(0.5f, 0.5f);
  sr.spriteID = GUID.Generate();
  dp.SetSpriteRects(new UnityEditor.SpriteRect[] { sr });
  if (bones.Count > 0) {
    dp.GetDataProvider<UnityEditor.U2D.Sprites.ISpriteBoneDataProvider>().SetBones(sr.spriteID, bones);
    var mp = dp.GetDataProvider<UnityEditor.U2D.Sprites.ISpriteMeshDataProvider>();
    mp.SetVertices(sr.spriteID, verts.ToArray()); mp.SetIndices(sr.spriteID, tris); mp.SetEdges(sr.spriteID, edges);
  }
  dp.Apply();
  imp.SaveAndReimport();
  var sp = AssetDatabase.LoadAssetAtPath<Sprite>(path);
  report.AppendLine(file + " " + (sp ? sp.name + " 본 " + UnityEngine.U2D.SpriteDataAccessExtensions.GetBones(sp).Length + " 정점 " + sp.vertices.Length : "실패"));
}
return report.ToString();

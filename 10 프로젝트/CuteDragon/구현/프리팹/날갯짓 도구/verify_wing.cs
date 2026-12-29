string keysPath = @"C:\...\keys.csv";
string prefabPath = "Assets/Prefabs/Character/Glacia.prefab";
string clipPath = "Assets/_Art/Characters/Motion/Glacia.anim";
float amp = 1f;

var ci = System.Globalization.CultureInfo.InvariantCulture;
var rows = System.IO.File.ReadAllLines(keysPath);
var prefab = AssetDatabase.LoadAssetAtPath<GameObject>(prefabPath);
var clip = AssetDatabase.LoadAssetAtPath<AnimationClip>(clipPath);
var pru = new PreviewRenderUtility();
System.Func<GameObject, float[]> measure = go => {
  var m = new System.Collections.Generic.Dictionary<string, Transform>();
  foreach (var t in go.GetComponentsInChildren<Transform>(true)) m[t.name] = t;
  System.Func<Vector3, Vector3, float> ang = (a, b) => Mathf.Atan2(b.y - a.y, b.x - a.x) * Mathf.Rad2Deg;
  var root = m["wing_left_upper"].position; var wr = m["wing_left_outer_1"].position;
  var o = m["wing_left_outer_claw"].position; var mi = m["wing_left_middle_claw"].position; var inn = m["wing_left_inner_claw"].position;
  return new float[] { ang(root, wr), ang(wr, o), ang(wr, mi), ang(wr, inn), (wr - root).magnitude, (o - wr).magnitude, (mi - wr).magnitude, (inn - wr).magnitude };
};
var rest = measure(pru.InstantiatePrefabInScene(prefab));
var go2 = pru.InstantiatePrefabInScene(prefab);
var worst = new float[8];
for (int i = 0; i < rows.Length; i++) {
  clip.SampleAnimation(go2, clip.length * i / (rows.Length - 1));
  var cur = measure(go2);
  var p = rows[i].Split(',');
  for (int j = 0; j < 4; j++) worst[j] = Mathf.Max(worst[j], Mathf.Abs(Mathf.DeltaAngle(rest[j], cur[j]) - amp * float.Parse(p[j], ci)));
  for (int j = 4; j < 8; j++) worst[j] = Mathf.Max(worst[j], Mathf.Abs(cur[j] / rest[j] - (1f - amp * (1f - float.Parse(p[j], ci)))));
}
pru.Cleanup();
return "최대 오차 각도(팔 바깥 가운데 안쪽) " + worst[0].ToString("F2") + " " + worst[1].ToString("F2") + " " + worst[2].ToString("F2") + " " + worst[3].ToString("F2")
  + " · 길이 비율 " + worst[4].ToString("F3") + " " + worst[5].ToString("F3") + " " + worst[6].ToString("F3") + " " + worst[7].ToString("F3");

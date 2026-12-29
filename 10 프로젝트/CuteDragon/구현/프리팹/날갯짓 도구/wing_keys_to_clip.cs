string keysPath = @"C:\...\df2_red_wing_keys.csv";
string[] names = { "Scarlett", "Glacia" };
float[] amps = { 1.3f, 1f };

if (Application.isPlaying) return "Play 를 끄고 돌린다";
var ci = System.Globalization.CultureInfo.InvariantCulture;
var rows = System.IO.File.ReadAllLines(keysPath);
int K = rows.Length; float L = 1.3333334f; float dt = L / (K - 1);
var report = new System.Text.StringBuilder();
for (int n = 0; n < names.Length; n++) {
  string name = names[n]; float amp = amps[n];
  var d = new float[K, 8];
  for (int i = 0; i < K; i++) {
    var p = rows[i].Split(',');
    for (int j = 0; j < 4; j++) d[i, j] = float.Parse(p[j], ci) * amp;
    for (int j = 4; j < 8; j++) d[i, j] = 1f - (1f - float.Parse(p[j], ci)) * amp;
  }
  var prefab = AssetDatabase.LoadAssetAtPath<GameObject>("Assets/Prefabs/Character/" + name + ".prefab");
  var clip = AssetDatabase.LoadAssetAtPath<AnimationClip>("Assets/_Art/Characters/Motion/" + name + ".anim");
  foreach (var bnd in AnimationUtility.GetCurveBindings(clip)) {
    bool drop = bnd.path.Contains("wing_") || bnd.path.Contains("tail") || bnd.path.Contains("dress") || bnd.path.Contains("shawl") || (bnd.path == "" && bnd.propertyName.StartsWith("m_LocalPosition"));
    if (drop) AnimationUtility.SetEditorCurve(clip, bnd, null);
  }
  var gb = new System.Collections.Generic.Dictionary<string, Transform>();
  foreach (var t in prefab.GetComponentsInChildren<Transform>(true)) gb[t.name] = t;
  System.Action<Transform, string, float[]> set = (t, prop, v) => {
    var keys = new Keyframe[K];
    for (int i = 0; i < K; i++) { int a = i == 0 ? K - 2 : i - 1; int c = i == K - 1 ? 1 : i + 1; float s = (v[c] - v[a]) / (2f * dt); keys[i] = new Keyframe(i * dt, v[i], s, s); }
    AnimationUtility.SetEditorCurve(clip, EditorCurveBinding.FloatCurve(AnimationUtility.CalculateTransformPath(t, prefab.transform), typeof(Transform), prop), new AnimationCurve(keys));
  };
  System.Action<Transform, float[]> rotZ = (t, delta) => {
    var v = new float[K]; for (int i = 0; i < K; i++) v[i] = t.localEulerAngles.z + delta[i];
    set(t, "localEulerAnglesRaw.z", v); set(t, "localEulerAnglesRaw.x", new float[K]); set(t, "localEulerAnglesRaw.y", new float[K]);
  };
  foreach (var side in new[] { "left", "right" }) {
    float sign = side == "left" ? 1f : -1f; string w = "wing_" + side + "_";
    System.Action<string, int, int> rot = (bone, angCol, minusCol) => {
      var v = new float[K]; for (int i = 0; i < K; i++) v[i] = sign * (d[i, angCol] - (minusCol >= 0 ? d[i, minusCol] : 0f));
      rotZ(gb[w + bone], v);
    };
    System.Action<string, int> shrink = (bone, sCol) => {
      var t = gb[w + bone]; var vx = new float[K]; var vy = new float[K];
      for (int i = 0; i < K; i++) { vx[i] = t.localPosition.x * d[i, sCol]; vy[i] = t.localPosition.y * d[i, sCol]; }
      set(t, "m_LocalPosition.x", vx); set(t, "m_LocalPosition.y", vy);
    };
    rot("upper", 0, -1); rot("outer_1", 1, 0); rot("middle_1", 2, 0); rot("inner_1", 3, 0);
    shrink("elbow", 4); shrink("outer_1", 4); shrink("middle_1", 4); shrink("inner_1", 4);
    shrink("outer_2", 5); shrink("outer_3", 5); shrink("outer_claw", 5);
    shrink("middle_2", 6); shrink("middle_claw", 6);
    shrink("inner_2", 7); shrink("inner_claw", 7);
  }
  System.Func<float, float> warp = f => f <= 13f ? f / 13f * 0.30f : f <= 20f ? 0.30f + (f - 13f) / (20f - 13f) * (0.65f - 0.30f) : 0.65f + (f - 20f) / (40f - 20f) * (1f - 0.65f);
  var tailRot = new float[7][];
  for (int k = 0; k < 7; k++) {
    tailRot[k] = new float[K];
    float A = 2f + 0.5f * k;
    for (int i = 0; i < K; i++) tailRot[k][i] = A * Mathf.Sin(2f * Mathf.PI * (warp(i) - 0.07f * k));
    rotZ(gb["tail_bone_" + k], tailRot[k]);
    if (k >= 2) {
      var t = gb["tail_bone_" + k]; var vx = new float[K];
      for (int i = 0; i < K; i++) { float c = 16f + 1.2f * k; float x = (i - c) / 4f; vx[i] = t.localPosition.x * (1f - 0.07f * Mathf.Exp(-x * x)); }
      set(t, "m_LocalPosition.x", vx);
    }
  }
  foreach (var chain in new[] { "dress_bone_", "dress_left_bone_", "dress_right_bone_", "shawl_bone_" }) {
    for (int k = 0; k < 7; k++) {
      Transform t; if (!gb.TryGetValue(chain + k, out t)) break;
      var v = new float[K]; for (int i = 0; i < K; i++) v[i] = 0.1f * tailRot[k][i];
      rotZ(t, v);
    }
  }
  var lift = new float[K];
  for (int i = 0; i < K; i++) { float x = (i - 18f) / 5f; lift[i] = 0.02f * Mathf.Exp(-x * x); }
  set(prefab.transform, "m_LocalPosition.y", lift);
  EditorUtility.SetDirty(clip);
  AssetDatabase.SaveAssets();
  report.AppendLine(Game.Core.BoneMotionBaker.Bake(prefab, clip).Trim());
}
return report.ToString();

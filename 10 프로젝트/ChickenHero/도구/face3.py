import sys
from chick4 import *
K="Edit image 1. Keep everything exactly the same: same character, same pose, same position, same size, same colors, same clothes, same thick dark maroon outline, same plain background. Change ONLY the face: {}"
F={"blink":"both eyes are gently closed, drawn as two simple thick curved lines. The beak stays the same.",
"shoot":"the beak is wide open in a loud battle shout showing a red tongue, eyes wide open and determined.",
"hurt":"it is in pain: both eyes are squeezed shut drawn as > and < shapes, mouth open crying ouch, one small tear drop."}
PICK=dict(x.split("=") for x in sys.argv[1:])
X={"pink":{"blink":"behind the star sunglasses nothing changes, the beak is closed in a small smug smile."},"gold":{"blink":"the black sunglasses stay, the beak is closed in a small smug smile.","hurt":"the black sunglasses are knocked crooked, mouth open crying ouch, one small tear drop."},
"black":{"shoot":"eyes wide open and fierce, eyebrows raised, the red scarf stays."}}
X["pink"]["hurt"]="the star sunglasses are knocked crooked, mouth open crying ouch, one small tear drop."
J=[]
for n,s in PICK.items():
    p=flat(n,f"v3/{n}_{s}.png",f"v3/b_{n}.png")
    for e in F:
        if e=="blink" and n=="sky": continue
        J.append((f"{n}_{e}",wf("v3_"+n,K.format(X.get(n,{}).get(e,F[e])),[p],1024,1024,7)))
    J.append((f"{n}_base",wf("v3_"+n,"Reproduce image 1 exactly, unchanged.",[p],1024,1024,7)))
run(J,None,"v3")

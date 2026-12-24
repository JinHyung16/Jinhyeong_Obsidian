import sys
from chick3 import *
T=("Edit the chicken of image 1. Keep the same drawing style, the same thick dark maroon outline, the same huge round head, tiny body and short orange legs, the same flat cel shading with one crisp shadow. {} Her or his plumage is entirely {}, head, body and wings alike. The wings are always feathered wings with three rounded feather tips, never human hands, never bare skin. Lively asymmetrical pose. No white border around the character, no sticker edge. Full body, centered, nothing cropped, plain flat {} background, no text.")
P={
"chiro":("creamy white","He is a tiny superhero: his red cape blows wide to the right in the wind, yellow lightning bolt on the belly, one feathered wing stretched straight up to the sky in a hero pose, the other wing on the hip, cocky open-beak grin, thick angry eyebrows."),
"yellow":("bright lemon yellow","Add half of a cracked white eggshell worn as a hat, huge round scared watery eyes, a long light blue snot drip from the beak, both wings pressed against the cheeks."),
"pink":("bubblegum pink","Add a huge red ribbon bow on top of the head and pink star shaped sunglasses pushed up on the forehead, smug half-closed eyes with long eyelashes, one wing on the hip and the other wing touching the cheek."),
"sky":("pastel sky blue","Add a long droopy navy blue nightcap with a white pompom, peacefully closed eyes, one light blue snot bubble at the beak, both wings hugging a big white pillow."),
"mint":("mint green","Make both cheeks stuffed and round, two green leaves sprouting on the head, biting a big yellow corn cob held with both wings, corn crumbs flying, greedy sparkling eyes."),
"red":("fiery red orange","Add a white karate headband with two long tails fluttering to the right, white bandage wraps on both wings, a boxing stance with one wing punching toward the viewer, furious eyebrows, flame shaped yellow and red comb."),
"purple":("vivid purple","Give a very tall spiky dark violet mohawk, a black leather vest with silver studs, holding a red electric guitar, one eye winking, tongue sticking out."),
"black":("dark charcoal grey","Make a ninja: a thick red scarf wrapped around the neck under the closed beak like a collar, its two long ends fluttering out behind the back to the left at neck height, a steel grey headband with a metal plate, the brown handle of a wooden sword sticking out behind the right shoulder, one wing raised with two feathers in front of the chest, sharp narrow eyes."),
"gold":("shiny golden yellow","Add black sunglasses, a thick gold chain necklace with a white egg pendant, one wing holding a fan of green paper money, big smug toothy grin."),
"king":("pure white","A grumpy little king: an oversized golden crown with red gems tilted and slipping over one eye, a red royal cape with white fur trim, one wing holding a golden scepter topped with a fried drumstick, bored deadpan half-closed eyes, chin up."),
}
def job(n,s): c,t=P[n]; return (f"{n}_{s}",wf("v3_"+n,T.format(t,c,"pink" if n=="sky" else "sky blue"),[flat(n)],1024,1024,s))
if __name__=="__main__":
    ns=list(P) if sys.argv[1]=="all" else sys.argv[1].split(",")
    run([job(n,int(s)) for n in ns for s in sys.argv[2].split(",")],sys.argv[3],"v3")

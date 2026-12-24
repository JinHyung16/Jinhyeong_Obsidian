import sys,os
from klein import *
from new2 import A,EN,O
B=("Use image 1 only as a style reference: thick dark maroon outlines on props, flat cel-shaded saturated colors, chunky round shapes, cute mobile game. Draw a completely NEW place with a different layout, not the bushes of image 1. "
"View straight from above, vertical mobile game battlefield. {} "
"The wide middle lane, about two thirds of the width, runs from the bottom edge to the top edge and stays walkable and free of objects, its ground has only quiet low-contrast two-tone patterns. Props are big, varied in size, and unevenly spaced, clustered along the left and right borders and partly cut by the picture edge, each with a soft drop shadow on the ground. Hand-made look, not symmetrical, nothing repeated. No characters, no animals, no text.")
G={
"battlebg":"A fox forest trail: dusty tan dirt lane with faint wagon tracks and grass tufts eating into its edges, mossy fallen log, tree stumps, leafy oak crowns seen from above, a leaning wooden fence, red mushrooms and small white daisies.",
"bg_den":"Inside an underground raccoon hideout: packed brown earth lane with a few flat stones, wooden mine-like support beams, hanging oil lanterns with warm light pools, stacked barrels, sacks, wooden crates and straw nests full of stolen white eggs, thick curling roots.",
"bg_swamp":"A snake swamp: the lane is a wide old boardwalk of olive brown wooden planks laid across, with nail heads and mossy gaps, on both sides dark teal swamp water with lily pads, pink lotus flowers, cattail reeds and a half sunk rowboat.",
"bg_cliff":"A hawk mountain ledge high in the sky: pale sandstone slab lane with cracks, both sides drop into blue sky with fluffy clouds far below, broken rock pillars, rope posts with small red flags, big twig nests with feathers.",
"bg_mountain":"A snowy bear mountain pass: icy blue-grey snow lane with faint paw-print dents and snow drifts, snow covered pine trees seen from above, a frozen pond, wooden honey barrels, a log pile with snow on top, dark grey boulders.",
"bg_moon":"A wolf forest under moonlight: blue violet cobblestone lane with worn stones, broken stone pillars, dark indigo pine trees, a round puddle reflecting a yellow full moon, glowing pale yellow flowers.",
"bg_river":"A crocodile river sandbar: warm beige sand lane with ripple lines, turquoise river water with white foam on both sides, big palm leaves, a broken wooden dock, smooth stones, seashells and a fishing net.",
"bg_night":"An owl scholar forest at midnight: dusty purple dirt lane with fallen leaves, gigantic twisted tree roots, tall stacks of old books, melted candles with warm light, glowing teal mushrooms and small star lanterns.",
"bg_gold":"A golden canyon mine: warm ochre rock lane with cracks, orange layered canyon rocks, a mine cart full of gold nuggets on a short curved rail at one side, wooden scaffold, pickaxes, round cactus.",
"bg_factory":"A fried chicken factory: grey-cream steel tile lane with faint scratches and yellow hazard stripe edges, conveyor belt with fried drumsticks on one side, big red oil vats with bubbling yellow oil, pipes with valves, stacks of red and white paper buckets on the other side.",
}
def bg(n,s): return (f"{n}_{s}",wf("v3_"+n,B.format(G[n]),["v2/battlebg.png"],768,1536,s,cut=False))
if __name__=="__main__":
    ns=list(G) if sys.argv[1]=="B" else sys.argv[1].split(",")
    run([bg(n,int(s)) for n in ns for s in sys.argv[2].split(",")],sys.argv[3],"v3")

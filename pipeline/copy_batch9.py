"""Copy for batch9 (6 Dec 2026): 6 canvases, 6 pillows, 6 blankets -> listings/batch4.json"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
from copy_v3 import CANVAS_SIZES, CANVAS_GOOD, PILLOW_SIZES, PILLOW_GOOD, THANKS

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SMALL = {"and", "with", "for", "a", "the", "of", "in", "on", "to", "at", "by", "an"}

BLANKET_SIZES = """📏 AVAILABLE SIZES
• 30 × 40 inches (76 × 102 cm), a lap or baby size throw
• 50 × 60 inches (127 × 152 cm), the classic sofa throw
• 60 × 80 inches (152 × 203 cm), big enough to share or to cover a bed
Pick your size from the menu before adding to cart. The size guide photo shows all three side by side."""

BLANKET_GOOD = """🧺 GOOD TO KNOW
• Velveteen plush, 100% polyester, medium heavy weight and extra soft to the touch
• Printed on one side in rich, vivid color, soft white back
• Machine wash cold on a gentle cycle, tumble dry low, do not iron or bleach
• Sizes can run up to 3 inches (7 cm) smaller than listed because of the way the fabric is cut and sewn
• Made to order just for you, ready to ship in 2 to 5 business days
• FREE shipping worldwide
• Arrived damaged? Send us a photo within 14 days and we will replace it free of charge
• Not sure about the size? Send us a message before ordering and we're happy to help
• Colors can look slightly different from screen to screen
• Room decor in the photos is not included"""

# slug, kind, title, opener, (emoji, heading, mood), love, where, ideal, gift, closer, tags
ITEMS = [
    ("cardinal-snowy-fence", "canvas",
     "Red Cardinal on Snowy Fence Canvas Wall Art, Winter Bird Oil Painting, Christmas Decor, Memorial Gift for Mom",
     "A bright red cardinal rests on an old snowy fence post among frosted pine and red winterberries, glowing in golden winter light.",
     ("❤️", "A VISITOR FROM ABOVE", "Cardinal red, snowy white and pine green. Peaceful, warm and full of meaning."),
     [("Red Cardinal", "a cherished symbol of love"), ("Snowy Fence", "quiet country charm"), ("Winterberries", "festive red touches"), ("Oil Brushwork", "rich, textured strokes")],
     "Lovely above a sofa, fireplace, bed or desk, and in any cozy winter corner.",
     ["Living rooms", "Bedrooms", "Entryways", "Home offices", "Cabins", "Christmas decor"],
     "Many believe a cardinal is a sign that a loved one is near. A gentle sympathy or remembrance gift, and a beautiful Christmas gift for bird lovers.",
     "When cardinals appear, loved ones are near.",
     ["cardinal wall art", "cardinal painting", "memorial gift", "sympathy gift", "red bird art", "winter bird art",
      "christmas wall art", "bird lover gift", "remembrance gift", "oil painting print", "gift for mom", "farmhouse decor", "snowy bird art"]),
    ("red-fox-snowy-meadow", "canvas",
     "Red Fox in Snowy Meadow Canvas Wall Art, Winter Sunrise Oil Painting, Woodland Cabin Decor, Nature Lover Gift",
     "A red fox stands alert in a snowy meadow at sunrise, with frosted grasses, birch and pine trees glowing in soft pink light.",
     ("🦊", "A WINTER MORNING WANDER", "Fox orange, blush sunrise and snowy blue. Calm, wild and beautiful."),
     [("Red Fox", "alert and graceful"), ("Snowy Meadow", "frosted winter grasses"), ("Sunrise Glow", "soft pink and gold light"), ("Oil Brushwork", "rich, textured strokes")],
     "Striking above a sofa, bed or desk, in a cabin, lodge, office or living room.",
     ["Living rooms", "Bedrooms", "Cabins", "Home offices", "Lodges", "Winter decor"],
     "A thoughtful gift for fox fans, hikers and nature lovers. Great for Christmas, birthdays and housewarmings.",
     "Quiet mornings in the wild.",
     ["fox wall art", "fox painting", "winter wall art", "woodland decor", "cabin wall art", "nature lover gift",
      "snowy landscape", "red fox art", "wildlife painting", "oil painting print", "lodge decor", "christmas gift", "forest wall art"]),
    ("ducks-misty-pond", "canvas",
     "Mallard Ducks on Misty Pond Canvas Wall Art, Duck Family Oil Painting, Farmhouse Lake Decor, Gift for Mom",
     "A mallard pair and three little ducklings glide across a calm misty pond at dawn, with cattails, reeds and a willow behind.",
     ("🦆", "A PEACEFUL DAWN ON THE POND", "Soft golds, sage greens and misty blues. Calm, gentle and nostalgic."),
     [("Duck Family", "mallards and ducklings"), ("Misty Pond", "golden reflections"), ("Cattails and Willow", "classic countryside charm"), ("Oil Brushwork", "rich, textured strokes")],
     "Beautiful in a farmhouse living room, kitchen, entryway, lake house or nursery.",
     ["Living rooms", "Lake houses", "Farmhouse kitchens", "Entryways", "Nurseries", "Country decor"],
     "A sweet gift for moms, grandparents and nature lovers. Great for Mother's Day, birthdays and housewarmings.",
     "Family is the calm in every season.",
     ["duck wall art", "mallard painting", "duck family art", "farmhouse wall art", "lake house decor", "pond painting",
      "country wall decor", "bird lover gift", "gift for mom", "oil painting print", "nursery wall art", "rustic decor", "nature wall art"]),
    ("rooster-farmhouse-sunrise", "canvas",
     "Rooster at Sunrise Canvas Wall Art, Farmhouse Kitchen Oil Painting, Rustic Country Decor, Gift for Farm Lovers",
     "A proud, colorful rooster stands on a rustic wooden fence before a farmhouse garden of sunflowers and wildflowers at sunrise.",
     ("🐓", "GOOD MORNING FROM THE FARM", "Golden sunrise, rooster red and sunflower yellow. Bright, warm and cheerful."),
     [("Proud Rooster", "bold, colorful feathers"), ("Sunflowers", "a cheerful farm garden"), ("Golden Sunrise", "warm morning light"), ("Oil Brushwork", "rich, textured strokes")],
     "Perfect in a farmhouse kitchen, dining room, breakfast nook or entryway.",
     ["Kitchens", "Dining rooms", "Breakfast nooks", "Entryways", "Farmhouse homes", "Country decor"],
     "A cheerful gift for farm lovers, chicken keepers and moms. Great for housewarmings, birthdays and Mother's Day.",
     "Rise and shine, it's a farm day.",
     ["rooster wall art", "rooster painting", "kitchen wall art", "farmhouse decor", "country kitchen art", "chicken lover gift",
      "farm animal art", "sunflower painting", "rustic wall art", "oil painting print", "dining room art", "farm lover gift", "breakfast nook art"]),
    ("bluebird-magnolia", "pillow",
     "Bluebird on Magnolia Throw Pillow, Painted Botanical Cushion, Elegant Spring Decor, Gift for Bird Lovers",
     "An eastern bluebird perches on a branch of white and blush magnolia blossoms, painted on a soft cream cushion.",
     ("💙", "BLUEBIRD OF HAPPINESS", "Soft blue, blush and creamy white. Elegant, fresh and calming."),
     [("Eastern Bluebird", "a symbol of happiness"), ("Magnolia Blossoms", "soft white and blush"), ("Cream Background", "light and elegant"), ("Same Art Both Sides", "looks lovely from any angle")],
     "Perfect on a sofa, bed, reading chair or sunroom bench.",
     ["Living rooms", "Bedrooms", "Sunrooms", "Reading nooks", "Cottages", "Spring decor"],
     "A lovely gift for bird watchers, gardeners and moms. Matches our bluebird and magnolia blanket.",
     "A little happiness on every branch.",
     ["bluebird pillow", "bird pillow", "magnolia pillow", "botanical pillow", "bird lover gift", "spring pillow",
      "cushion cover", "gift for mom", "cottage decor", "sofa pillow", "floral pillow", "elegant decor", "birdwatcher gift"]),
    ("owl-autumn-leaves", "pillow",
     "Owl Throw Pillow with Autumn Leaves, Painted Woodland Cushion, Cozy Fall Cabin Decor, Gift for Nature Lovers",
     "A cute tawny owl perches among golden and rust oak leaves and acorns, painted on a soft cream cushion.",
     ("🦉", "WISE AND COZY", "Rust, mustard and warm brown on cream. Cozy, earthy and charming."),
     [("Tawny Owl", "a wise little friend"), ("Autumn Leaves", "golden oak and rust"), ("Acorns", "woodland details"), ("Same Art Both Sides", "looks lovely from any angle")],
     "Perfect on a sofa, armchair, bed or cabin bench all through the cozy season.",
     ["Living rooms", "Bedrooms", "Cabins", "Reading nooks", "Farmhouse homes", "Autumn decor"],
     "A charming gift for owl lovers, teachers and nature fans. Matches our owl and autumn leaves blanket.",
     "Hoo loves cozy days.",
     ["owl pillow", "fall pillow", "autumn pillow", "woodland pillow", "owl lover gift", "cabin decor",
      "cushion cover", "cozy decor", "teacher gift", "sofa pillow", "rustic pillow", "acorn pillow", "nature gift"]),
    ("hummingbird-blossoms", "pillow",
     "Hummingbird Throw Pillow, Painted Garden Bird and Blossoms Cushion, Botanical Sunroom Decor, Gift for Mom",
     "A ruby-throated hummingbird hovers beside pink and coral trumpet flowers, painted on a soft cream cushion.",
     ("🌺", "A TINY GARDEN JEWEL", "Emerald green, coral and blush pink on cream. Bright, delicate and joyful."),
     [("Hummingbird", "a shimmering garden visitor"), ("Trumpet Flowers", "pink and coral blooms"), ("Cream Background", "light and fresh"), ("Same Art Both Sides", "looks lovely from any angle")],
     "Perfect on a sofa, sunroom chair, porch bench or bed.",
     ["Living rooms", "Sunrooms", "Porches", "Bedrooms", "Cottages", "Garden decor"],
     "A cheerful gift for gardeners, bird watchers and moms. Matches our hummingbird blanket.",
     "Joy comes in small, bright wings.",
     ["hummingbird pillow", "bird pillow", "floral pillow", "garden decor", "gift for mom", "botanical pillow",
      "cushion cover", "bird lover gift", "sunroom decor", "sofa pillow", "gardener gift", "spring pillow", "porch pillow"]),
    ("duckling-wildflowers", "pillow",
     "Ducklings Throw Pillow with Wildflowers, Painted Farmhouse Cushion, Spring Nursery Decor, Easter Gift",
     "Two fluffy yellow ducklings sit together among daisies and forget-me-nots, painted on a soft cream cushion.",
     ("🐥", "LITTLE BEST FRIENDS", "Sunny yellow, sky blue and soft cream. Sweet, fresh and cheerful."),
     [("Ducklings", "two fluffy friends"), ("Wildflowers", "daisies and forget-me-nots"), ("Soft Cream", "light and fresh"), ("Same Art Both Sides", "looks lovely from any angle")],
     "Perfect in a nursery, kids room, farmhouse kitchen bench or on the sofa for spring.",
     ["Nurseries", "Kids rooms", "Living rooms", "Farmhouse homes", "Sunrooms", "Spring decor"],
     "A sweet gift for Easter baskets, baby showers and grandkids. Matches our duck pond blanket.",
     "Better together.",
     ["duckling pillow", "easter pillow", "spring pillow", "farmhouse pillow", "nursery pillow", "baby shower gift",
      "cushion cover", "easter gift", "kids room pillow", "sofa pillow", "duck decor", "wildflower pillow", "gift for kids"]),
]

BLANKETS = {
    "bluebirds-magnolia": dict(
        title="Bluebird Blanket with Magnolia Blossoms, Velveteen Plush Throw, Elegant Botanical Sofa Decor, Gift for Mom",
        opener="Eastern bluebirds perch and flutter among white and blush magnolia blossoms on a soft cream velveteen throw.",
        mood=("💙", "BLUEBIRD OF HAPPINESS", "Soft blue, blush and creamy white. Elegant, fresh and calming."),
        love=[("Bluebirds", "perched and in flight"), ("Magnolia Blossoms", "white and blush blooms"), ("Cream Background", "light and elegant"), ("Velveteen Plush", "smooth, soft and warm")],
        where="Perfect for the sofa, a guest bed, a reading chair or a sunroom.",
        ideal=["Living rooms", "Bedrooms", "Sunrooms", "Reading nooks", "Cottages", "Spring decor"],
        gift="A lovely gift for moms, grandmothers and bird lovers. Matches our bluebird and magnolia pillow.",
        closer="Wrap up in a little happiness.",
        tags=["bluebird blanket", "bird blanket", "magnolia decor", "velveteen blanket", "botanical throw", "gift for mom", "bird lover gift", "cozy throw", "plush blanket", "sofa blanket", "spring decor", "floral blanket", "gift for grandma"]),
    "hummingbirds-florals": dict(
        title="Hummingbird Blanket with Garden Flowers, Velveteen Plush Throw, Botanical Sunroom Decor, Gift for Gardeners",
        opener="Ruby-throated hummingbirds hover among pink trumpet flowers and fuchsia blossoms on a soft cream velveteen throw.",
        mood=("🌺", "A GARDEN IN BLOOM", "Emerald, coral and blush pink on cream. Bright, delicate and joyful."),
        love=[("Hummingbirds", "hovering and feeding"), ("Garden Flowers", "trumpet flowers and fuchsia"), ("Cream Background", "light and fresh"), ("Velveteen Plush", "smooth, soft and warm")],
        where="Perfect for the sofa, a porch swing, a sunroom chair or the bed.",
        ideal=["Living rooms", "Sunrooms", "Porches", "Bedrooms", "Cottages", "Garden decor"],
        gift="A cheerful gift for gardeners, moms and bird watchers. Matches our hummingbird pillow.",
        closer="Small wings, big joy.",
        tags=["hummingbird blanket", "bird blanket", "floral blanket", "velveteen blanket", "garden decor", "gift for mom", "gardener gift", "cozy throw", "plush blanket", "sofa blanket", "botanical throw", "bird lover gift", "sunroom decor"]),
    "owls-autumn-leaves": dict(
        title="Owl Blanket with Autumn Leaves, Velveteen Plush Throw, Cozy Fall Cabin Decor, Woodland Gift for Teachers",
        opener="Tawny and barn owls perch on little branches among golden oak leaves, acorns and mushrooms on a soft cream velveteen throw.",
        mood=("🦉", "COZY AUTUMN WOODS", "Rust, mustard, brown and olive. Earthy, warm and charming."),
        love=[("Owls", "tawny and barn owls"), ("Autumn Leaves", "oak and maple"), ("Acorns and Mushrooms", "woodland details"), ("Velveteen Plush", "smooth, soft and warm")],
        where="Perfect for the sofa, a cabin bed, a reading chair or fall movie nights.",
        ideal=["Living rooms", "Bedrooms", "Cabins", "Reading nooks", "Dorm rooms", "Autumn decor"],
        gift="A cozy gift for owl lovers, teachers and nature fans. Matches our owl and autumn leaves pillow.",
        closer="Hoo needs a cozy night in?",
        tags=["owl blanket", "fall blanket", "autumn throw", "velveteen blanket", "woodland decor", "owl lover gift", "cabin decor", "cozy throw", "plush blanket", "sofa blanket", "teacher gift", "cottagecore throw", "nature gift"]),
    "deer-winter-greenery": dict(
        title="Deer Blanket with Pine and Holly, Velveteen Plush Throw, Winter Cabin Christmas Decor, Woodland Gift",
        opener="Gentle deer and fawns rest among pine sprigs, holly berries, pinecones and snowflakes on a soft cream velveteen throw.",
        mood=("🦌", "A QUIET WINTER FOREST", "Warm brown, pine green and berry red. Calm, cozy and festive."),
        love=[("Deer and Fawns", "standing and resting"), ("Pine and Holly", "classic winter greenery"), ("Snowflakes", "a soft seasonal touch"), ("Velveteen Plush", "smooth, soft and warm")],
        where="Perfect for the sofa, a guest bed, a cabin or holiday movie nights.",
        ideal=["Living rooms", "Bedrooms", "Cabins", "Lodges", "Christmas decor", "Woodland decor"],
        gift="A cozy gift for nature lovers, hunters and families. Great for Christmas and Christmas Eve boxes.",
        closer="Peace and calm all winter long.",
        tags=["deer blanket", "christmas blanket", "winter blanket", "velveteen blanket", "cabin decor", "woodland throw", "holiday throw", "cozy throw", "plush blanket", "sofa blanket", "christmas eve box", "nature gift", "lodge decor"]),
    "chickadees-pinecones": dict(
        title="Chickadee Blanket with Pinecones, Velveteen Plush Throw, Cozy Winter Sofa Decor, Gift for Bird Lovers",
        opener="Little chickadees perch on pine branches with pinecones, red winterberries and snowflakes on a soft cream velveteen throw.",
        mood=("🐦", "WINTER BIRD SONG", "Soft grey, pine green and berry red on cream. Cozy, sweet and calm."),
        love=[("Chickadees", "cheerful winter birds"), ("Pinecones", "rustic woodland charm"), ("Winterberries", "bright red touches"), ("Velveteen Plush", "smooth, soft and warm")],
        where="Perfect for the sofa, a reading chair, a cabin bed or a window seat.",
        ideal=["Living rooms", "Bedrooms", "Cabins", "Reading nooks", "Winter decor", "Christmas decor"],
        gift="A charming gift for bird watchers, grandparents and moms. Matches our chickadee pillow and canvas.",
        closer="Little songs for cold days.",
        tags=["chickadee blanket", "bird blanket", "winter blanket", "velveteen blanket", "bird lover gift", "pinecone decor", "cabin decor", "cozy throw", "plush blanket", "sofa blanket", "gift for grandma", "christmas blanket", "birdwatcher gift"]),
    "hedgehogs-autumn-berries": dict(
        title="Hedgehog Blanket with Autumn Berries, Velveteen Plush Throw, Cottagecore Sofa Decor, Cute Animal Lover Gift",
        opener="Cute hedgehogs wander and curl up among rose hips, blackberries, mushrooms and autumn leaves on a soft cream velveteen throw.",
        mood=("🦔", "A COTTAGECORE AUTUMN", "Warm brown, rust, berry and olive. Sweet, earthy and cozy."),
        love=[("Hedgehogs", "walking and curled up"), ("Autumn Berries", "rose hips and blackberries"), ("Little Mushrooms", "woodland details"), ("Velveteen Plush", "smooth, soft and warm")],
        where="Perfect for the sofa, a reading nook, a dorm bed or fall movie nights.",
        ideal=["Living rooms", "Bedrooms", "Dorm rooms", "Reading nooks", "Cottages", "Autumn decor"],
        gift="A sweet gift for hedgehog lovers, teens and cottagecore fans. Matches our hedgehog pillow.",
        closer="Small, round and endlessly cozy.",
        tags=["hedgehog blanket", "cottagecore throw", "fall blanket", "velveteen blanket", "woodland decor", "animal lover gift", "autumn throw", "cozy throw", "plush blanket", "sofa blanket", "teen gift", "cute blanket", "dorm blanket"]),
    "dachshunds-wildflowers": dict(
        title="Dachshund Blanket with Wildflowers, Velveteen Plush Throw, Cozy Doxie Sofa Decor, Gift for Wiener Dog Lovers",
        opener="Red, black and tan and dapple dachshunds sit and trot among daisies, wildflowers and lavender on a soft cream velveteen throw.",
        mood=("🌭", "DOXIE LOVE", "Warm browns and soft wildflower colors on cream. Sweet, playful and cozy."),
        love=[("Dachshunds", "red, black and tan, dapple"), ("Wildflowers", "daisies and lavender"), ("Cream Background", "light and cheerful"), ("Velveteen Plush", "smooth, soft and warm")],
        where="Perfect for the sofa, the bed, the dog's favorite spot or movie nights.",
        ideal=["Living rooms", "Bedrooms", "Family rooms", "Dorm rooms", "Cottages", "Dog lovers homes"],
        gift="A sweet gift for doxie moms, dog dads and dachshund lovers. Matches our dachshund pillow.",
        closer="Life is better with a doxie.",
        tags=["dachshund blanket", "doxie gift", "dog blanket", "velveteen blanket", "wiener dog gift", "dog lover gift", "gift for dog mom", "cozy throw", "plush blanket", "sofa blanket", "floral blanket", "dog decor", "pet lover gift"]),
    "ducks-pond-reeds": dict(
        title="Duck Blanket with Ducklings and Cattails, Velveteen Plush Throw, Farmhouse Lake House Decor, Gift for Mom",
        opener="Mallard ducks and fluffy ducklings paddle among cattails, reeds and water lilies on a soft cream velveteen throw.",
        mood=("🦆", "LIFE ON THE POND", "Green, teal, brown and soft yellow. Calm, sweet and countryside fresh."),
        love=[("Ducks and Ducklings", "swimming and waddling"), ("Cattails and Reeds", "classic pond charm"), ("Water Lilies", "soft floating blooms"), ("Velveteen Plush", "smooth, soft and warm")],
        where="Perfect for a farmhouse sofa, lake house, nursery chair or guest bed.",
        ideal=["Living rooms", "Lake houses", "Nurseries", "Bedrooms", "Farmhouse homes", "Country decor"],
        gift="A sweet gift for moms, grandparents and duck lovers. Matches our duckling pillow and mallard canvas.",
        closer="Just ducky and cozy.",
        tags=["duck blanket", "duckling blanket", "farmhouse throw", "velveteen blanket", "lake house decor", "gift for mom", "nursery blanket", "cozy throw", "plush blanket", "sofa blanket", "country decor", "easter gift", "bird lover gift"]),
    "hens-roosters-wildflowers": dict(
        title="Chicken Blanket with Hens and Roosters, Velveteen Plush Throw, Farmhouse Sofa Decor, Gift for Farm Lovers",
        opener="Colorful hens, proud roosters and fluffy chicks among daisies, sunflowers and wheat on a soft cream velveteen throw.",
        mood=("🐓", "FARM FRESH AND COZY", "Red, rust, golden yellow and green. Warm, cheerful and rustic."),
        love=[("Hens and Roosters", "proud farm friends"), ("Fluffy Chicks", "sweet little details"), ("Sunflowers and Wheat", "farm garden charm"), ("Velveteen Plush", "smooth, soft and warm")],
        where="Perfect for a farmhouse sofa, kitchen bench, guest bed or porch swing.",
        ideal=["Living rooms", "Farmhouse homes", "Kitchens", "Bedrooms", "Porches", "Country decor"],
        gift="A fun gift for chicken keepers, farm lovers and moms. Matches our rooster canvas.",
        closer="Home is where the hens are.",
        tags=["chicken blanket", "rooster blanket", "farmhouse throw", "velveteen blanket", "chicken lover gift", "farm decor", "country decor", "cozy throw", "plush blanket", "sofa blanket", "gift for mom", "hen decor", "farm lover gift"]),
    "robins-holly-winter": dict(
        title="Robin Blanket with Holly Berries, Velveteen Plush Throw, Vintage Christmas Sofa Decor, Gift for Bird Lovers",
        opener="Plump little robins hop and perch among holly branches, red berries, ivy and snowflakes on a soft cream velveteen throw.",
        mood=("🎄", "A VINTAGE CHRISTMAS", "Classic red, holly green and soft brown on cream. Festive, warm and timeless."),
        love=[("Robins", "cheerful winter birds"), ("Holly Berries", "bright festive red"), ("Ivy and Snowflakes", "classic winter touches"), ("Velveteen Plush", "smooth, soft and warm")],
        where="Perfect for the sofa, an armchair, a guest bed or holiday movie nights.",
        ideal=["Living rooms", "Bedrooms", "Cottages", "Farmhouse homes", "Christmas decor", "Winter decor"],
        gift="A festive gift for bird lovers, grandmothers and moms. Matches our robin and holly pillow.",
        closer="Merry and bright, wrapped up tight.",
        tags=["robin blanket", "christmas blanket", "holly blanket", "velveteen blanket", "vintage christmas", "bird lover gift", "holiday throw", "cozy throw", "plush blanket", "sofa blanket", "gift for grandma", "christmas eve box", "festive decor"]),
}


def check(slug, title, tags, problems):
    ws = [w.lower() for w in re.findall(r"[A-Za-z']+", title)]
    dup = sorted({w for w in ws if ws.count(w) > 1 and w not in SMALL})
    if len(title) > 140 or ":" in title or dup:
        problems.append(("title", slug, len(title), dup))
    bad = [t for t in tags if len(t) > 20]
    if len(tags) != 13 or bad or len(set(tags)) != 13:
        problems.append(("tags", slug, len(tags), bad))


def build():
    out, problems = {}, []
    for (slug, kind, title, opener, (emo, head, mood), love, where, ideal, gift, closer, tags) in ITEMS:
        check(slug, title, tags, problems)
        parts = [opener, "", f"{emo} {head}", mood, "", "✨ WHY YOU'LL LOVE IT"]
        parts += [f"• {a}: {b}" for a, b in love]
        parts += ["", f"{emo} PERFECT FOR YOUR SPACE", where, "Ideal for:"]
        parts += [f"• {x}" for x in ideal]
        parts += ["", "🎁 A THOUGHTFUL GIFT IDEA", gift, ""]
        parts += [CANVAS_SIZES if kind == "canvas" else PILLOW_SIZES, ""]
        parts += ["💖 MAKE IT YOURS", closer, ""]
        parts += [CANVAS_GOOD if kind == "canvas" else PILLOW_GOOD, "", THANKS]
        out[slug] = {"kind": kind, "title": title, "desc": "\n".join(parts), "tags": tags}
    for slug, it in BLANKETS.items():
        check(slug, it["title"], it["tags"], problems)
        e, head, mood = it["mood"]
        parts = [it["opener"], "", f"{e} {head}", mood, "", "✨ WHY YOU'LL LOVE IT"]
        parts += [f"• {a}: {b}" for a, b in it["love"]]
        parts += ["", f"{e} PERFECT FOR YOUR SPACE", it["where"], "Ideal for:"]
        parts += [f"• {x}" for x in it["ideal"]]
        parts += ["", "🎁 A THOUGHTFUL GIFT IDEA", it["gift"], "", BLANKET_SIZES, "", "💖 MAKE IT YOURS", it["closer"], "", BLANKET_GOOD, "", THANKS]
        out[slug] = {"kind": "blanket", "title": it["title"], "desc": "\n".join(parts), "tags": it["tags"]}
    return out, problems


if __name__ == "__main__":
    out, problems = build()
    json.dump(out, open(f"{REPO}/listings/batch9.json", "w"), ensure_ascii=False, indent=1)
    print(len(out), "items", [len(v["title"]) for v in out.values()])
    for p in problems:
        print("PROBLEM", p)

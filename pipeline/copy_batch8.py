"""Copy for batch8 (5 Dec 2026): 6 canvases, 6 pillows, 6 blankets -> listings/batch4.json"""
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
    ("cat-window-snowfall", "canvas",
     "Orange Cat in Snowy Window Canvas Wall Art, Cozy Winter Village Oil Painting, Kitty Lover Gift, Christmas Decor",
     "A fluffy orange tabby cat sits on a cozy windowsill by candlelight, watching snow fall over a quiet village at blue hour.",
     ("🐈", "A COZY SNOWY EVENING", "Warm candle glow inside, soft winter blue outside. Calm, cozy and full of charm."),
     [("Orange Tabby", "a sweet, fluffy friend"), ("Falling Snow", "a peaceful village scene"), ("Candle Glow", "warm, inviting light"), ("Oil Brushwork", "rich, textured strokes")],
     "Lovely above a reading chair, sofa, bed or desk, and perfect for winter and the holidays.",
     ["Living rooms", "Bedrooms", "Reading nooks", "Home offices", "Cabins", "Christmas decor"],
     "A heartwarming gift for cat moms, cat dads and anyone who loves cozy winter nights. Great for Christmas and birthdays.",
     "Home is wherever the cat is warm.",
     ["cat wall art", "cat painting", "cat lover gift", "orange cat art", "winter wall art", "cozy cat decor",
      "christmas cat art", "cat canvas print", "snowy village art", "oil painting print", "gift for cat mom", "reading nook art", "window cat art"]),
    ("dog-fireplace-cozy", "canvas",
     "Golden Retriever by the Fireplace Canvas Wall Art, Cozy Cabin Christmas Oil Painting, Dog Lover Gift, Rustic Decor",
     "A golden retriever sleeps on a plaid rug in front of a glowing stone fireplace, with pine garland and candles on the mantel.",
     ("🔥", "A WARM NIGHT IN", "Fire glow, golden fur and deep pine green. Cozy, peaceful and full of love."),
     [("Golden Retriever", "a sweet, sleepy friend"), ("Stone Fireplace", "warm, glowing light"), ("Pine Garland", "a festive cabin touch"), ("Oil Brushwork", "rich, textured strokes")],
     "Perfect above a sofa, fireplace, bed or in a cabin, lodge or family room.",
     ["Living rooms", "Family rooms", "Cabins", "Bedrooms", "Home offices", "Christmas decor"],
     "A heartfelt gift for dog moms, dog dads and golden retriever lovers. Great for Christmas, birthdays and housewarmings.",
     "Nothing beats a warm fire and a good dog.",
     ["dog wall art", "golden retriever art", "dog lover gift", "dog painting", "cabin wall art", "fireplace painting",
      "christmas dog art", "dog canvas print", "cozy wall decor", "oil painting print", "gift for dog mom", "rustic decor", "family room art"]),
    ("northern-lights-cabin", "canvas",
     "Northern Lights Cabin Canvas Wall Art, Aurora Borealis Winter Night Oil Painting, Lodge Decor, Nature Lover Gift",
     "A small log cabin glows beside a frozen lake in a snowy forest while green and violet northern lights swirl across the stars.",
     ("🌌", "MAGIC IN THE NIGHT SKY", "Glowing green, deep violet and snowy blue. Peaceful, magical and cozy."),
     [("Northern Lights", "a glowing aurora sky"), ("Log Cabin", "warm lit windows"), ("Frozen Lake", "soft reflections"), ("Oil Brushwork", "rich, textured strokes")],
     "Striking above a sofa, bed or desk, in a cabin, lodge, bedroom or office.",
     ["Living rooms", "Bedrooms", "Cabins", "Lodges", "Home offices", "Winter decor"],
     "A memorable gift for travelers, nature lovers and dreamers. Great for Christmas, birthdays and housewarmings.",
     "Some nights are made for wonder.",
     ["northern lights art", "aurora wall art", "cabin wall art", "winter landscape", "lodge decor", "night sky painting",
      "nature lover gift", "snowy forest art", "canvas wall art", "oil painting print", "cozy cabin decor", "bedroom wall art", "christmas gift"]),
    ("moose-misty-lake", "canvas",
     "Moose at Misty Lake Canvas Wall Art, Wilderness Sunrise Oil Painting, Rustic Lodge Decor, Gift for Hunters and Him",
     "A majestic bull moose stands at the edge of a misty mountain lake at sunrise, surrounded by pine forest and golden fog.",
     ("🫎", "WILD AND PEACEFUL", "Golden fog, pine green and soft lake blue. Rugged, calm and timeless."),
     [("Bull Moose", "a majestic presence"), ("Misty Lake", "calm reflections"), ("Golden Sunrise", "soft morning light"), ("Oil Brushwork", "rich, textured strokes")],
     "Perfect above a fireplace, sofa or desk, in a cabin, lodge, man cave or office.",
     ["Living rooms", "Cabins", "Lodges", "Home offices", "Man caves", "Rustic decor"],
     "A great gift for him, hunters, hikers and outdoor lovers. Perfect for Christmas, Father's Day and birthdays.",
     "For every heart that belongs in the wild.",
     ["moose wall art", "moose painting", "lodge decor", "cabin wall art", "wilderness art", "gift for him",
      "rustic wall art", "lake painting", "hunting decor", "oil painting print", "man cave decor", "nature lover gift", "mountain lake art"]),
    ("santorini-blue-domes", "canvas",
     "Santorini Blue Domes Canvas Wall Art, Greek Island Sea View Oil Painting, Mediterranean Decor, Travel Lover Gift",
     "Whitewashed island houses with blue domes sit on a cliff above a deep blue sea, with pink bougainvillea spilling over the walls.",
     ("🌊", "SUNLIT ISLAND DAYS", "Bright white, deep sea blue and bougainvillea pink. Fresh, sunny and relaxing."),
     [("Blue Domes", "classic island charm"), ("Deep Blue Sea", "a calm sea view"), ("Bougainvillea", "bright pink blooms"), ("Oil Brushwork", "rich, textured strokes")],
     "Beautiful in a living room, bedroom, entryway, bathroom or office.",
     ["Living rooms", "Bedrooms", "Entryways", "Home offices", "Beach houses", "Mediterranean decor"],
     "A dreamy gift for travelers, honeymooners and Greece lovers. Great for birthdays, anniversaries and housewarmings.",
     "A little island sunshine for every day.",
     ["santorini wall art", "greece painting", "greek island art", "travel wall art", "mediterranean decor", "blue and white art",
      "sea view painting", "coastal wall art", "travel lover gift", "oil painting print", "honeymoon gift", "living room art", "canvas wall art"]),
    ("sheep-spring-meadow", "canvas",
     "Sheep and Lambs Canvas Wall Art, Spring Meadow Countryside Oil Painting, Farmhouse Decor, Gift for Farm Lovers",
     "A small flock of fluffy sheep and two lambs graze in a green spring meadow with buttercups, an old stone wall and rolling hills.",
     ("🐑", "A GENTLE SPRING MORNING", "Fresh greens, soft whites and buttercup yellow. Calm, sweet and pastoral."),
     [("Sheep and Lambs", "a sweet little flock"), ("Spring Meadow", "buttercups and green grass"), ("Stone Wall", "classic countryside charm"), ("Oil Brushwork", "rich, textured strokes")],
     "Lovely in a farmhouse kitchen, living room, entryway, bedroom or nursery.",
     ["Living rooms", "Farmhouse kitchens", "Entryways", "Bedrooms", "Nurseries", "Country decor"],
     "A charming gift for farm lovers, moms and anyone who loves the countryside. Great for Easter, Mother's Day and housewarmings.",
     "Slow mornings and green fields.",
     ["sheep wall art", "lamb painting", "farmhouse wall art", "sheep painting", "countryside art", "spring wall art",
      "farm animal art", "pastoral painting", "country decor", "oil painting print", "farm lover gift", "kitchen wall art", "nursery wall art"]),
    ("cat-poinsettia", "pillow",
     "Christmas Cat Throw Pillow, Painted Kitty with Poinsettias Cushion, Cozy Holiday Decor, Gift for Pet Lovers",
     "A sweet orange and white cat curls up among red poinsettias, holly and pine sprigs, painted on a soft cushion.",
     ("🎄", "A PURRFECT CHRISTMAS", "Warm orange fur, festive red and pine green on cream. Cozy, cheerful and sweet."),
     [("Sleepy Cat", "curled up and cozy"), ("Poinsettias", "festive red blooms"), ("Holly and Pine", "classic holiday touches"), ("Same Art Both Sides", "looks lovely from any angle")],
     "Perfect on the sofa, a reading chair, a bed or a window seat all season.",
     ["Living rooms", "Bedrooms", "Reading nooks", "Farmhouse homes", "Christmas decor", "Cat lovers homes"],
     "A cozy gift for cat moms, cat dads and holiday lovers. Great for Christmas, Secret Santa and stocking surprises.",
     "Merry Christmas from the cat.",
     ["christmas cat", "cat pillow", "christmas pillow", "cat lover gift", "holiday pillow", "poinsettia pillow",
      "cushion cover", "cozy christmas", "gift for cat mom", "sofa pillow", "secret santa gift", "festive decor", "cat decor"]),
    ("doodle-winter-scarf", "pillow",
     "Golden Doodle Throw Pillow, Painted Puppy in Red Scarf Cushion, Cozy Winter Decor, Gift for Dog Lovers",
     "A fluffy golden doodle wears a red knitted scarf among little snowflakes and pine sprigs, painted on a soft cushion.",
     ("🐕", "COZY WINTER PUP", "Golden fur, festive red and soft cream. Sweet, cozy and cheerful."),
     [("Golden Doodle", "a fluffy, happy pup"), ("Red Scarf", "a cozy winter touch"), ("Snowflakes", "soft seasonal details"), ("Same Art Both Sides", "looks lovely from any angle")],
     "Perfect on the sofa, a bed, a reading chair or a dog lover's favorite corner.",
     ["Living rooms", "Bedrooms", "Family rooms", "Cabins", "Winter decor", "Dog lovers homes"],
     "A sweet gift for doodle moms, dog dads and puppy lovers. Great for Christmas, birthdays and new puppy celebrations.",
     "Warm hearts and wagging tails.",
     ["golden doodle", "doodle pillow", "dog pillow", "dog lover gift", "winter pillow", "christmas dog",
      "cushion cover", "gift for dog mom", "doodle mom gift", "sofa pillow", "cozy decor", "puppy pillow", "dog decor"]),
    ("robin-holly", "pillow",
     "Robin on Holly Branch Throw Pillow, Painted Winter Bird Cushion, Vintage Christmas Decor, Birdwatcher Gift",
     "A plump little robin perches on a holly branch with bright red berries and soft falling snow, painted on a sage cushion.",
     ("🐦", "A WINTER SONG", "Robin orange, berry red and soft sage green. Classic, calm and festive."),
     [("Little Robin", "a cheerful winter friend"), ("Holly Berries", "bright festive red"), ("Soft Snow", "a quiet winter touch"), ("Same Art Both Sides", "looks lovely from any angle")],
     "Lovely on a sofa, armchair, bench or bed, through the whole winter season.",
     ["Living rooms", "Bedrooms", "Cottages", "Farmhouse homes", "Winter decor", "Christmas decor"],
     "A charming gift for bird lovers, gardeners and grandmothers. Great for Christmas and winter birthdays.",
     "A little song for the coldest days.",
     ["robin pillow", "bird pillow", "christmas pillow", "winter pillow", "bird lover gift", "holly pillow",
      "cushion cover", "vintage christmas", "cottage decor", "sofa pillow", "gift for grandma", "botanical pillow", "festive decor"]),
    ("gingerbread-cookies", "pillow",
     "Gingerbread Cookies Throw Pillow, Painted Christmas Treats Cushion, Cozy Holiday Kitchen Decor, Baker Gift",
     "Cheerful gingerbread hearts, stars, houses and little gingerbread men with white icing, peppermints and cinnamon sticks.",
     ("🍪", "SWEET HOLIDAY BAKING", "Warm gingerbread brown, candy red and soft cream. Cheerful, cozy and festive."),
     [("Gingerbread Cookies", "hearts, stars and houses"), ("White Icing", "sweet, playful details"), ("Peppermints", "a candy touch"), ("Same Art Both Sides", "looks lovely from any angle")],
     "Perfect on a kitchen bench, sofa, kids bed or reading chair during the holidays.",
     ["Living rooms", "Kitchens", "Kids rooms", "Family rooms", "Christmas decor", "Farmhouse homes"],
     "A fun gift for bakers, moms and holiday lovers. Great for Christmas, cookie exchanges and Secret Santa.",
     "Life is sweeter with cookies.",
     ["gingerbread pillow", "christmas pillow", "holiday pillow", "cookie pillow", "baker gift", "festive decor",
      "cushion cover", "christmas decor", "kitchen pillow", "sofa pillow", "secret santa gift", "cozy christmas", "gift for mom"]),
    ("bear-cub-wildflowers", "pillow",
     "Bear Cub with Wildflowers Throw Pillow, Painted Woodland Nursery Cushion, Kids Room Decor, Baby Shower Gift",
     "An adorable brown bear cub sits among daisies, wildflowers and little ferns, holding a tiny flower.",
     ("🧸", "LITTLE WOODLAND FRIEND", "Soft browns, sage greens and gentle flower colors on cream. Sweet and calming."),
     [("Bear Cub", "a gentle little friend"), ("Wildflowers", "daisies and ferns"), ("Soft Palette", "calm nursery colors"), ("Same Art Both Sides", "looks lovely from any angle")],
     "Perfect in a nursery, kids room, reading nook or on a rocking chair.",
     ["Nurseries", "Kids rooms", "Bedrooms", "Reading nooks", "Playrooms", "Woodland decor"],
     "A sweet gift for baby showers, new parents and grandkids. Great for birthdays and first Christmas.",
     "Little hearts grow among the flowers.",
     ["bear pillow", "nursery pillow", "woodland nursery", "baby shower gift", "kids room pillow", "bear cub decor",
      "cushion cover", "baby room decor", "new baby gift", "wildflower pillow", "forest animal", "gift for kids", "boho nursery"]),
    ("otters-holding-hands", "pillow",
     "Otters Holding Hands Throw Pillow, Painted Romantic Couple Cushion, Cute Anniversary Gift for Her or Him",
     "Two cute sea otters float on their backs holding hands in calm blue water, with little pink hearts and water lilies.",
     ("💕", "NEVER LET GO", "Soft blues, sweet pinks and gentle cream. Romantic, cute and calming."),
     [("Sea Otters", "holding hands forever"), ("Pink Hearts", "a sweet romantic touch"), ("Water Lilies", "soft floating flowers"), ("Same Art Both Sides", "looks lovely from any angle")],
     "Perfect on a shared bed, sofa or reading chair, or in a couple's first home.",
     ["Bedrooms", "Living rooms", "Dorm rooms", "Couples homes", "Reading nooks", "Coastal decor"],
     "A cute gift for your partner, best friend or newlyweds. Great for anniversaries, Valentine's Day and engagements.",
     "Hold my hand, always.",
     ["otter pillow", "couple gift", "anniversary gift", "valentines pillow", "romantic pillow", "gift for her",
      "cushion cover", "cute otter decor", "gift for him", "sofa pillow", "wedding gift", "love pillow", "girlfriend gift"]),
]

BLANKETS = {
    "cats-christmas-sweaters": dict(
        title="Christmas Cats Blanket in Cozy Sweaters, Velveteen Plush Throw, Holiday Sofa Decor, Gift for Cat Lovers",
        opener="Cats of every color in cozy red and green knitted sweaters, playing with yarn among holly and stars on a soft velveteen throw.",
        mood=("🐈", "MEOWY CHRISTMAS", "Festive red, pine green and soft cream. Cozy, playful and sweet."),
        love=[("Sweater Cats", "tabby, black, grey and calico"), ("Yarn Balls", "playful little details"), ("Holly and Stars", "a festive touch"), ("Velveteen Plush", "smooth, soft and warm")],
        where="Perfect for the sofa, a reading chair, the bed or holiday movie nights.",
        ideal=["Living rooms", "Bedrooms", "Family rooms", "Dorm rooms", "Christmas decor", "Cat lovers homes"],
        gift="A cozy gift for cat moms, cat dads and holiday lovers. Great for Christmas and Christmas Eve boxes.",
        closer="Snuggle up with your favorite cat.",
        tags=["cat blanket", "christmas blanket", "cat lover gift", "velveteen blanket", "holiday throw", "cozy throw", "christmas cat", "gift for cat mom", "plush blanket", "sofa blanket", "christmas eve box", "festive decor", "cat decor"]),
    "puppies-paws-bones": dict(
        title="Puppy Blanket with Paws and Bones, Velveteen Plush Throw, Kids Room Decor, Cute Gift for Dog Lovers",
        opener="Cute puppies of different breeds sit and play among little bones, paw prints and red balls on a pale blue velveteen throw.",
        mood=("🐶", "PUPPY PLAYTIME", "Pale blue, warm browns and cheerful red. Fun, sweet and cozy."),
        love=[("Puppies", "beagle, pug, dachshund and more"), ("Bones and Balls", "playful little details"), ("Paw Prints", "a sweet touch"), ("Velveteen Plush", "smooth, soft and warm")],
        where="Perfect for a kids bed, the sofa, the dog's favorite spot or a dorm room.",
        ideal=["Kids rooms", "Living rooms", "Bedrooms", "Dorm rooms", "Playrooms", "Dog lovers homes"],
        gift="A fun gift for kids, dog moms and puppy lovers. Great for birthdays, Christmas and new puppy celebrations.",
        closer="All you need is love and a puppy.",
        tags=["puppy blanket", "dog blanket", "dog lover gift", "velveteen blanket", "kids blanket", "cozy throw", "gift for dog mom", "puppy lover gift", "plush blanket", "sofa blanket", "kids room decor", "paw print throw", "dog decor"]),
    "scandi-gnomes-christmas": dict(
        title="Christmas Gnome Blanket, Scandinavian Velveteen Plush Throw, Nordic Holiday Sofa Decor, Cozy Gift for Mom",
        opener="Nordic Christmas gnomes with long beards and tall hats carry little gifts and lanterns among pine trees, mushrooms and snowflakes.",
        mood=("🎅", "NORDIC HOLIDAY CHARM", "Folk red, soft grey, pine green and cream. Whimsical, cozy and festive."),
        love=[("Christmas Gnomes", "with gifts and lanterns"), ("Pine Trees", "a snowy forest touch"), ("Snowflakes", "soft winter details"), ("Velveteen Plush", "smooth, soft and warm")],
        where="Perfect for the sofa, an armchair, a guest bed or holiday movie nights.",
        ideal=["Living rooms", "Bedrooms", "Family rooms", "Cabins", "Christmas decor", "Scandinavian decor"],
        gift="A cozy gift for moms, grandmas and holiday lovers. Great for Christmas and Christmas Eve boxes.",
        closer="Hygge all season long.",
        tags=["gnome blanket", "christmas blanket", "scandinavian decor", "velveteen blanket", "holiday throw", "nordic christmas", "cozy throw", "gift for mom", "plush blanket", "hygge decor", "christmas eve box", "sofa blanket", "festive decor"]),
    "bunnies-carrots-garden": dict(
        title="Bunny Blanket with Carrots and Daisies, Velveteen Plush Throw, Easter Nursery Decor, Baby Shower Gift",
        opener="Cute brown and white bunnies hop among carrots, daisies and tulips on a fresh mint green velveteen throw.",
        mood=("🐰", "HOPPY SPRING DAYS", "Mint green, carrot orange and soft whites. Fresh, sweet and cheerful."),
        love=[("Bunnies", "sitting and hopping"), ("Carrots", "with leafy green tops"), ("Spring Flowers", "daisies and tulips"), ("Velveteen Plush", "smooth, soft and warm")],
        where="Perfect for a nursery chair, kids bed, playroom or Easter on the sofa.",
        ideal=["Nurseries", "Kids rooms", "Bedrooms", "Playrooms", "Living rooms", "Spring decor"],
        gift="A sweet gift for baby showers, Easter baskets and little bunny lovers. Great for birthdays too.",
        closer="Some bunny loves you.",
        tags=["bunny blanket", "easter blanket", "baby shower gift", "velveteen blanket", "nursery blanket", "kids blanket", "spring decor", "easter basket gift", "plush blanket", "cozy throw", "rabbit blanket", "new baby gift", "gift for kids"]),
    "sloths-jungle-leaves": dict(
        title="Sloth Blanket with Jungle Leaves, Boho Velveteen Plush Throw, Kids Room Decor, Cute Gift for Animal Lovers",
        opener="Cute smiling sloths hang from little branches among monstera leaves, palm leaves and hibiscus on a warm sand velveteen throw.",
        mood=("🦥", "TAKE IT SLOW", "Sage, olive, terracotta and sand. Calm, boho and relaxing."),
        love=[("Smiling Sloths", "hanging out and relaxing"), ("Jungle Leaves", "monstera and palm"), ("Hibiscus", "tiny tropical blooms"), ("Velveteen Plush", "smooth, soft and warm")],
        where="Perfect for lazy weekends on the sofa, a kids bed, a dorm room or a reading nook.",
        ideal=["Living rooms", "Kids rooms", "Dorm rooms", "Bedrooms", "Nurseries", "Boho decor"],
        gift="A fun gift for sloth lovers, teens, kids and anyone who loves to relax. Great for birthdays and Christmas.",
        closer="Slow down and get cozy.",
        tags=["sloth blanket", "sloth lover gift", "boho blanket", "velveteen blanket", "jungle decor", "kids blanket", "cozy throw", "teen gift", "plush blanket", "monstera decor", "dorm blanket", "sofa blanket", "cute animal throw"]),
    "bears-camping-forest": dict(
        title="Camping Bears Blanket, Forest Adventure Velveteen Plush Throw, Cabin Kids Room Decor, Gift for Campers",
        opener="Cute brown bears go camping with tents, campfires and canoes among pine trees, mountains and little stars.",
        mood=("🏕️", "ADVENTURE AWAITS", "Forest green, rust, brown and navy on cream. Cozy, fun and outdoorsy."),
        love=[("Camping Bears", "tents, canoes and campfires"), ("Pine Forest", "trees and mountains"), ("Little Stars", "a starry night touch"), ("Velveteen Plush", "smooth, soft and warm")],
        where="Perfect for a kids bed, cabin sofa, camper van, nursery or reading nook.",
        ideal=["Kids rooms", "Nurseries", "Cabins", "Living rooms", "Camper vans", "Woodland decor"],
        gift="A cozy gift for little adventurers, campers and outdoor families. Great for birthdays, baby showers and Christmas.",
        closer="Every day is an adventure.",
        tags=["bear blanket", "camping blanket", "woodland nursery", "velveteen blanket", "kids blanket", "cabin decor", "camper gift", "adventure decor", "plush blanket", "cozy throw", "baby shower gift", "forest animal", "outdoor lover gift"]),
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
    json.dump(out, open(f"{REPO}/listings/batch8.json", "w"), ensure_ascii=False, indent=1)
    print(len(out), "items", [len(v["title"]) for v in out.values()])
    for p in problems:
        print("PROBLEM", p)

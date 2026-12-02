"""Copy for batch5 (2 Dec 2026, second set): 6 canvases, 6 pillows, 6 blankets -> listings/batch4.json"""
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
    ("coastal-cottage-hydrangeas", "canvas",
     "Seaside Cottage with Blue Hydrangeas Canvas Wall Art, Coastal Oil Painting, Beach House Decor for Living Room",
     "A white seaside cottage with a blue door hides behind big blue and lavender hydrangeas, with dune grass and the calm sea just beyond.",
     ("🌊", "A SUMMER MORNING BY THE SEA", "Fresh blues, soft lavender and crisp white in bright morning light. Calm, airy and full of coastal charm."),
     [("Seaside Cottage", "a sweet white home with a blue door"), ("Blue Hydrangeas", "lush, painterly blooms"), ("Ocean View", "a calm glimpse of the sea"), ("Oil Brushwork", "rich, textured strokes")],
     "Lovely above a sofa, bed or console, in a hallway, sunroom or beach house.",
     ["Living rooms", "Bedrooms", "Beach houses", "Hallways", "Sunrooms", "Coastal decor"],
     "A lovely gift for beach lovers, gardeners and new homeowners. Great for housewarmings, Mother's Day and birthdays.",
     "Bring the calm of the coast home.",
     ["coastal wall art", "hydrangea painting", "beach house decor", "seaside cottage art", "coastal canvas print", "blue wall art",
      "ocean wall art", "cottage wall art", "living room art", "oil painting print", "nautical decor", "summer landscape", "housewarming gift"]),
    ("amalfi-lemon-terrace", "canvas",
     "Amalfi Coast Lemon Tree Terrace Canvas Wall Art, Italian Seaside Oil Painting, Mediterranean Kitchen Decor",
     "A lemon tree heavy with fruit shades a sunny cliffside terrace above pastel houses and the turquoise Mediterranean sea.",
     ("🍋", "LA DOLCE VITA ON YOUR WALL", "Sunny lemon yellow, terracotta and turquoise sea. Bright, warm and full of Italian summer."),
     [("Lemon Tree", "bright fruit and glossy leaves"), ("Pastel Village", "colorful cliffside houses"), ("Turquoise Sea", "a fresh pop of color"), ("Oil Brushwork", "rich, sunny texture")],
     "Perfect in a kitchen, dining room, living room or a sunny hallway.",
     ["Kitchens", "Dining rooms", "Living rooms", "Mediterranean homes", "Hallways", "Summer decor"],
     "A cheerful gift for travelers, Italy lovers and foodies. Lovely for housewarmings, birthdays and anniversaries.",
     "A little Italian sunshine for every day.",
     ["amalfi coast art", "italy wall art", "lemon tree painting", "mediterranean art", "italian landscape", "kitchen wall art",
      "lemon wall decor", "travel wall art", "positano art", "oil painting print", "dining room art", "coastal wall art", "europe travel gift"]),
    ("red-barn-winter-snow", "canvas",
     "Red Barn in the Snow Canvas Wall Art, Winter Farm Oil Painting, Christmas Farmhouse Decor for Living Room",
     "An old red barn with a wreath on the door glows warm at sunset on a quiet snowy farm.",
     ("❄️", "A COUNTRY CHRISTMAS EVENING", "Barn red, soft pink sky and fresh white snow. Peaceful, nostalgic and cozy."),
     [("Red Barn", "classic country charm"), ("Holiday Wreath", "a festive little touch"), ("Falling Snow", "soft and quiet"), ("Oil Brushwork", "rich, cozy texture")],
     "Beautiful above a fireplace, sofa or dining table, in a farmhouse, cabin or entryway.",
     ["Living rooms", "Farmhouse homes", "Cabins", "Entryways", "Dining rooms", "Christmas decor"],
     "A warm gift for farm families, grandparents and country lovers. Perfect for Christmas, housewarmings and birthdays.",
     "Bring home the magic of a snowy country evening.",
     ["red barn art", "winter wall art", "christmas wall art", "farmhouse wall art", "snowy farm painting", "barn canvas print",
      "country wall decor", "holiday decor", "winter landscape", "oil painting print", "rustic wall art", "cabin decor", "christmas gift"]),
    ("owl-snowy-moonlit-forest", "canvas",
     "Snowy Owl Under the Full Moon Canvas Wall Art, Winter Forest Oil Painting, Bird Lover Gift for Cabin Decor",
     "A snowy owl rests on a snowy pine branch in a quiet winter forest, glowing in the light of a big full moon.",
     ("🦉", "A QUIET WINTER NIGHT", "Deep blue, silver and soft cream highlights. Calm, mysterious and beautifully peaceful."),
     [("Snowy Owl", "a wise, graceful focal point"), ("Full Moon", "a soft glowing backdrop"), ("Snowy Pines", "fresh winter forest"), ("Oil Brushwork", "rich, textured strokes")],
     "Striking above a bed, sofa or desk, in a cabin, reading nook or office.",
     ["Bedrooms", "Living rooms", "Cabins", "Home offices", "Reading nooks", "Winter decor"],
     "A thoughtful gift for bird watchers, owl lovers and nature fans. Great for Christmas, birthdays and retirements.",
     "Let a little moonlight in.",
     ["owl wall art", "snowy owl painting", "winter wall art", "bird lover gift", "owl canvas print", "moon wall art",
      "forest wall art", "cabin decor", "night sky art", "oil painting print", "bedroom wall art", "blue wall art", "nature canvas"]),
    ("tuscan-vineyard-sunset", "canvas",
     "Tuscan Vineyard at Sunset Canvas Wall Art, Cypress Trees Landscape Oil Painting, Italian Country Dining Decor",
     "Rows of grapevines roll toward a stone villa along a cypress lined road under a glowing Tuscan sunset.",
     ("🍇", "GOLDEN HOUR IN TUSCANY", "Warm gold, peach and lilac sky over soft greens. Romantic, calm and timeless."),
     [("Vineyard Rows", "lines that lead the eye"), ("Cypress Trees", "a classic Tuscan touch"), ("Stone Villa", "rustic Italian charm"), ("Sunset Sky", "peach and lilac glow")],
     "Perfect in a dining room, kitchen, living room, office or wine corner.",
     ["Dining rooms", "Kitchens", "Living rooms", "Home offices", "Wine bars", "Tuscan decor"],
     "A lovely gift for wine lovers, travelers and Italy fans. Great for anniversaries, housewarmings and retirements.",
     "Pour a glass and enjoy the view.",
     ["tuscany wall art", "vineyard painting", "italian landscape", "wine wall art", "cypress tree art", "tuscan decor",
      "dining room art", "sunset landscape", "travel wall art", "oil painting print", "wine lover gift", "country wall decor", "italy canvas"]),
    ("cappadocia-balloons-sunrise", "canvas",
     "Cappadocia Hot Air Balloons at Sunrise Canvas Wall Art, Turkey Landscape Oil Painting, Travel Gift for Adventurers",
     "Colorful hot air balloons float over the misty fairy chimney valleys of Cappadocia as the sun rises.",
     ("🎈", "A SUNRISE ABOVE THE VALLEYS", "Soft pink and gold sky with bright balloon colors. Dreamy, joyful and full of wonder."),
     [("Hot Air Balloons", "a sky full of color"), ("Fairy Chimneys", "magical rock valleys"), ("Sunrise Glow", "soft pink and gold light"), ("Oil Brushwork", "rich, dreamy texture")],
     "Lovely above a sofa, bed or desk, in an office, kids room or travel themed gallery wall.",
     ["Living rooms", "Bedrooms", "Home offices", "Kids rooms", "Gallery walls", "Travel decor"],
     "A dreamy gift for travelers, adventurers and anyone with a bucket list. Great for birthdays, honeymoons and anniversaries.",
     "Keep dreaming of the next adventure.",
     ["cappadocia art", "hot air balloon art", "turkey wall art", "travel wall art", "balloon painting", "sunrise landscape",
      "adventure gift", "bucket list gift", "colorful wall art", "oil painting print", "living room art", "travel lover gift", "dreamy wall art"]),
    ("red-truck-christmas-tree", "pillow",
     "Vintage Red Truck Christmas Throw Pillow, Painted Farmhouse Holiday Cushion, Snowy Evergreen Tree Sofa Decor",
     "A cute vintage red truck carries a little decorated Christmas tree through the snow, painted on a soft cushion.",
     ("🎄", "BRINGING HOME THE TREE", "Classic red, pine green and warm cream with soft snowflakes. Nostalgic, cozy and festive."),
     [("Red Truck", "a classic farmhouse favorite"), ("Christmas Tree", "trimmed and ready"), ("Soft Snowfall", "a cozy winter touch"), ("Same Art Both Sides", "looks lovely from any angle")],
     "Perfect on the sofa, an armchair, a bench or a guest bed all season long.",
     ["Living rooms", "Farmhouse homes", "Bedrooms", "Porches", "Cabins", "Christmas decor"],
     "A festive gift for hosts, neighbors, teachers and grandparents. Great for Christmas, Secret Santa and housewarmings.",
     "Let the holidays roll in.",
     ["red truck pillow", "christmas pillow", "holiday decor", "farmhouse christmas", "vintage truck decor", "christmas tree art",
      "cushion cover", "winter pillow", "christmas gift", "sofa pillow", "hostess gift", "rustic christmas", "secret santa gift"]),
    ("dachshund-winter-sweater", "pillow",
     "Dachshund in a Winter Sweater Throw Pillow, Painted Wiener Dog Cushion, Christmas Gift for Doxie Moms",
     "A sweet brown dachshund in a cozy knitted sweater sits among pine sprigs and red berries, painted on a soft cushion.",
     ("🐾", "SWEATER WEATHER, DOXIE STYLE", "Warm brown, cozy red and soft winter blue. Sweet, funny and full of charm."),
     [("Dachshund", "a lovable little hound"), ("Knit Sweater", "red and cream winter cozy"), ("Pine and Berries", "a festive touch"), ("Same Art Both Sides", "looks lovely from any angle")],
     "Perfect on the sofa, bed or the dog's favorite reading chair.",
     ["Living rooms", "Bedrooms", "Reading nooks", "Farmhouse homes", "Winter decor", "Dog lovers' homes"],
     "The perfect gift for a doxie mom, dog lover or new puppy family. Great for Christmas, birthdays and Mother's Day.",
     "Long dogs, warm hugs.",
     ["dachshund pillow", "dachshund gift", "wiener dog decor", "dog mom gift", "dog lover gift", "christmas pillow",
      "doxie gift", "winter pillow", "cushion cover", "pet lover gift", "sofa pillow", "gift for her", "cozy home decor"]),
    ("blue-hydrangea-bouquet", "pillow",
     "Blue Hydrangea Bouquet Throw Pillow, Painted Floral Coastal Cushion, Cottage Garden Decor, Flower Lover Gift",
     "A lush bouquet of blue and lavender hydrangeas with white roses and eucalyptus, painted on a soft cushion.",
     ("💙", "FRESH FLOWERS ALL YEAR", "Soft blue, lavender, white and sage on cream. Elegant, calm and fresh."),
     [("Blue Hydrangeas", "full, painterly blooms"), ("White Roses", "a soft romantic touch"), ("Eucalyptus", "fresh sage greens"), ("Same Art Both Sides", "looks lovely from any angle")],
     "Perfect on a sofa, bed, window seat or sunroom chair.",
     ["Living rooms", "Bedrooms", "Sunrooms", "Beach houses", "Cottage decor", "Coastal decor"],
     "A lovely gift for gardeners, moms and grandmas. Great for Mother's Day, birthdays and housewarmings.",
     "Flowers that never need watering.",
     ["hydrangea pillow", "floral throw pillow", "blue pillow", "coastal pillow", "cottage decor", "flower pillow",
      "gift for mom", "garden lover gift", "cushion cover", "spring pillow", "sofa pillow", "grandma gift", "floral home decor"]),
    ("hedgehog-mushroom-leaves", "pillow",
     "Hedgehog with Mushrooms and Autumn Leaves Throw Pillow, Cottagecore Woodland Cushion, Cute Nature Lover Gift",
     "A cute little hedgehog sits among autumn leaves, acorns, ferns and tiny mushrooms, painted on a soft cushion.",
     ("🦔", "A COZY WOODLAND CORNER", "Rust, ochre, moss green and warm cream. Sweet, earthy and full of fairytale charm."),
     [("Little Hedgehog", "a sweet woodland friend"), ("Autumn Leaves", "warm rust and gold"), ("Mushrooms and Acorns", "cozy forest details"), ("Same Art Both Sides", "looks lovely from any angle")],
     "Perfect on a reading chair, bed, sofa or kids room bench.",
     ["Reading nooks", "Bedrooms", "Kids rooms", "Living rooms", "Cottagecore decor", "Autumn decor"],
     "A fun gift for hedgehog fans, nature lovers and cottagecore friends. Great for birthdays and Christmas.",
     "Small, prickly and perfectly cozy.",
     ["hedgehog pillow", "hedgehog gift", "cottagecore pillow", "woodland pillow", "mushroom pillow", "autumn pillow",
      "fall decor", "nature lover gift", "cushion cover", "cute animal pillow", "kids room pillow", "forest decor", "sofa pillow"]),
    ("monarch-butterflies-milkweed", "pillow",
     "Monarch Butterflies Throw Pillow, Painted Milkweed and Coneflower Cushion, Garden Decor, Butterfly Lover Gift",
     "Three orange monarch butterflies flutter over pink milkweed and purple coneflowers, painted on a soft cushion.",
     ("🦋", "A GARDEN IN FULL FLIGHT", "Bright orange wings, pink and purple blooms on soft sky blue. Joyful, fresh and full of summer."),
     [("Monarch Butterflies", "bright orange wings"), ("Milkweed Blossoms", "a butterfly favorite"), ("Coneflowers", "pops of purple"), ("Same Art Both Sides", "looks lovely from any angle")],
     "Perfect on a porch swing, sofa, sunroom chair or garden bench.",
     ["Living rooms", "Porches", "Sunrooms", "Bedrooms", "Garden decor", "Summer decor"],
     "A meaningful gift for gardeners, butterfly lovers and anyone remembering a loved one. Lovely for Mother's Day and birthdays.",
     "Spread your wings at home.",
     ["butterfly pillow", "monarch butterfly", "garden pillow", "butterfly gift", "floral throw pillow", "summer pillow",
      "porch decor", "gift for gardener", "cushion cover", "memorial gift", "nature lover gift", "sofa pillow", "gift for mom"]),
    ("hot-cocoa-winter-mug", "pillow",
     "Hot Cocoa Mug Throw Pillow, Painted Marshmallow and Gingerbread Cushion, Cozy Winter Holiday Sofa Decor",
     "A red mug of hot cocoa with whipped cream, marshmallows, gingerbread cookies and a candy cane, painted on a soft cushion.",
     ("☕", "COZY SEASON IS HERE", "Warm red, cocoa brown and cream with little snowflakes. Sweet, cheerful and oh so cozy."),
     [("Hot Cocoa", "whipped cream and marshmallows"), ("Gingerbread", "sweet holiday treats"), ("Candy Cane", "a festive pop of red"), ("Same Art Both Sides", "looks lovely from any angle")],
     "Perfect on the sofa, a reading chair, a bed or a cozy kitchen bench.",
     ["Living rooms", "Bedrooms", "Reading nooks", "Kitchens", "Winter decor", "Christmas decor"],
     "A sweet gift for cocoa lovers, teachers, coworkers and friends. Great for Christmas, Secret Santa and winter birthdays.",
     "Sip, snuggle, repeat.",
     ["hot cocoa pillow", "christmas pillow", "winter pillow", "holiday decor", "cozy pillow", "gingerbread decor",
      "cushion cover", "teacher gift", "secret santa gift", "sofa pillow", "christmas gift", "hot chocolate gift", "cozy home decor"]),
]

BLANKETS = {
    "vintage-christmas-trees": dict(
        title="Vintage Christmas Tree Blanket with Cardinals, Velveteen Plush Throw, Holiday Sofa Decor, Cozy Family Gift",
        opener="Little decorated Christmas trees, red cardinals, pinecones and berries on a soft velveteen throw.",
        mood=("🎄", "THE COZIEST HOLIDAY THROW", "Christmas red, pine green and soft gold on warm cream. Nostalgic, festive and cozy."),
        love=[("Christmas Trees", "little trees trimmed and bright"), ("Red Cardinals", "a classic winter touch"), ("Pinecones and Berries", "rustic holiday details"), ("Velveteen Plush", "smooth, soft and warm")],
        where="Drape it on the sofa, over a guest bed or keep it by the fireplace for movie nights.",
        ideal=["Living rooms", "Bedrooms", "Farmhouse homes", "Cabins", "Guest rooms", "Christmas decor"],
        gift="A cozy gift for the whole family, grandparents and hosts. Perfect for Christmas Eve boxes and Secret Santa.",
        closer="Snuggle up, it's the most wonderful time of the year.",
        tags=["christmas blanket", "holiday blanket", "christmas gift", "velveteen blanket", "christmas tree decor", "cardinal blanket", "cozy throw", "plush blanket", "christmas eve box", "farmhouse blanket", "winter blanket", "family gift", "holiday decor"]),
    "foxes-autumn-forest": dict(
        title="Fox Blanket with Autumn Leaves, Velveteen Plush Throw, Woodland Cottagecore Sofa Decor, Cute Gift for Nature Lovers",
        opener="Cute red foxes sit, trot and nap among oak leaves, acorns, ferns and tiny mushrooms on this soft velveteen throw.",
        mood=("🦊", "A COZY WALK IN THE WOODS", "Rust orange, ochre and moss green on warm cream. Playful, earthy and full of woodland charm."),
        love=[("Red Foxes", "many sweet poses"), ("Oak Leaves and Acorns", "warm autumn colors"), ("Ferns and Mushrooms", "lush forest details"), ("Velveteen Plush", "smooth, soft and warm")],
        where="Throw it over a sofa, bed, reading chair or dorm couch.",
        ideal=["Living rooms", "Bedrooms", "Kids rooms", "Dorm rooms", "Cottagecore decor", "Autumn decor"],
        gift="A cute gift for fox lovers, teens and nature fans. Great for birthdays, Christmas and graduations.",
        closer="Curl up like a sleepy little fox.",
        tags=["fox blanket", "fox lover gift", "woodland blanket", "velveteen blanket", "autumn blanket", "cottagecore blanket", "fall decor", "cute blanket", "cozy throw", "plush blanket", "forest decor", "kids room blanket", "gift for teen"]),
    "lemons-mediterranean-tiles": dict(
        title="Lemon Blanket with Blue Tiles, Velveteen Plush Throw, Mediterranean Summer Decor, Bright Citrus Gift for Her",
        opener="Juicy lemons, blossoms and little blue Mediterranean tile rosettes on a soft velveteen throw.",
        mood=("🍋", "A MEDITERRANEAN SUMMER DAY", "Lemon yellow, leaf green and cobalt blue on warm cream. Fresh, bright and sunny."),
        love=[("Fresh Lemons", "whole fruit, halves and leaves"), ("Lemon Blossoms", "soft white petals"), ("Blue Tile Rosettes", "a classic Mediterranean touch"), ("Velveteen Plush", "smooth, soft and warm")],
        where="Perfect on a sofa, a patio chair, a bed or a sunny reading corner.",
        ideal=["Living rooms", "Bedrooms", "Sunrooms", "Patios", "Mediterranean homes", "Summer decor"],
        gift="A bright gift for travelers, citrus lovers and anyone who needs some sunshine. Lovely for birthdays and housewarmings.",
        closer="When life gives you lemons, get cozy.",
        tags=["lemon blanket", "citrus blanket", "mediterranean decor", "velveteen blanket", "blue tile pattern", "summer blanket", "yellow throw", "lemon decor", "cozy throw", "plush blanket", "gift for her", "italian decor", "housewarming gift"]),
    "butterflies-wildflowers": dict(
        title="Butterfly Blanket with Wildflowers, Velveteen Plush Throw, Colorful Garden Bedroom Decor, Gift for Her",
        opener="Monarchs, blue morphos and yellow swallowtails flutter among daisies, poppies, cornflowers and lavender on a soft velveteen throw.",
        mood=("🦋", "A GARDEN FULL OF WINGS", "Bright orange, blue and yellow wings with soft wildflower colors on cream. Joyful, fresh and pretty."),
        love=[("Butterflies", "three colorful kinds"), ("Wildflowers", "daisies, poppies and lavender"), ("Bright Palette", "cheerful and soft"), ("Velveteen Plush", "smooth, soft and warm")],
        where="Lovely on the bed, a reading chair, a dorm sofa or a girls room.",
        ideal=["Bedrooms", "Girls rooms", "Dorm rooms", "Living rooms", "Garden decor", "Spring decor"],
        gift="A sweet gift for butterfly lovers, daughters, moms and gardeners. Great for birthdays, Mother's Day and Easter.",
        closer="Wrap yourself in a garden.",
        tags=["butterfly blanket", "butterfly gift", "floral blanket", "velveteen blanket", "wildflower blanket", "garden decor", "gift for her", "girls room decor", "cozy throw", "plush blanket", "spring blanket", "gift for daughter", "colorful blanket"]),
    "celestial-moon-stars": dict(
        title="Celestial Moon and Stars Blanket, Navy Velveteen Plush Throw, Boho Night Sky Bedroom Decor, Mystical Gift",
        opener="Golden crescent moons, little suns, sparkling stars and constellations on a deep navy velveteen throw.",
        mood=("🌙", "A COZY NIGHT SKY", "Warm gold, cream and soft peach on deep navy. Dreamy, magical and calming."),
        love=[("Crescent Moons", "soft golden glow"), ("Stars and Suns", "sparkles in every size"), ("Constellations", "a dreamy dotted touch"), ("Velveteen Plush", "smooth, soft and warm")],
        where="Perfect on the bed, a meditation corner, a dorm room or a reading chair.",
        ideal=["Bedrooms", "Dorm rooms", "Teen rooms", "Living rooms", "Boho decor", "Celestial decor"],
        gift="A dreamy gift for stargazers, teens and anyone who loves the moon. Great for birthdays and Christmas.",
        closer="Sleep under the stars every night.",
        tags=["celestial blanket", "moon blanket", "star blanket", "velveteen blanket", "boho blanket", "night sky decor", "navy blanket", "mystical gift", "cozy throw", "plush blanket", "dorm blanket", "gift for teen", "astrology gift"]),
    "penguins-snowflakes": dict(
        title="Penguin Blanket with Snowflakes, Velveteen Plush Throw, Cute Winter Kids Room Decor, Cozy Christmas Gift",
        opener="Cute penguins in little red scarves and hats waddle among snowflakes and snowy pines on a soft ice blue velveteen throw.",
        mood=("🐧", "SNOW DAY SNUGGLES", "Ice blue, crisp white, black and cheerful red. Cute, wintry and cozy."),
        love=[("Cute Penguins", "many funny poses"), ("Red Scarves and Hats", "a cozy festive touch"), ("Snowflakes and Pines", "a fresh winter scene"), ("Velveteen Plush", "smooth, soft and warm")],
        where="Perfect for the sofa, a kids bed, a dorm room or winter movie nights.",
        ideal=["Kids rooms", "Bedrooms", "Living rooms", "Dorm rooms", "Winter decor", "Christmas decor"],
        gift="A cute gift for kids, teens and penguin lovers. Great for Christmas, Christmas Eve boxes and winter birthdays.",
        closer="Chill out and get cozy.",
        tags=["penguin blanket", "penguin gift", "winter blanket", "velveteen blanket", "christmas blanket", "kids blanket", "snowflake blanket", "cute blanket", "cozy throw", "plush blanket", "christmas eve box", "gift for kids", "blue blanket"]),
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
    json.dump(out, open(f"{REPO}/listings/batch5.json", "w"), ensure_ascii=False, indent=1)
    print(len(out), "items", [len(v["title"]) for v in out.values()])
    for p in problems:
        print("PROBLEM", p)

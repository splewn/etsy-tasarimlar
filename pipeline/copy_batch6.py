"""Copy for batch6 (3 Dec 2026): 6 canvases, 6 pillows, 6 blankets -> listings/batch4.json"""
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
    ("paris-cafe-rainy-street", "canvas",
     "Rainy Paris Cafe Street Canvas Wall Art, French Bistro Oil Painting, Romantic Evening Decor for Living Room",
     "A cozy little Parisian cafe glows under a red awning on a rainy evening, its golden light reflecting on wet cobblestones.",
     ("☔", "AN EVENING IN PARIS", "Warm gold, deep red and soft rainy blues. Romantic, cozy and full of city charm."),
     [("Street Cafe", "bistro tables and a red awning"), ("Rainy Reflections", "glowing wet cobblestones"), ("Warm Windows", "a cozy golden glow"), ("Oil Brushwork", "rich, textured strokes")],
     "Lovely above a sofa, dining table, bar cart or in a hallway or reading corner.",
     ["Living rooms", "Dining rooms", "Home offices", "Hallways", "Coffee corners", "French decor"],
     "A romantic gift for Paris lovers, travelers and coffee fans. Great for anniversaries, Valentine's Day and birthdays.",
     "Bring a little Paris home.",
     ["paris wall art", "paris cafe painting", "rainy street art", "french decor", "city canvas print", "romantic wall art",
      "travel wall art", "europe wall art", "living room art", "oil painting print", "coffee shop decor", "paris lover gift", "evening cityscape"]),
    ("venice-canal-sunset", "canvas",
     "Venice Canal at Sunset Canvas Wall Art, Italian Gondola Oil Painting, Romantic Travel Decor for Living Room",
     "An empty gondola rests on a quiet Venice canal lined with pastel houses, flower balconies and a little stone bridge at sunset.",
     ("🌅", "GOLDEN HOUR IN VENICE", "Peach, rose gold and soft teal water reflections. Romantic, calm and timeless."),
     [("Gondola", "a classic Venetian touch"), ("Pastel Houses", "arched windows and flower balconies"), ("Golden Water", "glowing sunset reflections"), ("Oil Brushwork", "rich, warm texture")],
     "Beautiful above a sofa, bed, console or dining table.",
     ["Living rooms", "Bedrooms", "Dining rooms", "Hallways", "Home offices", "Travel decor"],
     "A dreamy gift for travelers, honeymooners and Italy lovers. Great for anniversaries, weddings and birthdays.",
     "La dolce vita on your wall.",
     ["venice wall art", "venice painting", "gondola art", "italy wall art", "italian landscape", "romantic wall art",
      "travel wall art", "canal painting", "sunset canvas", "oil painting print", "living room art", "honeymoon gift", "europe travel art"]),
    ("tulip-field-windmill", "canvas",
     "Tulip Field and Windmill Canvas Wall Art, Holland Spring Landscape Oil Painting, Colorful Flower Decor",
     "Rows of red, pink and yellow tulips stretch toward a traditional Dutch windmill under a soft spring sky.",
     ("🌷", "SPRING IN FULL BLOOM", "Bright tulip colors with soft blue sky and fresh greens. Cheerful, fresh and uplifting."),
     [("Tulip Rows", "red, pink and yellow stripes"), ("Dutch Windmill", "classic countryside charm"), ("Spring Sky", "soft blue with fluffy clouds"), ("Oil Brushwork", "rich, colorful texture")],
     "Perfect above a sofa, bed or desk, in a kitchen, sunroom or entryway.",
     ["Living rooms", "Bedrooms", "Kitchens", "Sunrooms", "Entryways", "Spring decor"],
     "A cheerful gift for gardeners, flower lovers and moms. Great for Mother's Day, birthdays and housewarmings.",
     "Let spring bloom all year.",
     ["tulip wall art", "windmill painting", "holland art", "flower field canvas", "spring wall art", "colorful wall art",
      "landscape canvas", "netherlands art", "floral wall decor", "oil painting print", "gift for mom", "garden lover gift", "living room art"]),
    ("alpine-lake-wildflowers", "canvas",
     "Alpine Lake and Wildflowers Canvas Wall Art, Mountain Landscape Oil Painting, Nature Decor for Living Room",
     "A calm turquoise lake sits below snowy peaks and pine forests, with a meadow of colorful wildflowers in front.",
     ("🏔️", "A FRESH MOUNTAIN MORNING", "Turquoise water, snowy peaks and bright wildflowers. Calm, fresh and full of adventure."),
     [("Turquoise Lake", "clear and calm"), ("Snowy Peaks", "a majestic backdrop"), ("Wildflower Meadow", "bright pops of color"), ("Oil Brushwork", "rich, textured strokes")],
     "Striking above a sofa, bed or desk, in a cabin, office or living room.",
     ["Living rooms", "Bedrooms", "Home offices", "Cabins", "Hallways", "Nature decor"],
     "A great gift for hikers, campers and mountain lovers. Perfect for birthdays, retirements and housewarmings.",
     "The mountains are calling.",
     ["mountain wall art", "alpine lake art", "lake painting", "wildflower art", "landscape canvas", "nature wall art",
      "cabin decor", "hiker gift", "mountain canvas", "oil painting print", "living room art", "adventure wall art", "national park art"]),
    ("elephant-family-savanna", "canvas",
     "Mother and Baby Elephant Canvas Wall Art, African Savanna Sunset Oil Painting, Safari Decor, Gift for Mom",
     "A mother elephant and her calf walk side by side across the savanna under a glowing golden sunset.",
     ("🐘", "A WALK IN THE GOLDEN LIGHT", "Warm orange, gold and soft earth tones. Gentle, loving and peaceful."),
     [("Mother and Calf", "a tender family moment"), ("Acacia Trees", "classic savanna silhouettes"), ("Golden Sunset", "warm glowing sky"), ("Oil Brushwork", "rich, warm texture")],
     "Lovely above a sofa or bed, in a nursery, office or safari themed room.",
     ["Living rooms", "Bedrooms", "Nurseries", "Home offices", "Safari decor", "African decor"],
     "A meaningful gift for moms, new parents and elephant lovers. Great for Mother's Day, baby showers and birthdays.",
     "Love that walks beside you.",
     ["elephant wall art", "elephant painting", "safari wall art", "africa art", "mother and baby art", "savanna sunset",
      "animal canvas", "gift for mom", "nursery wall art", "oil painting print", "elephant gift", "living room art", "wildlife canvas"]),
    ("koi-pond-lotus", "canvas",
     "Koi Fish and Lotus Pond Canvas Wall Art, Japanese Garden Oil Painting, Zen Decor for Bedroom and Spa",
     "Orange and white koi glide among pink lotus flowers and lily pads in a calm garden pond, seen from above.",
     ("🪷", "A MOMENT OF CALM", "Soft greens, pink lotus and bright koi orange. Peaceful, balanced and soothing."),
     [("Koi Fish", "graceful orange and white"), ("Lotus Flowers", "soft pink blooms"), ("Lily Pads", "fresh green circles"), ("Oil Brushwork", "rich, calming texture")],
     "Perfect in a bedroom, bathroom, meditation corner, office or spa.",
     ["Bedrooms", "Bathrooms", "Meditation rooms", "Home offices", "Spas", "Zen decor"],
     "A calming gift for yoga lovers, gardeners and anyone who loves Japanese style. Great for birthdays and housewarmings.",
     "Breathe in, slow down.",
     ["koi fish art", "koi painting", "lotus wall art", "japanese wall art", "zen wall decor", "pond painting",
      "asian art print", "bathroom wall art", "spa decor", "oil painting print", "meditation decor", "bedroom wall art", "calming art"]),
    ("heart-rose-wreath", "pillow",
     "Heart Rose Wreath Throw Pillow, Painted Valentine Floral Cushion, Romantic Bedroom Decor, Gift for Her",
     "A heart shaped wreath of red and blush roses, peonies and eucalyptus, painted on a soft cushion.",
     ("💐", "LOVE IN FULL BLOOM", "Deep red, blush pink and soft greens on cream. Romantic, elegant and sweet."),
     [("Heart Wreath", "a romantic shape"), ("Roses and Peonies", "lush painterly blooms"), ("Eucalyptus", "soft green accents"), ("Same Art Both Sides", "looks lovely from any angle")],
     "Perfect on a bed, sofa, reading chair or window seat.",
     ["Bedrooms", "Living rooms", "Reading nooks", "Guest rooms", "Valentine decor", "Romantic decor"],
     "A sweet gift for your wife, girlfriend, mom or best friend. Perfect for Valentine's Day, anniversaries and Mother's Day.",
     "Made with love, meant to be hugged.",
     ["valentine pillow", "heart pillow", "rose pillow", "floral throw pillow", "romantic gift", "gift for her",
      "valentines decor", "anniversary gift", "cushion cover", "gift for wife", "bedroom pillow", "pink pillow", "love gift"]),
    ("corgi-pink-hearts", "pillow",
     "Corgi with Pink Tulips Throw Pillow, Painted Dog Valentine Cushion, Cute Gift for Puppy Moms",
     "A smiling corgi sits beside a bouquet of pink tulips with little hearts floating around, painted on a soft cushion.",
     ("🐶", "PUPPY LOVE", "Blush pink, soft red and warm corgi orange. Sweet, happy and full of love."),
     [("Smiling Corgi", "a happy little friend"), ("Pink Tulips", "a fresh spring bouquet"), ("Floating Hearts", "a sweet Valentine touch"), ("Same Art Both Sides", "looks lovely from any angle")],
     "Perfect on the sofa, bed, dorm couch or the dog's favorite chair.",
     ["Living rooms", "Bedrooms", "Dorm rooms", "Reading nooks", "Valentine decor", "Dog lovers' homes"],
     "The cutest gift for corgi moms, dog lovers and best friends. Great for Valentine's Day, birthdays and Galentine's.",
     "Love at first wag.",
     ["corgi pillow", "corgi gift", "corgi mom gift", "dog lover gift", "valentine pillow", "dog mom gift",
      "pink pillow", "cute dog pillow", "cushion cover", "gift for her", "puppy love", "tulip pillow", "galentines gift"]),
    ("pink-camellia-branch", "pillow",
     "Pink Camellia Branch Throw Pillow, Painted Botanical Cushion, Sage Green Floral Decor, Gift for Her",
     "A graceful branch of pink and white camellias with glossy leaves and buds, painted on a soft sage cushion.",
     ("🌸", "QUIET BOTANICAL ELEGANCE", "Soft pink and white blooms on calm sage green. Elegant, fresh and serene."),
     [("Camellia Blooms", "pink and white petals"), ("Glossy Leaves", "rich green accents"), ("Sage Background", "a calming soft color"), ("Same Art Both Sides", "looks lovely from any angle")],
     "Perfect on a sofa, bed, armchair or sunroom bench.",
     ["Living rooms", "Bedrooms", "Sunrooms", "Reading nooks", "Botanical decor", "Spring decor"],
     "A lovely gift for gardeners, moms and flower lovers. Great for Mother's Day, birthdays and housewarmings.",
     "A little garden calm for every day.",
     ["camellia pillow", "botanical pillow", "floral throw pillow", "sage green pillow", "pink flower pillow", "spring pillow",
      "cushion cover", "gift for her", "garden lover gift", "sofa pillow", "flower pillow", "gift for mom", "cottage decor"]),
    ("teapot-roses-teacups", "pillow",
     "Vintage Teapot and Roses Throw Pillow, Painted Floral Cushion, Cottage Kitchen Decor, Tea Lover Gift",
     "A vintage floral teapot with matching teacups, pink garden roses and macarons, painted on a soft cushion.",
     ("🫖", "TIME FOR TEA", "Soft pink, rose and porcelain blue on cream. Charming, cozy and sweet."),
     [("Vintage Teapot", "a floral porcelain classic"), ("Teacups", "a matching pair"), ("Roses and Macarons", "sweet tea party touches"), ("Same Art Both Sides", "looks lovely from any angle")],
     "Perfect on a kitchen bench, sofa, reading chair or breakfast nook.",
     ["Kitchens", "Living rooms", "Reading nooks", "Breakfast nooks", "Cottage decor", "Tea rooms"],
     "A sweet gift for tea lovers, grandmas and book club friends. Great for Mother's Day, birthdays and hostess gifts.",
     "Keep calm and pour another cup.",
     ["tea lover gift", "teapot pillow", "tea party decor", "vintage pillow", "rose pillow", "cottage pillow",
      "kitchen decor", "gift for grandma", "cushion cover", "hostess gift", "floral pillow", "gift for her", "cozy home decor"]),
    ("seashells-coastal", "pillow",
     "Seashells and Starfish Throw Pillow, Painted Coastal Cushion, Beach House Decor, Ocean Lover Gift",
     "Seashells, a starfish, coral and a sand dollar arranged together and painted on a soft sandy cushion.",
     ("🐚", "TREASURES FROM THE SHORE", "Sandy beige, coral and soft aqua. Calm, airy and beachy."),
     [("Seashells", "many shapes and colors"), ("Starfish and Coral", "classic beach finds"), ("Soft Aqua Tones", "a breezy coastal feel"), ("Same Art Both Sides", "looks lovely from any angle")],
     "Perfect on a beach house sofa, porch swing, bed or sunroom chair.",
     ["Beach houses", "Living rooms", "Bedrooms", "Porches", "Sunrooms", "Coastal decor"],
     "A lovely gift for beach lovers, new homeowners and ocean fans. Great for housewarmings and birthdays.",
     "Bring the beach home.",
     ["coastal pillow", "seashell pillow", "beach house decor", "starfish pillow", "ocean pillow", "nautical pillow",
      "cushion cover", "beach lover gift", "coastal decor", "summer pillow", "sofa pillow", "housewarming gift", "lake house decor"]),
    ("pinecone-winter-botanical", "pillow",
     "Pinecone and Winterberry Throw Pillow, Painted Winter Botanical Cushion, Rustic Cabin Holiday Decor",
     "Pinecones, fir and cedar branches with red winterberries and soft snowflakes, painted on a warm cream cushion.",
     ("🌲", "A COZY CABIN WINTER", "Deep pine green, warm brown and berry red on cream. Rustic, festive and cozy."),
     [("Pinecones", "natural rustic charm"), ("Fir and Cedar", "fresh evergreen branches"), ("Winterberries", "festive pops of red"), ("Same Art Both Sides", "looks lovely from any angle")],
     "Perfect on a cabin sofa, armchair, bed or bench all winter long.",
     ["Living rooms", "Cabins", "Bedrooms", "Farmhouse homes", "Winter decor", "Christmas decor"],
     "A cozy gift for hosts, neighbors and cabin lovers. Great for Christmas, Secret Santa and housewarmings.",
     "Warm wishes for a cozy winter.",
     ["winter pillow", "pinecone pillow", "christmas pillow", "rustic pillow", "cabin decor", "botanical pillow",
      "holiday decor", "farmhouse pillow", "cushion cover", "winter decor", "sofa pillow", "hostess gift", "evergreen pillow"]),
]

BLANKETS = {
    "rainbows-clouds-pastel": dict(
        title="Pastel Rainbow Blanket with Clouds, Velveteen Plush Throw, Boho Nursery Decor, Baby Shower Gift",
        opener="Soft boho rainbows, fluffy clouds, little suns and stars in gentle pastels on a velveteen throw.",
        mood=("🌈", "SWEET DREAMS IN PASTEL", "Blush, sage, mustard and dusty blue on cream. Soft, sweet and calming."),
        love=[("Boho Rainbows", "soft painterly arches"), ("Clouds and Suns", "dreamy little details"), ("Pastel Palette", "gentle and calming"), ("Velveteen Plush", "smooth, soft and warm")],
        where="Perfect for a nursery chair, kids bed, playroom or a cozy sofa.",
        ideal=["Nurseries", "Kids rooms", "Playrooms", "Bedrooms", "Living rooms", "Boho decor"],
        gift="A sweet gift for baby showers, new parents and little ones. Great for birthdays and first Christmas.",
        closer="Snuggles under the rainbow.",
        tags=["rainbow blanket", "baby shower gift", "nursery blanket", "velveteen blanket", "boho nursery decor", "pastel blanket", "kids blanket", "cloud blanket", "cozy throw", "plush blanket", "new baby gift", "playroom decor", "toddler blanket"]),
    "dinosaurs-volcanoes-kids": dict(
        title="Dinosaur Blanket for Kids, Velveteen Plush Throw with Volcanoes, Boys Room Decor, Dino Lover Gift",
        opener="Friendly painted dinosaurs, little volcanoes, palm leaves and footprints on a soft mint velveteen throw.",
        mood=("🦕", "A ROARING GOOD TIME", "Soft greens, warm oranges and playful colors on mint. Fun, cozy and adventurous."),
        love=[("Friendly Dinosaurs", "long necks, triceratops and more"), ("Little Volcanoes", "playful prehistoric details"), ("Palm Leaves", "a jungle touch"), ("Velveteen Plush", "smooth, soft and warm")],
        where="Perfect for a kids bed, reading corner, playroom or movie night on the sofa.",
        ideal=["Kids rooms", "Playrooms", "Nurseries", "Bedrooms", "Living rooms", "Dinosaur themed rooms"],
        gift="The perfect gift for little dino fans, grandkids and nephews. Great for birthdays, Christmas and Easter baskets.",
        closer="Cozy enough for a T-rex.",
        tags=["dinosaur blanket", "dino gift", "kids blanket", "velveteen blanket", "boys room decor", "dinosaur decor", "toddler blanket", "gift for kids", "cozy throw", "plush blanket", "playroom decor", "grandson gift", "dinosaur lover"]),
    "seashells-starfish-coastal": dict(
        title="Seashell Blanket with Starfish and Seahorses, Velveteen Plush Throw, Coastal Beach House Decor",
        opener="Seashells, starfish, coral, sand dollars and little seahorses on a soft sandy velveteen throw.",
        mood=("🐚", "BEACH HOUSE COZY", "Coral, sand, aqua and cream. Calm, breezy and relaxed."),
        love=[("Seashells", "many shapes and sizes"), ("Starfish and Seahorses", "sweet ocean details"), ("Coral and Sand Dollars", "classic beach finds"), ("Velveteen Plush", "smooth, soft and warm")],
        where="Perfect on a beach house sofa, guest bed, porch chair or reading nook.",
        ideal=["Beach houses", "Living rooms", "Bedrooms", "Guest rooms", "Sunrooms", "Coastal decor"],
        gift="A lovely gift for beach lovers, new homeowners and ocean fans. Great for housewarmings and birthdays. Matches our seashell pillow.",
        closer="Bring the beach home.",
        tags=["coastal blanket", "seashell blanket", "beach house decor", "velveteen blanket", "starfish blanket", "ocean blanket", "nautical decor", "beach lover gift", "cozy throw", "plush blanket", "summer blanket", "lake house decor", "housewarming gift"]),
    "cherries-bows-pink": dict(
        title="Cherry and Bow Blanket, Pink Coquette Velveteen Plush Throw, Girly Dorm Room Decor, Gift for Her",
        opener="Glossy red cherries, little satin bows, tiny hearts and white flowers on a blush pink velveteen throw.",
        mood=("🍒", "SWEET COQUETTE CHARM", "Cherry red, blush pink and cream. Girly, playful and romantic."),
        love=[("Red Cherries", "sweet and glossy"), ("Satin Bows", "a coquette favorite"), ("Tiny Hearts", "a romantic touch"), ("Velveteen Plush", "smooth, soft and warm")],
        where="Perfect on a dorm bed, vanity chair, reading nook or girly sofa.",
        ideal=["Dorm rooms", "Bedrooms", "Teen rooms", "Living rooms", "Coquette decor", "Valentine decor"],
        gift="A cute gift for teens, daughters, girlfriends and best friends. Great for Valentine's Day, Galentine's and birthdays.",
        closer="Cute, cozy and cherry on top.",
        tags=["cherry blanket", "coquette decor", "bow blanket", "velveteen blanket", "pink blanket", "girly dorm decor", "gift for her", "valentine blanket", "cozy throw", "plush blanket", "gift for teen", "galentines gift", "aesthetic blanket"]),
    "western-boots-cactus": dict(
        title="Cowboy Boots and Cactus Blanket, Western Velveteen Plush Throw, Southwestern Ranch Decor, Cowgirl Gift",
        opener="Painted cowboy boots, saguaro and prickly pear cactus, desert flowers and horseshoes on a sandy velveteen throw.",
        mood=("🤠", "WILD WEST COZY", "Terracotta, sage, rust and sandy cream. Warm, earthy and full of desert charm."),
        love=[("Cowboy Boots", "stitched western details"), ("Desert Cactus", "saguaro and prickly pear"), ("Horseshoes and Stars", "classic western touches"), ("Velveteen Plush", "smooth, soft and warm")],
        where="Perfect on a ranch sofa, guest bed, dorm room or cabin chair.",
        ideal=["Living rooms", "Bedrooms", "Dorm rooms", "Ranch homes", "Cabins", "Southwestern decor"],
        gift="A fun gift for cowgirls, country music fans and desert lovers. Great for birthdays, Christmas and graduations.",
        closer="Saddle up and get cozy.",
        tags=["western blanket", "cowboy boots decor", "cactus blanket", "velveteen blanket", "cowgirl gift", "southwestern decor", "desert blanket", "ranch decor", "cozy throw", "plush blanket", "country girl gift", "boho western", "gift for her"]),
    "sea-turtles-ocean": dict(
        title="Sea Turtle Blanket, Ocean Blue Velveteen Plush Throw, Coastal Beach House Decor, Gift for Nature Lovers",
        opener="Graceful sea turtles swim among coral pieces, seaweed and tiny bubbles on a soft ocean blue velveteen throw.",
        mood=("🐢", "SWIMMING IN THE BLUE", "Teal, turquoise, sand and coral on ocean blue. Calm, fresh and peaceful."),
        love=[("Sea Turtles", "swimming in every direction"), ("Coral and Seaweed", "gentle ocean details"), ("Ocean Blue", "a calming coastal color"), ("Velveteen Plush", "smooth, soft and warm")],
        where="Perfect on a beach house sofa, kids bed, guest room or porch chair.",
        ideal=["Beach houses", "Living rooms", "Bedrooms", "Kids rooms", "Guest rooms", "Coastal decor"],
        gift="A lovely gift for turtle lovers, ocean fans and beach families. Great for birthdays, Christmas and housewarmings.",
        closer="Slow down and get cozy.",
        tags=["sea turtle blanket", "turtle lover gift", "ocean blanket", "velveteen blanket", "coastal blanket", "beach house decor", "turtle decor", "blue blanket", "cozy throw", "plush blanket", "nautical decor", "ocean lover gift", "kids blanket"]),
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
    json.dump(out, open(f"{REPO}/listings/batch6.json", "w"), ensure_ascii=False, indent=1)
    print(len(out), "items", [len(v["title"]) for v in out.values()])
    for p in problems:
        print("PROBLEM", p)

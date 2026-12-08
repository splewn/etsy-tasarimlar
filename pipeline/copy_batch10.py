"""Copy for batch10 (8 Dec 2026): 6 canvases, 6 pillows, 6 blankets -> listings/batch4.json"""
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
    ("cardinal-pair-holly-branch", "canvas",
     "Cardinal Pair on Holly Branch Canvas Wall Art, Winter Love Birds Oil Painting, Memorial Gift, Cozy Christmas Decor",
     "A male and female cardinal sit side by side on a snowy holly branch with bright red berries, glowing in soft winter light.",
     ("❤️", "TOGETHER THROUGH EVERY SEASON", "Cardinal red, holly green and snowy white. Warm, peaceful and full of love."),
     [("Cardinal Pair", "a sweet symbol of love"), ("Holly Berries", "festive red touches"), ("Soft Snowfall", "calm winter light"), ("Oil Brushwork", "rich, textured strokes")],
     "Lovely above a sofa, fireplace, bed or dining table, and in any cozy winter corner.",
     ["Living rooms", "Bedrooms", "Dining rooms", "Entryways", "Cabins", "Winter decor"],
     "Many believe cardinals are a sign that loved ones are near. A heartfelt sympathy, anniversary or Valentine's gift for couples and bird lovers.",
     "Two hearts, one branch.",
     ["cardinal wall art", "cardinal pair art", "memorial gift", "sympathy gift", "red bird painting", "winter bird art",
      "anniversary gift", "valentines gift", "holly wall art", "oil painting print", "gift for couple", "bird lover gift", "farmhouse decor"]),
    ("clydesdale-horses-snowy-farm", "canvas",
     "Clydesdale Horses in Snowy Farm Canvas Wall Art, Draft Horse Oil Painting, Rustic Winter Barn Decor, Equestrian Gift",
     "Two gentle Clydesdale horses stand by a wooden fence in a snowy farmyard, with a red barn and pine trees glowing at golden hour.",
     ("🐴", "GENTLE GIANTS IN THE SNOW", "Chestnut, snowy white and barn red. Strong, calm and nostalgic."),
     [("Clydesdale Pair", "feathered hooves and kind eyes"), ("Snowy Farmyard", "quiet country charm"), ("Red Barn", "a classic farm touch"), ("Oil Brushwork", "rich, textured strokes")],
     "Striking above a sofa, fireplace, bed or desk, in a farmhouse, cabin or ranch home.",
     ["Living rooms", "Bedrooms", "Farmhouse homes", "Home offices", "Cabins", "Winter decor"],
     "A wonderful gift for horse lovers, riders and farm families. Great for birthdays, housewarmings and the holidays.",
     "Strength, grace and a quiet winter morning.",
     ["horse wall art", "clydesdale art", "draft horse art", "horse painting", "horse lover gift", "farmhouse decor",
      "winter wall art", "red barn art", "rustic wall art", "oil painting print", "equestrian gift", "country decor", "ranch decor"]),
    ("snowy-owl-winter-pine", "canvas",
     "Snowy Owl on Pine Branch Canvas Wall Art, Winter Forest Oil Painting, Woodland Cabin Decor, Gift for Nature Lovers",
     "A white snowy owl perches on a frosted pine branch in a quiet winter forest, lit by soft blue and gold evening light.",
     ("🦉", "QUIET WINTER WISDOM", "Snowy white, soft blue and pine green. Calm, elegant and magical."),
     [("Snowy Owl", "bright golden eyes"), ("Frosted Pine", "a peaceful forest"), ("Winter Glow", "soft blue and gold light"), ("Oil Brushwork", "rich, textured strokes")],
     "Beautiful above a sofa, bed or desk, in a cabin, lodge, office or reading nook.",
     ["Living rooms", "Bedrooms", "Home offices", "Cabins", "Reading nooks", "Winter decor"],
     "A thoughtful gift for owl lovers, teachers, birders and nature fans. Great for birthdays and the holidays.",
     "Wise, calm and still.",
     ["owl wall art", "snowy owl art", "owl painting", "winter wall art", "woodland decor", "owl lover gift",
      "cabin wall art", "forest painting", "bird wall art", "oil painting print", "lodge decor", "teacher gift", "nature lover gift"]),
    ("blue-jay-winter-berries", "canvas",
     "Blue Jay with Winter Berries Canvas Wall Art, Snowy Songbird Oil Painting, Farmhouse Cabin Decor, Gift for Birders",
     "A bright blue jay perches among red winterberries and snowy branches, glowing in warm golden winter light.",
     ("💙", "A SPLASH OF WINTER BLUE", "Bright blue, berry red and snowy cream. Fresh, bold and cozy."),
     [("Blue Jay", "bold, bright feathers"), ("Winterberries", "festive red touches"), ("Snowy Branches", "calm winter charm"), ("Oil Brushwork", "rich, textured strokes")],
     "Lovely above a sofa, bed, desk or dining table, and in any cozy winter corner.",
     ["Living rooms", "Bedrooms", "Dining rooms", "Home offices", "Cabins", "Winter decor"],
     "A cheerful gift for bird watchers, gardeners and grandparents. Great for birthdays and housewarmings.",
     "Bright colors for the coldest days.",
     ["blue jay wall art", "blue jay painting", "winter bird art", "bird wall art", "bird lover gift", "farmhouse decor",
      "snowy bird print", "winterberry art", "cabin wall art", "oil painting print", "birdwatcher gift", "gift for grandma", "nature wall art"]),
    ("bunny-snowy-garden-dusk", "canvas",
     "Bunny in Snowy Garden Canvas Wall Art, Winter Rabbit Oil Painting, Cozy Cottage Decor, Gift for Animal Lovers",
     "A fluffy little rabbit sits in a snowy cottage garden at dusk, with frosted lavender, a wooden gate and warm glowing windows behind.",
     ("🐰", "A QUIET WINTER EVENING", "Soft lavender, snowy blue and warm gold. Gentle, cozy and sweet."),
     [("Little Rabbit", "soft and fluffy"), ("Snowy Garden", "frosted lavender and a wooden gate"), ("Glowing Windows", "warm cottage light"), ("Oil Brushwork", "rich, textured strokes")],
     "Sweet in a bedroom, nursery, living room, entryway or reading nook.",
     ["Bedrooms", "Nurseries", "Living rooms", "Entryways", "Reading nooks", "Cottages"],
     "A gentle gift for bunny lovers, moms and grandmothers. Great for birthdays, baby showers and the holidays.",
     "Little moments of calm.",
     ["bunny wall art", "rabbit painting", "winter wall art", "cottage decor", "animal lover gift", "nursery wall art",
      "snowy garden art", "cottagecore art", "gift for mom", "oil painting print", "bunny lover gift", "bedroom wall art", "cozy wall decor"]),
    ("bear-cubs-mountain-stream", "canvas",
     "Bear Cubs by Mountain Stream Canvas Wall Art, Woodland Wildlife Oil Painting, Rustic Cabin Decor, Nature Lover Gift",
     "Two playful black bear cubs explore a rocky mountain stream among pines and wildflowers, glowing in warm morning light.",
     ("🐻", "LITTLE EXPLORERS", "Pine green, river blue and warm gold. Wild, playful and peaceful."),
     [("Bear Cubs", "curious and playful"), ("Mountain Stream", "clear water and smooth rocks"), ("Pine Forest", "wild woodland charm"), ("Oil Brushwork", "rich, textured strokes")],
     "Great above a sofa, bed or desk, in a cabin, lodge, kids room or nursery.",
     ["Living rooms", "Cabins", "Lodges", "Kids rooms", "Nurseries", "Home offices"],
     "A fun gift for hikers, campers, nature lovers and new parents. Great for birthdays and housewarmings.",
     "Adventure is out there.",
     ["bear wall art", "bear cub painting", "cabin wall art", "woodland decor", "lodge decor", "nature lover gift",
      "wildlife painting", "mountain wall art", "nursery wall art", "oil painting print", "rustic decor", "forest wall art", "camping gift"]),
    ("blue-jay-pine-sprigs", "pillow",
     "Blue Jay Throw Pillow with Pine Sprigs, Painted Winter Songbird Cushion, Cozy Cabin Decor, Gift for Birders",
     "A bright blue jay perches on a pine branch with pinecones and red berries, painted on a soft cream cushion.",
     ("💙", "A SPLASH OF WINTER BLUE", "Bright blue, pine green and berry red on cream. Fresh, bold and cozy."),
     [("Blue Jay", "bold, bright feathers"), ("Pine Sprigs", "woodland winter charm"), ("Cream Background", "light and fresh"), ("Same Art Both Sides", "looks lovely from any angle")],
     "Perfect on a sofa, bed, reading chair or cabin bench all winter long.",
     ["Living rooms", "Bedrooms", "Cabins", "Reading nooks", "Farmhouse homes", "Winter decor"],
     "A cheerful gift for bird watchers and grandparents. Matches our blue jay blanket and canvas.",
     "Bright colors for the coldest days.",
     ["blue jay pillow", "bird pillow", "winter pillow", "pine pillow", "bird lover gift", "cabin decor",
      "cushion cover", "birdwatcher gift", "cozy decor", "sofa pillow", "gift for grandma", "woodland pillow", "farmhouse pillow"]),
    ("snowy-owl-pine-branch", "pillow",
     "Snowy Owl Throw Pillow, Painted Winter Pine Cushion, Woodland Cabin Decor, Gift for Nature Lovers",
     "A fluffy snowy owl perches on a frosted pine branch with pinecones, painted on a soft cream cushion.",
     ("🦉", "QUIET WINTER WISDOM", "Snowy white, soft grey and pine green on cream. Calm, elegant and cozy."),
     [("Snowy Owl", "bright golden eyes"), ("Frosted Pine", "winter woodland charm"), ("Cream Background", "light and soft"), ("Same Art Both Sides", "looks lovely from any angle")],
     "Perfect on a sofa, bed, armchair or reading nook all winter long.",
     ["Living rooms", "Bedrooms", "Cabins", "Reading nooks", "Dorm rooms", "Winter decor"],
     "A sweet gift for owl lovers, teachers and nature fans. Matches our snowy owl blanket and canvas.",
     "Wise, calm and cozy.",
     ["owl pillow", "snowy owl pillow", "winter pillow", "woodland pillow", "owl lover gift", "cabin decor",
      "cushion cover", "teacher gift", "cozy decor", "sofa pillow", "bird pillow", "pine pillow", "nature gift"]),
    ("bunny-pair-roses-hearts", "pillow",
     "Bunny Pair Throw Pillow with Roses and Hearts, Painted Valentine Cushion, Romantic Bedroom Decor, Gift for Her",
     "Two sweet bunnies sit nose to nose among pink roses and little red hearts, painted on a soft cream cushion.",
     ("💕", "SOME BUNNY LOVES YOU", "Blush pink, rose red and soft cream. Sweet, romantic and gentle."),
     [("Bunny Pair", "nose to nose"), ("Pink Roses", "soft romantic blooms"), ("Little Hearts", "a sweet Valentine touch"), ("Same Art Both Sides", "looks lovely from any angle")],
     "Perfect on a bed, sofa, reading chair or nursery rocker.",
     ["Bedrooms", "Living rooms", "Nurseries", "Reading nooks", "Cottages", "Valentine decor"],
     "A sweet Valentine's, anniversary or birthday gift for her, moms and bunny lovers. Matches our bunny and roses blanket.",
     "Some bunny loves you.",
     ["bunny pillow", "valentine pillow", "rabbit pillow", "romantic decor", "gift for her", "valentines gift",
      "cushion cover", "anniversary gift", "rose pillow", "sofa pillow", "heart pillow", "bunny lover gift", "cottage decor"]),
    ("fox-cub-wildflowers", "pillow",
     "Fox Cub Throw Pillow with Wildflowers, Painted Woodland Cushion, Cottagecore Nursery Decor, Baby Shower Gift",
     "A sweet red fox cub sits among daisies, poppies and wild grasses, painted on a soft cream cushion.",
     ("🦊", "LITTLE WILD ONE", "Fox orange, poppy red and meadow green on cream. Sweet, fresh and cheerful."),
     [("Fox Cub", "curious and cute"), ("Wildflowers", "daisies and poppies"), ("Cream Background", "light and fresh"), ("Same Art Both Sides", "looks lovely from any angle")],
     "Perfect on a sofa, bed, nursery chair or reading nook.",
     ["Living rooms", "Bedrooms", "Nurseries", "Kids rooms", "Cottages", "Woodland decor"],
     "A charming gift for fox fans, new parents and nature lovers. Great for birthdays and baby showers.",
     "Stay a little wild.",
     ["fox pillow", "woodland pillow", "fox lover gift", "cottagecore decor", "nursery pillow", "floral pillow",
      "cushion cover", "baby shower gift", "kids room pillow", "sofa pillow", "wildflower pillow", "animal pillow", "cute fox decor"]),
    ("highland-cow-wildflowers", "pillow",
     "Highland Cow Throw Pillow with Wildflowers, Painted Farmhouse Cushion, Rustic Country Decor, Gift for Farm Lovers",
     "A shaggy highland cow with a crown of wildflowers, daisies and lavender, painted on a soft cream cushion.",
     ("🐮", "FARMHOUSE CHARM", "Rust, golden brown and soft wildflower colors on cream. Rustic, sweet and cozy."),
     [("Highland Cow", "shaggy and adorable"), ("Wildflowers", "daisies and lavender"), ("Cream Background", "light and warm"), ("Same Art Both Sides", "looks lovely from any angle")],
     "Perfect on a farmhouse sofa, bed, porch bench or reading chair.",
     ["Living rooms", "Farmhouse homes", "Bedrooms", "Porches", "Kids rooms", "Country decor"],
     "A fun gift for cow lovers, farm families and moms. Matches our highland cow blanket.",
     "Moo-ve over, it's cozy time.",
     ["highland cow pillow", "cow pillow", "farmhouse pillow", "country decor", "cow lover gift", "rustic pillow",
      "cushion cover", "gift for mom", "floral pillow", "sofa pillow", "farm animal decor", "porch pillow", "cute cow decor"]),
    ("goldfinch-sunflowers", "pillow",
     "Goldfinch Throw Pillow with Sunflowers, Painted Garden Bird Cushion, Bright Farmhouse Decor, Gift for Gardeners",
     "A bright yellow goldfinch perches on a sunflower among green leaves, painted on a soft cream cushion.",
     ("🌻", "SUNSHINE IN A CUSHION", "Golden yellow, leaf green and soft cream. Bright, happy and warm."),
     [("Goldfinch", "a cheerful little songbird"), ("Sunflowers", "golden garden blooms"), ("Cream Background", "light and fresh"), ("Same Art Both Sides", "looks lovely from any angle")],
     "Perfect on a sofa, sunroom chair, porch bench or kitchen nook.",
     ["Living rooms", "Sunrooms", "Porches", "Kitchens", "Farmhouse homes", "Garden decor"],
     "A cheerful gift for gardeners, bird watchers and moms. Matches our goldfinch and sunflower blanket.",
     "Bring the sunshine home.",
     ["goldfinch pillow", "sunflower pillow", "bird pillow", "farmhouse pillow", "gardener gift", "bird lover gift",
      "cushion cover", "gift for mom", "garden decor", "sofa pillow", "yellow pillow", "sunroom decor", "porch pillow"]),
]

BLANKETS = {
    "blue-jays-winter-berries": dict(
        title="Blue Jay Blanket with Winter Berries, Velveteen Plush Throw, Cozy Cabin Sofa Decor, Gift for Bird Lovers",
        opener="Bright blue jays perch on pine sprigs among red winterberries, pinecones and snowflakes on a soft cream velveteen throw.",
        mood=("💙", "A SPLASH OF WINTER BLUE", "Bright blue, pine green and berry red on cream. Fresh, bold and cozy."),
        love=[("Blue Jays", "perched and in flight"), ("Winterberries", "festive red touches"), ("Pine and Snowflakes", "classic winter charm"), ("Velveteen Plush", "smooth, soft and warm")],
        where="Perfect for the sofa, a reading chair, a cabin bed or a window seat.",
        ideal=["Living rooms", "Bedrooms", "Cabins", "Reading nooks", "Farmhouse homes", "Winter decor"],
        gift="A cheerful gift for bird watchers, grandparents and moms. Matches our blue jay pillow and canvas.",
        closer="Bright colors for the coldest days.",
        tags=["blue jay blanket", "bird blanket", "winter blanket", "velveteen blanket", "bird lover gift", "cabin decor", "cozy throw", "plush blanket", "sofa blanket", "birdwatcher gift", "gift for grandma", "pinecone decor", "winterberry throw"]),
    "snowy-owls-pine-branches": dict(
        title="Snowy Owl Blanket with Pine Branches, Velveteen Plush Throw, Winter Woodland Cabin Decor, Gift for Nature Lovers",
        opener="Fluffy snowy owls perch and fly among frosted pine branches, pinecones and snowflakes on a soft cream velveteen throw.",
        mood=("🦉", "QUIET WINTER WOODS", "Snowy white, soft grey and pine green. Calm, elegant and cozy."),
        love=[("Snowy Owls", "perched and in flight"), ("Pine Branches", "frosted winter greenery"), ("Snowflakes", "a soft seasonal touch"), ("Velveteen Plush", "smooth, soft and warm")],
        where="Perfect for the sofa, a cabin bed, a reading chair or winter movie nights.",
        ideal=["Living rooms", "Bedrooms", "Cabins", "Reading nooks", "Dorm rooms", "Winter decor"],
        gift="A cozy gift for owl lovers, teachers and nature fans. Matches our snowy owl pillow and canvas.",
        closer="Wise, calm and cozy.",
        tags=["owl blanket", "snowy owl blanket", "winter blanket", "velveteen blanket", "woodland decor", "owl lover gift", "cabin decor", "cozy throw", "plush blanket", "sofa blanket", "teacher gift", "pine decor", "nature gift"]),
    "cardinals-roses-hearts": dict(
        title="Cardinal Blanket with Roses and Hearts, Velveteen Plush Throw, Romantic Valentine Sofa Decor, Memorial Gift",
        opener="Red cardinals perch among pink and red roses, little hearts and soft green leaves on a soft cream velveteen throw.",
        mood=("❤️", "LOVE IS ALWAYS NEAR", "Cardinal red, rose pink and soft green on cream. Romantic, warm and meaningful."),
        love=[("Red Cardinals", "a cherished symbol of love"), ("Roses", "soft pink and red blooms"), ("Little Hearts", "a sweet Valentine touch"), ("Velveteen Plush", "smooth, soft and warm")],
        where="Perfect for the sofa, the bed, a reading chair or cozy nights in.",
        ideal=["Living rooms", "Bedrooms", "Reading nooks", "Cottages", "Farmhouse homes", "Valentine decor"],
        gift="Many believe cardinals are a sign that loved ones are near. A heartfelt sympathy, Valentine's or anniversary gift.",
        closer="Wrapped in love, always.",
        tags=["cardinal blanket", "valentine blanket", "memorial gift", "velveteen blanket", "sympathy gift", "rose blanket", "valentines gift", "cozy throw", "plush blanket", "sofa blanket", "anniversary gift", "bird lover gift", "heart blanket"]),
    "highland-cows-wildflowers": dict(
        title="Highland Cow Blanket with Wildflowers, Velveteen Plush Throw, Rustic Farmhouse Sofa Decor, Gift for Farm Lovers",
        opener="Shaggy highland cows and calves stand among daisies, lavender and wild poppies on a soft cream velveteen throw.",
        mood=("🐮", "FARMHOUSE CHARM", "Rust, golden brown and soft wildflower colors. Rustic, sweet and cozy."),
        love=[("Highland Cows", "shaggy and adorable"), ("Calves", "sweet little details"), ("Wildflowers", "daisies, lavender and poppies"), ("Velveteen Plush", "smooth, soft and warm")],
        where="Perfect for a farmhouse sofa, guest bed, porch swing or kids room.",
        ideal=["Living rooms", "Farmhouse homes", "Bedrooms", "Kids rooms", "Porches", "Country decor"],
        gift="A fun gift for cow lovers, farm families, teens and moms. Matches our highland cow pillow.",
        closer="Moo-ve over, it's cozy time.",
        tags=["highland cow blanket", "cow blanket", "farmhouse throw", "velveteen blanket", "cow lover gift", "country decor", "floral blanket", "cozy throw", "plush blanket", "sofa blanket", "gift for mom", "rustic decor", "farm animal gift"]),
    "bunnies-roses-hearts": dict(
        title="Bunny Blanket with Roses and Hearts, Velveteen Plush Throw, Cute Valentine Bedroom Decor, Gift for Her",
        opener="Sweet bunnies hop and cuddle among blush roses, tiny hearts and soft green leaves on a soft cream velveteen throw.",
        mood=("💕", "SOME BUNNY LOVES YOU", "Blush pink, rose red and soft cream. Sweet, romantic and gentle."),
        love=[("Bunnies", "hopping and cuddling"), ("Blush Roses", "soft romantic blooms"), ("Tiny Hearts", "a sweet Valentine touch"), ("Velveteen Plush", "smooth, soft and warm")],
        where="Perfect for the bed, the sofa, a nursery chair or cozy movie nights.",
        ideal=["Bedrooms", "Living rooms", "Nurseries", "Dorm rooms", "Cottages", "Valentine decor"],
        gift="A sweet Valentine's, birthday or baby shower gift for her, teens and bunny lovers. Matches our bunny pair pillow.",
        closer="Some bunny loves you.",
        tags=["bunny blanket", "valentine blanket", "rabbit blanket", "velveteen blanket", "gift for her", "valentines gift", "rose blanket", "cozy throw", "plush blanket", "sofa blanket", "heart blanket", "bunny lover gift", "nursery blanket"]),
    "goldfinches-sunflowers": dict(
        title="Goldfinch Blanket with Sunflowers, Velveteen Plush Throw, Bright Farmhouse Sofa Decor, Gift for Gardeners",
        opener="Cheerful goldfinches perch and flutter among golden sunflowers, buds and green leaves on a soft cream velveteen throw.",
        mood=("🌻", "SUNSHINE ALL YEAR", "Golden yellow, leaf green and soft cream. Bright, happy and warm."),
        love=[("Goldfinches", "cheerful little songbirds"), ("Sunflowers", "golden garden blooms"), ("Cream Background", "light and fresh"), ("Velveteen Plush", "smooth, soft and warm")],
        where="Perfect for the sofa, a sunroom chair, a porch swing or the guest bed.",
        ideal=["Living rooms", "Sunrooms", "Porches", "Bedrooms", "Farmhouse homes", "Garden decor"],
        gift="A cheerful gift for gardeners, moms and bird watchers. Matches our goldfinch pillow.",
        closer="Bring the sunshine home.",
        tags=["goldfinch blanket", "sunflower blanket", "bird blanket", "velveteen blanket", "gardener gift", "farmhouse throw", "gift for mom", "cozy throw", "plush blanket", "sofa blanket", "bird lover gift", "yellow blanket", "garden decor"]),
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
    json.dump(out, open(f"{REPO}/listings/batch10.json", "w"), ensure_ascii=False, indent=1)
    print(len(out), "items", [len(v["title"]) for v in out.values()])
    for p in problems:
        print("PROBLEM", p)

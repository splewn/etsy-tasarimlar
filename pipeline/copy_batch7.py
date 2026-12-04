"""Copy for batch7 horse collection (4 Dec 2026): 6 canvases, 6 pillows, 6 blankets -> listings/batch4.json"""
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
    ("horse-snowy-winter-field", "canvas",
     "Chestnut Horse in Snow Canvas Wall Art, Winter Farm Oil Painting, Equestrian Christmas Decor, Gift for Riders",
     "A beautiful chestnut horse stands in a snowy field at golden hour, with frosted pines and a rustic fence behind.",
     ("🐴", "A QUIET WINTER MORNING", "Warm chestnut, golden light and soft snowy whites. Peaceful, cozy and full of country charm."),
     [("Chestnut Horse", "a proud, gentle presence"), ("Snowy Field", "fresh falling snow"), ("Golden Light", "a warm winter glow"), ("Oil Brushwork", "rich, textured strokes")],
     "Lovely above a fireplace, sofa or desk, in a farmhouse, tack room or cabin.",
     ["Living rooms", "Farmhouse homes", "Cabins", "Home offices", "Entryways", "Equestrian decor"],
     "A heartfelt gift for horse owners, riders and barn friends. Perfect for Christmas, birthdays and retirements.",
     "For every heart that belongs in the barn.",
     ["horse wall art", "horse painting", "horse lover gift", "equestrian decor", "winter horse art", "horse canvas print",
      "farmhouse wall art", "christmas horse", "barn decor", "oil painting print", "gift for rider", "country wall decor", "snowy landscape"]),
    ("mare-foal-spring-meadow", "canvas",
     "Mare and Foal Canvas Wall Art, Spring Meadow Oil Painting, Mother and Baby Horse Decor, Gift for Mom",
     "A gentle bay mare and her young foal graze side by side in a spring meadow full of buttercups and daisies.",
     ("🌼", "A TENDER SPRING MORNING", "Fresh greens, buttercup yellow and soft blossoms. Gentle, loving and calm."),
     [("Mare and Foal", "a sweet mother and baby moment"), ("Spring Meadow", "buttercups and daisies"), ("Blossom Trees", "soft spring color"), ("Oil Brushwork", "rich, warm texture")],
     "Beautiful in a living room, bedroom, nursery or farmhouse hallway.",
     ["Living rooms", "Bedrooms", "Nurseries", "Farmhouse homes", "Hallways", "Equestrian decor"],
     "A meaningful gift for horse loving moms, breeders and new mothers. Great for Mother's Day, baby showers and birthdays.",
     "Love that runs as deep as the meadow is wide.",
     ["mare and foal art", "horse wall art", "horse painting", "mother and baby art", "spring wall art", "horse lover gift",
      "equestrian decor", "farmhouse decor", "gift for mom", "oil painting print", "nursery wall art", "meadow painting", "horse canvas"]),
    ("horses-running-beach-sunset", "canvas",
     "Wild Horses Running on the Beach Canvas Wall Art, Sunset Ocean Oil Painting, Coastal Equestrian Decor",
     "Three wild horses gallop through the shallow waves at sunset, water splashing under a glowing pink and orange sky.",
     ("🌅", "FREE AS THE SEA", "Glowing orange, pink and ocean blue. Wild, joyful and full of energy."),
     [("Wild Horses", "running free together"), ("Ocean Waves", "splashing surf"), ("Sunset Sky", "orange and pink glow"), ("Oil Brushwork", "rich, lively texture")],
     "Striking above a sofa, bed or desk, in a beach house, office or living room.",
     ["Living rooms", "Bedrooms", "Beach houses", "Home offices", "Entryways", "Coastal decor"],
     "An inspiring gift for horse lovers, free spirits and beach fans. Great for birthdays, graduations and retirements.",
     "Run wild, run free.",
     ["wild horses art", "horses on beach", "horse wall art", "running horses", "coastal wall art", "sunset painting",
      "horse lover gift", "beach house decor", "equestrian art", "oil painting print", "ocean wall art", "living room art", "horse canvas"]),
    ("white-horse-flower-crown", "canvas",
     "White Horse with Flower Crown Canvas Wall Art, Romantic Equestrian Oil Painting, Girls Room Decor, Rider Gift",
     "An elegant white horse wears a soft crown of pink roses and wildflowers in its mane against a deep green background.",
     ("🤍", "GRACE IN BLOOM", "Soft white, blush pink and deep green. Romantic, elegant and dreamy."),
     [("White Horse", "a graceful portrait"), ("Flower Crown", "roses and wildflowers"), ("Deep Green", "a rich, elegant backdrop"), ("Oil Brushwork", "soft, textured strokes")],
     "Perfect in a bedroom, girls room, dressing room or above a vanity.",
     ["Bedrooms", "Girls rooms", "Teen rooms", "Living rooms", "Dressing rooms", "Equestrian decor"],
     "A dreamy gift for horse girls, daughters and riders. Great for birthdays, Christmas and graduations.",
     "For every girl who dreams of horses.",
     ["white horse art", "horse portrait", "horse wall art", "horse girl gift", "floral horse art", "girls room decor",
      "equestrian decor", "horse painting", "romantic wall art", "oil painting print", "teen room decor", "horse lover gift", "horse canvas"]),
    ("horses-red-barn-autumn", "canvas",
     "Horses by the Red Barn Canvas Wall Art, Autumn Farm Oil Painting, Rustic Farmhouse Decor, Horse Lover Gift",
     "A grey and a palomino horse stand beside an old red barn under golden autumn trees in warm afternoon light.",
     ("🍂", "AUTUMN ON THE FARM", "Barn red, golden yellow and warm orange. Rustic, nostalgic and cozy."),
     [("Two Horses", "grey and palomino friends"), ("Red Barn", "classic country charm"), ("Autumn Trees", "golden and orange leaves"), ("Oil Brushwork", "rich, warm texture")],
     "Great above a sofa, fireplace or dining table, in a farmhouse, ranch or office.",
     ["Living rooms", "Farmhouse homes", "Ranch homes", "Dining rooms", "Home offices", "Autumn decor"],
     "A warm gift for horse families, farmers and country lovers. Perfect for housewarmings, birthdays and Christmas.",
     "Home is where the horses are.",
     ["horse wall art", "red barn art", "farmhouse wall art", "autumn horse art", "horse painting", "horse lover gift",
      "country wall decor", "rustic decor", "barn painting", "oil painting print", "equestrian decor", "ranch decor", "horse canvas"]),
    ("black-horse-moody-portrait", "canvas",
     "Black Horse Portrait Canvas Wall Art, Dark Moody Equestrian Oil Painting, Vintage Style Office Decor, Gift for Him",
     "A black horse with a flowing mane emerges from a deep green and brown background in dramatic old master light.",
     ("🖤", "TIMELESS STRENGTH", "Deep black, warm brown and dark green. Bold, elegant and moody."),
     [("Black Horse", "a powerful presence"), ("Flowing Mane", "dramatic movement"), ("Moody Background", "rich and dark"), ("Old Master Style", "classic gallery feel")],
     "Striking in an office, study, library, living room or bar.",
     ["Home offices", "Libraries", "Living rooms", "Bars", "Studies", "Equestrian decor"],
     "A bold gift for horse owners, riders and anyone who loves classic art. Great for birthdays, Father's Day and Christmas.",
     "Strength, grace and a little bit of mystery.",
     ["black horse art", "moody wall art", "horse portrait", "equestrian decor", "dark academia art", "horse painting",
      "vintage horse art", "office wall art", "gift for him", "oil painting print", "horse lover gift", "library decor", "horse canvas"]),
    ("horse-wildflowers-pillow", "pillow",
     "Horse with Wildflowers Throw Pillow, Painted Equestrian Cushion, Cottage Farmhouse Decor, Gift for Riders",
     "A sweet bay horse stands among poppies, daisies, cornflowers and lavender, painted on a soft cushion.",
     ("🌸", "A HORSE IN THE MEADOW", "Warm bay brown with bright wildflower colors on cream. Sweet, fresh and cheerful."),
     [("Bay Horse", "a gentle friend"), ("Wildflowers", "poppies, daisies and lavender"), ("Cream Background", "soft and bright"), ("Same Art Both Sides", "looks lovely from any angle")],
     "Perfect on a sofa, bed, reading chair or porch swing.",
     ["Living rooms", "Bedrooms", "Girls rooms", "Farmhouse homes", "Porches", "Equestrian decor"],
     "A lovely gift for horse girls, riders and moms. Matches our horse and wildflowers blanket.",
     "A little meadow for every room.",
     ["horse pillow", "horse lover gift", "equestrian pillow", "wildflower pillow", "horse girl gift", "farmhouse pillow",
      "cushion cover", "horse decor", "cottage decor", "floral pillow", "gift for rider", "sofa pillow", "girls room decor"]),
    ("mare-foal-hearts", "pillow",
     "Mare and Foal Throw Pillow, Painted Mother and Baby Horse Cushion, Sweet Equestrian Decor, Gift for Mom",
     "A mother horse gently nuzzles her foal with soft hearts and tiny flowers around them, painted on a cushion.",
     ("💗", "A MOTHER'S LOVE", "Warm browns and soft blush pink. Tender, sweet and calming."),
     [("Mare and Foal", "a loving moment"), ("Soft Hearts", "a sweet touch"), ("Tiny Flowers", "delicate details"), ("Same Art Both Sides", "looks lovely from any angle")],
     "Perfect on a bed, nursery chair, sofa or reading nook.",
     ["Bedrooms", "Nurseries", "Living rooms", "Girls rooms", "Reading nooks", "Equestrian decor"],
     "A heartfelt gift for horse loving moms, grandmas and new mothers. Perfect for Mother's Day and Valentine's Day.",
     "Love you more than all the horses in the world.",
     ["mare and foal", "horse pillow", "mother baby horse", "gift for mom", "horse lover gift", "equestrian pillow",
      "cushion cover", "valentine pillow", "nursery pillow", "pink pillow", "horse decor", "mothers day gift", "sofa pillow"]),
    ("horse-head-flower-wreath", "pillow",
     "Horse Portrait Floral Wreath Throw Pillow, Painted Equestrian Cushion, Sage Green Farmhouse Decor, Rider Gift",
     "A chestnut horse portrait framed by a wreath of roses, peonies and eucalyptus, painted on a soft sage cushion.",
     ("🌿", "CLASSIC EQUESTRIAN ELEGANCE", "Chestnut, blush and sage green. Elegant, calm and timeless."),
     [("Horse Portrait", "a noble chestnut"), ("Floral Wreath", "roses, peonies and eucalyptus"), ("Sage Green", "a calming color"), ("Same Art Both Sides", "looks lovely from any angle")],
     "Lovely on a sofa, bed, reading chair or office armchair.",
     ["Living rooms", "Bedrooms", "Home offices", "Farmhouse homes", "Tack rooms", "Equestrian decor"],
     "A thoughtful gift for horse owners, riders and trainers. Great for birthdays, Christmas and barn gifts.",
     "A tribute to the horses we love.",
     ["horse pillow", "equestrian pillow", "horse portrait", "horse lover gift", "floral pillow", "sage green pillow",
      "cushion cover", "farmhouse pillow", "gift for rider", "horse decor", "barn gift", "sofa pillow", "riding gift"]),
    ("horseshoe-roses", "pillow",
     "Horseshoe and Roses Throw Pillow, Painted Rustic Equestrian Cushion, Farmhouse Ranch Decor, Country Gift",
     "A rustic horseshoe decorated with red and blush roses, greenery and a satin ribbon, painted on a cream cushion.",
     ("🧲", "GOOD LUCK AND ROSES", "Rustic iron, deep red and soft blush on cream. Romantic, rustic and warm."),
     [("Rustic Horseshoe", "a classic good luck symbol"), ("Red and Blush Roses", "romantic blooms"), ("Satin Ribbon", "a sweet finishing touch"), ("Same Art Both Sides", "looks lovely from any angle")],
     "Perfect on a farmhouse sofa, ranch bench, porch chair or bed.",
     ["Living rooms", "Farmhouse homes", "Ranch homes", "Porches", "Bedrooms", "Western decor"],
     "A charming gift for cowgirls, horse lovers and new homeowners. Great for housewarmings, weddings and Valentine's Day.",
     "Good luck lives here.",
     ["horseshoe pillow", "rustic pillow", "western pillow", "ranch decor", "horse lover gift", "farmhouse pillow",
      "cushion cover", "rose pillow", "country decor", "cowgirl gift", "housewarming gift", "sofa pillow", "good luck gift"]),
    ("horse-christmas-wreath", "pillow",
     "Christmas Horse Throw Pillow, Painted Wreath and Snow Cushion, Farmhouse Holiday Decor, Gift for Equestrians",
     "A cute bay horse wears a festive wreath of pine, berries and a red bow in soft falling snow, painted on a cushion.",
     ("🎄", "A VERY HORSEY CHRISTMAS", "Warm bay brown, pine green and berry red on cream. Festive, cozy and sweet."),
     [("Bay Horse", "dressed for the holidays"), ("Holiday Wreath", "pine, berries and a red bow"), ("Soft Snow", "a cozy winter touch"), ("Same Art Both Sides", "looks lovely from any angle")],
     "Perfect on the sofa, an armchair, a bench or a guest bed all season.",
     ["Living rooms", "Farmhouse homes", "Bedrooms", "Cabins", "Christmas decor", "Equestrian decor"],
     "A festive gift for horse owners, riders and barn friends. Great for Christmas, Secret Santa and stocking surprises.",
     "Merry Christmas from the barn.",
     ["christmas horse", "horse pillow", "christmas pillow", "horse lover gift", "farmhouse christmas", "equestrian gift",
      "cushion cover", "holiday decor", "barn gift", "winter pillow", "secret santa gift", "sofa pillow", "horse decor"]),
    ("pony-pink-bows", "pillow",
     "White Pony with Pink Bows Throw Pillow, Painted Horse Cushion for Kids Room, Sweet Gift for Girls",
     "An adorable white pony with pink ribbon bows in its mane and tail, surrounded by little flowers and hearts.",
     ("🎀", "SWEET PONY DREAMS", "Soft white, pastel pink and blush. Sweet, girly and cheerful."),
     [("White Pony", "a sweet little friend"), ("Pink Bows", "braided in mane and tail"), ("Flowers and Hearts", "pretty details"), ("Same Art Both Sides", "looks lovely from any angle")],
     "Perfect on a girls bed, reading nook, playroom chair or dorm.",
     ["Girls rooms", "Kids rooms", "Nurseries", "Teen rooms", "Playrooms", "Bedrooms"],
     "The perfect gift for little horse girls, daughters and granddaughters. Great for birthdays, Christmas and Easter.",
     "Every girl deserves a pony.",
     ["pony pillow", "horse girl gift", "girls room decor", "pink pillow", "horse pillow", "kids room pillow",
      "cushion cover", "gift for daughter", "nursery pillow", "pony gift", "horse lover gift", "bow decor", "granddaughter gift"]),
]

BLANKETS = {
    "horses-snowflakes-winter": dict(
        title="Horse Blanket with Snowflakes, Winter Velveteen Plush Throw, Christmas Farmhouse Decor, Gift for Riders",
        opener="Bay, chestnut and grey horses in little red winter blankets, with snowflakes and snowy pines on a soft velveteen throw.",
        mood=("❄️", "COZY BARN WINTER", "Warm horse browns, festive red and snowy cream. Cozy, festive and sweet."),
        love=[("Horses", "many colors and poses"), ("Winter Blankets", "a cozy red touch"), ("Snowflakes and Pines", "a fresh winter scene"), ("Velveteen Plush", "smooth, soft and warm")],
        where="Perfect for the sofa, a guest bed, the barn office or winter movie nights.",
        ideal=["Living rooms", "Bedrooms", "Farmhouse homes", "Cabins", "Tack rooms", "Christmas decor"],
        gift="A cozy gift for horse owners, riders and barn friends. Great for Christmas and Christmas Eve boxes.",
        closer="Snuggle up, it's cold in the barn.",
        tags=["horse blanket", "horse lover gift", "christmas blanket", "velveteen blanket", "equestrian gift", "winter blanket", "horse decor", "farmhouse blanket", "cozy throw", "plush blanket", "horse girl gift", "christmas eve box", "barn gift"]),
    "horse-heads-floral-green": dict(
        title="Horse Head and Roses Blanket, Hunter Green Velveteen Plush Throw, Classic Equestrian Decor, Rider Gift",
        opener="Elegant horse portraits in profile alternate with roses, peonies and greenery on a deep hunter green velveteen throw.",
        mood=("🌹", "CLASSIC COUNTRY ELEGANCE", "Hunter green, rose, cream and warm brown. Timeless, elegant and cozy."),
        love=[("Horse Portraits", "brown, black and grey profiles"), ("Rose Bouquets", "romantic florals"), ("Hunter Green", "a rich equestrian color"), ("Velveteen Plush", "smooth, soft and warm")],
        where="Lovely on a leather sofa, reading chair, bed or in a tack room or office.",
        ideal=["Living rooms", "Bedrooms", "Home offices", "Libraries", "Tack rooms", "Equestrian decor"],
        gift="An elegant gift for riders, horse owners and trainers. Great for birthdays, Christmas and show season.",
        closer="Classic style for horse people.",
        tags=["horse blanket", "equestrian blanket", "horse lover gift", "velveteen blanket", "hunter green throw", "horse decor", "rider gift", "floral blanket", "cozy throw", "plush blanket", "equestrian decor", "barn gift", "horse owner gift"]),
    "ponies-pink-hearts": dict(
        title="Pony Blanket with Pink Hearts, Velveteen Plush Throw, Kids Room Decor, Cute Horse Gift for Girls",
        opener="Cute pastel ponies with flowing manes and little bows, plus hearts, stars and flowers on a blush pink velveteen throw.",
        mood=("🦄", "SWEET PONY DREAMS", "Blush pink, pastel colors and soft cream. Sweet, cheerful and girly."),
        love=[("Cute Ponies", "pastel colors and bows"), ("Pink Hearts", "a sweet touch"), ("Stars and Flowers", "dreamy details"), ("Velveteen Plush", "smooth, soft and warm")],
        where="Perfect for a girls bed, nursery chair, playroom or movie night.",
        ideal=["Girls rooms", "Kids rooms", "Nurseries", "Playrooms", "Teen rooms", "Bedrooms"],
        gift="The perfect gift for little horse girls, daughters and granddaughters. Great for birthdays, Christmas and Easter.",
        closer="Every girl deserves a pony.",
        tags=["pony blanket", "horse girl gift", "girls room decor", "velveteen blanket", "pink blanket", "kids blanket", "horse blanket", "gift for daughter", "cozy throw", "plush blanket", "nursery blanket", "toddler blanket", "granddaughter gift"]),
    "equestrian-tack-rosettes": dict(
        title="Equestrian Blanket with Riding Boots and Rosettes, Velveteen Plush Throw, Horse Rider Gift, Barn Decor",
        opener="Riding boots, horseshoes, saddles, bridles, helmets, rosettes and little horse heads on a warm cream velveteen throw.",
        mood=("🏇", "BORN TO RIDE", "Navy, burgundy, tan and cream. Classic, sporty and cozy."),
        love=[("Riding Gear", "boots, saddles and bridles"), ("Show Rosettes", "a winner's touch"), ("Horse Heads", "classic details"), ("Velveteen Plush", "smooth, soft and warm")],
        where="Perfect for the sofa, dorm bed, barn lounge or horse trailer.",
        ideal=["Living rooms", "Bedrooms", "Dorm rooms", "Teen rooms", "Tack rooms", "Equestrian decor"],
        gift="A fun gift for riders, show kids and barn friends. Great for birthdays, Christmas and end of season awards.",
        closer="Ride hard, rest cozy.",
        tags=["equestrian blanket", "horse rider gift", "riding gift", "velveteen blanket", "horse lover gift", "equestrian decor", "barn decor", "horse girl gift", "cozy throw", "plush blanket", "horse show gift", "teen gift", "horse blanket"]),
    "wild-mustangs-desert": dict(
        title="Wild Mustang Horse Blanket, Southwestern Velveteen Plush Throw, Western Ranch Decor, Gift for Cowgirls",
        opener="Wild mustangs gallop and rear among sagebrush, cactus and mesa shapes on a warm sandy velveteen throw.",
        mood=("🌵", "SPIRIT OF THE WEST", "Terracotta, rust, sage and sand. Wild, warm and earthy."),
        love=[("Wild Mustangs", "galloping and rearing"), ("Desert Details", "sagebrush, cactus and mesas"), ("Southwest Colors", "warm earthy tones"), ("Velveteen Plush", "smooth, soft and warm")],
        where="Perfect on a ranch sofa, cabin bed, dorm room or reading chair.",
        ideal=["Living rooms", "Bedrooms", "Ranch homes", "Cabins", "Dorm rooms", "Southwestern decor"],
        gift="A bold gift for horse lovers, cowboys, cowgirls and desert fans. Great for birthdays and Christmas.",
        closer="Stay wild and cozy.",
        tags=["mustang blanket", "horse blanket", "western blanket", "velveteen blanket", "southwestern decor", "ranch decor", "horse lover gift", "cowgirl gift", "cozy throw", "plush blanket", "wild horses", "desert decor", "boho western"]),
    "carousel-horses-pastel": dict(
        title="Carousel Horse Blanket, Pastel Velveteen Plush Throw, Whimsical Nursery Decor, Baby Shower Gift for Girls",
        opener="Vintage carousel horses with ornate saddles, little stars and swirls on a soft pastel velveteen throw.",
        mood=("🎠", "A WHIMSICAL RIDE", "Pastel pink, mint, lavender and gold. Dreamy, nostalgic and sweet."),
        love=[("Carousel Horses", "ornate vintage charm"), ("Stars and Swirls", "playful details"), ("Pastel Palette", "soft and dreamy"), ("Velveteen Plush", "smooth, soft and warm")],
        where="Perfect for a nursery chair, crib side, girls room or playroom.",
        ideal=["Nurseries", "Girls rooms", "Kids rooms", "Playrooms", "Bedrooms", "Vintage decor"],
        gift="A sweet gift for baby showers, new parents and little girls. Great for birthdays and first Christmas.",
        closer="Round and round in cozy dreams.",
        tags=["carousel blanket", "baby shower gift", "nursery blanket", "velveteen blanket", "pastel blanket", "girls room decor", "carousel horse", "vintage nursery", "cozy throw", "plush blanket", "new baby gift", "kids blanket", "horse blanket"]),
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
    json.dump(out, open(f"{REPO}/listings/batch7.json", "w"), ensure_ascii=False, indent=1)
    print(len(out), "items", [len(v["title"]) for v in out.values()])
    for p in problems:
        print("PROBLEM", p)

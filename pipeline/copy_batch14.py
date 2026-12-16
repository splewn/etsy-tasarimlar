"""Copy for batch14 (16 Dec 2026): 6 canvases, 6 pillows, 6 blankets -> listings/batch14.json
Theme: spring/summer; cardinal-forsythia, corgi, cow, squirrel, tuxedo cat, palomino; matching sets."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from copy_v3 import CANVAS_SIZES, CANVAS_GOOD, PILLOW_SIZES, PILLOW_GOOD, THANKS
from copy_batch10 import BLANKET_SIZES, BLANKET_GOOD, check

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OIL = ("Oil Brushwork", "rich, textured strokes")
BOTH = ("Same Art Both Sides", "looks lovely from any angle")
PLUSH = ("Velveteen Plush", "smooth, soft and warm")

ITEMS = [
    ("cardinal-forsythia-spring", "canvas",
     "Cardinal on Forsythia Branch Canvas Wall Art, Spring Red Bird Oil Painting, Memorial Gift, Yellow Farmhouse Living Room Decor",
     "A bright red cardinal perches on a branch of golden forsythia, with a soft spring garden and pale blue sky behind.",
     ("❤️", "THE FIRST GOLD OF SPRING", "Cardinal red, forsythia yellow and sky blue. Bright, hopeful and fresh."),
     [("Northern Cardinal", "a beloved symbol of hope"), ("Forsythia Blooms", "spring's first sunshine"), ("Soft Garden Sky", "light and airy"), OIL],
     "Lovely above a sofa, bed, mantel or breakfast table.",
     ["Living rooms", "Bedrooms", "Kitchens", "Entryways", "Farmhouse homes", "Spring decor"],
     "Many believe a cardinal means a loved one is near. A heartfelt sympathy, Mother's Day or birthday gift.",
     "When cardinals appear, angels are near.",
     ["cardinal wall art", "cardinal painting", "memorial gift", "sympathy gift", "forsythia art", "spring wall art",
      "red bird art", "yellow wall art", "oil painting print", "bird lover gift", "farmhouse decor", "canvas wall art", "remembrance gift"]),
    ("palomino-sunflower-field", "canvas",
     "Palomino Horse in Sunflower Field Canvas Wall Art, Golden Hour Oil Painting, Ranch Farmhouse Decor, Equestrian Gift",
     "A golden palomino with a flowing cream mane stands in a wide field of tall sunflowers as the evening sun glows over soft hills.",
     ("🌻", "GOLDEN HOUR", "Palomino gold, sunflower yellow and warm amber. Joyful, warm and free."),
     [("Palomino Horse", "golden coat, cream mane"), ("Sunflower Field", "tall, bright blooms"), ("Golden Light", "warm evening glow"), OIL],
     "Beautiful above a sofa, bed, fireplace or in an office.",
     ["Living rooms", "Bedrooms", "Offices", "Ranch homes", "Farmhouses", "Western decor"],
     "A cheerful gift for horse lovers, riders and sunflower fans. Matches our horses and sunflowers blanket.",
     "Chase the sun, ride free.",
     ["horse wall art", "palomino painting", "sunflower wall art", "horse painting", "equestrian gift", "horse lover gift",
      "ranch decor", "western wall art", "farmhouse decor", "golden hour art", "oil painting print", "canvas wall art", "country decor"]),
    ("great-blue-heron-marsh", "canvas",
     "Great Blue Heron in Misty Marsh Canvas Wall Art, Sunrise Wetland Oil Painting, Rustic Lake House Decor, Gift for Bird Watchers",
     "A great blue heron stands quietly among tall reeds and cattails in a misty marsh, with soft golden sunrise light on the water.",
     ("🌅", "STILL WATER, QUIET MORNING", "Heron blue, misty gold and reed green. Calm, serene and peaceful."),
     [("Great Blue Heron", "elegant and patient"), ("Misty Marsh", "reeds and cattails"), ("Sunrise Glow", "golden light on water"), OIL],
     "Calming above a sofa, desk, bed or in a sunroom.",
     ["Living rooms", "Offices", "Bedrooms", "Lake houses", "Cabins", "Coastal homes"],
     "A peaceful gift for bird watchers, nature lovers and lake house owners. Lovely for retirements and housewarmings.",
     "Be still and breathe.",
     ["heron wall art", "heron painting", "blue heron art", "marsh painting", "wetland art", "lake house decor",
      "bird wall art", "bird watcher gift", "cabin wall art", "nature lover gift", "oil painting print", "canvas wall art", "rustic decor"]),
    ("whitetail-buck-misty-forest", "canvas",
     "Whitetail Buck in Misty Forest Canvas Wall Art, Deer Oil Painting, Rustic Cabin Lodge Decor, Gift for Hunters",
     "A majestic whitetail buck with full antlers stands in a misty forest clearing, morning light streaming through tall trees onto ferns.",
     ("🦌", "MORNING IN THE WOODS", "Forest green, misty gold and earthy brown. Strong, calm and wild."),
     [("Whitetail Buck", "full antlers, proud stance"), ("Misty Forest", "light through tall trees"), ("Fern Clearing", "quiet and green"), OIL],
     "Great above a fireplace, desk or sofa, or in a den.",
     ["Cabins", "Dens", "Offices", "Living rooms", "Man caves", "Lodge decor"],
     "A perfect gift for hunters, outdoorsmen and wildlife lovers. Great for Father's Day, birthdays and retirements.",
     "Wild at heart.",
     ["deer wall art", "buck painting", "whitetail deer art", "deer painting", "gift for hunter", "cabin wall art",
      "lodge decor", "wildlife painting", "forest wall art", "fathers day gift", "man cave decor", "oil painting print", "canvas wall art"]),
    ("daffodils-enamel-pitcher", "canvas",
     "Daffodils in Enamel Pitcher Canvas Wall Art, Yellow Floral Still Life Oil Painting, Farmhouse Kitchen Decor, Mother's Day Gift",
     "A cheerful bouquet of yellow daffodils fills a white enamel pitcher with a blue rim, set on a rustic farmhouse table in soft window light.",
     ("🌼", "A POT OF SUNSHINE", "Daffodil yellow, enamel white and soft blue. Cheerful, fresh and homey."),
     [("Yellow Daffodils", "spring's happy flower"), ("Enamel Pitcher", "vintage farmhouse charm"), ("Window Light", "soft and warm"), OIL],
     "Bright in a kitchen, dining room, breakfast nook or entryway.",
     ["Kitchens", "Dining rooms", "Breakfast nooks", "Entryways", "Farmhouses", "Spring decor"],
     "A cheerful gift for moms, grandmas and flower lovers. Lovely for Mother's Day, Easter and housewarmings.",
     "Bloom with joy.",
     ["daffodil wall art", "daffodil painting", "floral still life", "yellow flower art", "farmhouse decor", "kitchen wall art",
      "mothers day gift", "spring wall art", "enamel pitcher art", "oil painting print", "gift for mom", "cottage decor", "canvas wall art"]),
    ("red-barn-apple-orchard", "canvas",
     "Red Barn and Apple Orchard Canvas Wall Art, Spring Blossom Landscape Oil Painting, Country Farmhouse Decor, Housewarming Gift",
     "A classic red barn stands beside a blooming apple orchard full of white and pink blossoms, with green grass and a split-rail fence.",
     ("🍎", "SPRING ON THE FARM", "Barn red, blossom pink and fresh green. Nostalgic, cheerful and calm."),
     [("Red Barn", "timeless country charm"), ("Apple Orchard", "white and pink blossoms"), ("Split-Rail Fence", "a rustic touch"), OIL],
     "Lovely above a sofa, mantel, dining table or in an entryway.",
     ["Living rooms", "Dining rooms", "Kitchens", "Entryways", "Farmhouses", "Country homes"],
     "A warm housewarming gift, and a sweet reminder of home for anyone who grew up on a farm.",
     "Home is where the barn is.",
     ["red barn wall art", "barn painting", "apple orchard art", "farm landscape", "country wall art", "farmhouse decor",
      "spring wall art", "landscape painting", "housewarming gift", "rustic wall art", "oil painting print", "canvas wall art", "country decor"]),
    ("cardinal-forsythia-branch", "pillow",
     "Cardinal Throw Pillow with Forsythia, Painted Red Bird Cushion, Yellow Spring Farmhouse Sofa Decor, Memorial Gift",
     "A bright red cardinal perches on a branch of sunny yellow forsythia, painted on a soft cream cushion.",
     ("❤️", "A SIGN OF SPRING", "Cardinal red, forsythia yellow and soft cream. Bright, hopeful and warm."),
     [("Red Cardinal", "a cherished symbol of love"), ("Forsythia Blooms", "spring's first sunshine"), ("Cream Background", "light and fresh"), BOTH],
     "Perfect on a sofa, armchair, bed or porch swing.",
     ["Living rooms", "Bedrooms", "Reading nooks", "Sunrooms", "Farmhouse homes", "Spring decor"],
     "A comforting sympathy, Mother's Day or birthday gift. Matches our cardinal forsythia canvas and blanket.",
     "Love never leaves us.",
     ["cardinal pillow", "cardinal gift", "memorial gift", "sympathy gift", "red bird pillow", "spring pillow",
      "farmhouse pillow", "yellow pillow", "cushion cover", "sofa pillow", "bird lover gift", "gift for mom", "throw pillow"]),
    ("corgi-puppy-sunflowers", "pillow",
     "Corgi Throw Pillow with Sunflowers, Painted Puppy Cushion, Cheerful Cottage Sofa Decor, Gift for Dog Moms",
     "A sweet Pembroke Welsh corgi puppy sits among bright sunflowers, painted on a soft cream cushion.",
     ("🐶", "SUNNY CORGI DAYS", "Corgi orange, sunflower yellow and soft cream. Happy, bright and cozy."),
     [("Corgi Puppy", "fluffy and full of joy"), ("Sunflowers", "bright summer blooms"), ("Cream Background", "light and fresh"), BOTH],
     "Perfect on a sofa, bed, reading chair or dog nook.",
     ["Living rooms", "Bedrooms", "Reading nooks", "Kids rooms", "Cottages", "Summer decor"],
     "A heartwarming gift for corgi owners, dog moms and dog lovers. Matches our corgis and sunflowers blanket.",
     "Life is better with a corgi.",
     ["corgi pillow", "corgi gift", "dog mom gift", "dog pillow", "puppy pillow", "dog lover gift",
      "sunflower pillow", "summer pillow", "cushion cover", "sofa pillow", "cottage decor", "pet lover gift", "throw pillow"]),
    ("holstein-calf-daisies", "pillow",
     "Cow Throw Pillow with Daisies, Painted Holstein Calf Cushion, Farmhouse Kitchen Decor, Homestead Gift",
     "A cute black and white Holstein calf rests among white daisies and little wildflowers, painted on a soft cream cushion.",
     ("🐄", "MOO-VELOUS MORNINGS", "Black and white, daisy cream and fresh green. Sweet, calm and homey."),
     [("Holstein Calf", "classic farm sweetheart"), ("White Daisies", "fresh farm flowers"), ("Cream Background", "light and bright"), BOTH],
     "Perfect on a sofa, bed, kitchen bench or porch chair.",
     ["Living rooms", "Bedrooms", "Kitchens", "Kids rooms", "Farmhouses", "Spring decor"],
     "A charming gift for cow lovers, farm fans and homesteaders. Matches our cows and daisies blanket.",
     "Udderly adorable.",
     ["cow pillow", "cow lover gift", "holstein decor", "farmhouse pillow", "farm animal decor", "daisy pillow",
      "spring pillow", "cushion cover", "sofa pillow", "kitchen decor", "homestead gift", "calf pillow", "throw pillow"]),
    ("squirrel-cherry-blossoms", "pillow",
     "Squirrel Throw Pillow with Cherry Blossoms, Painted Woodland Animal Cushion, Pink Spring Bedroom Decor, Nature Lover Gift",
     "A cute red squirrel sits on a branch of pink cherry blossoms holding an acorn, painted on a soft cream cushion.",
     ("🐿️", "SPRING SNACK BREAK", "Squirrel red, blossom pink and soft cream. Playful, sweet and fresh."),
     [("Red Squirrel", "fluffy tail, tiny acorn"), ("Cherry Blossoms", "soft pink spring blooms"), ("Cream Background", "light and calm"), BOTH],
     "Perfect on a bed, sofa, window seat or reading chair.",
     ["Bedrooms", "Living rooms", "Reading nooks", "Kids rooms", "Cottages", "Spring decor"],
     "A sweet gift for nature lovers, backyard bird and squirrel watchers, and woodland fans. Matches our squirrels blanket.",
     "Go nuts for spring.",
     ["squirrel pillow", "squirrel gift", "woodland pillow", "cherry blossom", "pink pillow", "spring pillow",
      "nature lover gift", "animal pillow", "cushion cover", "sofa pillow", "cottage decor", "cute animal decor", "throw pillow"]),
    ("tuxedo-cat-daisies", "pillow",
     "Tuxedo Cat Throw Pillow with Daisies, Painted Black and White Kitty Cushion, Cottage Sofa Decor, Gift for Mom",
     "A fluffy black and white tuxedo cat sits among white daisies, painted on a soft cream cushion.",
     ("🐱", "DAPPER IN DAISIES", "Tuxedo black, daisy white and soft green. Classic, sweet and cozy."),
     [("Tuxedo Cat", "always dressed to impress"), ("White Daisies", "fresh and simple"), ("Cream Background", "light and soft"), BOTH],
     "Perfect on a sofa, bed, window seat or reading chair.",
     ["Living rooms", "Bedrooms", "Window seats", "Reading nooks", "Cottages", "Spring decor"],
     "A lovely gift for cat moms, cat lovers and tuxedo cat owners. Matches our tuxedo cats and daisies blanket.",
     "Home is where the cat is.",
     ["tuxedo cat pillow", "cat pillow", "cat mom gift", "cat lover gift", "daisy pillow", "kitty decor",
      "spring pillow", "black white pillow", "cushion cover", "sofa pillow", "cottage decor", "pet lover gift", "throw pillow"]),
    ("palomino-horse-sunflowers", "pillow",
     "Palomino Horse Throw Pillow with Sunflowers, Painted Equestrian Cushion, Farmhouse Sofa Decor, Gift for Riders",
     "A golden palomino with a flowing cream mane is framed by bright sunflowers, painted on a soft cream cushion.",
     ("🌻", "SUNSHINE AND SADDLES", "Palomino gold, sunflower yellow and soft cream. Warm, cheerful and free."),
     [("Palomino Horse", "golden coat, cream mane"), ("Sunflowers", "bright summer blooms"), ("Cream Background", "light and warm"), BOTH],
     "Perfect on a sofa, bed, reading chair or barn-style bench.",
     ["Living rooms", "Bedrooms", "Kids rooms", "Ranch homes", "Farmhouses", "Western decor"],
     "A cheerful gift for horse lovers, riders and horse girls. Matches our palomino canvas and horses blanket.",
     "Happiness is a horse in the sun.",
     ["horse pillow", "palomino gift", "horse lover gift", "equestrian gift", "sunflower pillow", "horse girl gift",
      "western pillow", "farmhouse pillow", "cushion cover", "sofa pillow", "ranch decor", "country decor", "throw pillow"]),
]

BLANKETS = {
    "cardinals-forsythia": dict(
        title="Cardinal Blanket with Forsythia, Velveteen Plush Throw, Yellow Spring Farmhouse Sofa Decor, Memorial Gift",
        opener="Red cardinals perch and fly among sunny yellow forsythia sprigs and fresh green leaves on a soft cream velveteen throw.",
        mood=("❤️", "WRAPPED IN SUNSHINE", "Cardinal red, forsythia yellow and soft cream. Cozy, hopeful and bright."),
        love=[("Red Cardinals", "a cherished symbol of love"), ("Forsythia Blooms", "spring's first sunshine"), ("Cream Background", "light and fresh"), PLUSH],
        where="Perfect for the sofa, bed, a reading chair or porch evenings.",
        ideal=["Living rooms", "Bedrooms", "Reading nooks", "Sunrooms", "Farmhouse homes", "Spring decor"],
        gift="A comforting sympathy, Mother's Day or birthday gift. Matches our cardinal forsythia canvas and pillow.",
        closer="Love that stays close.",
        tags=["cardinal blanket", "cardinal gift", "memorial gift", "sympathy gift", "velveteen blanket", "red bird throw", "cozy throw", "plush blanket", "sofa blanket", "spring blanket", "yellow blanket", "gift for mom", "bird lover gift"]),
    "corgis-sunflowers": dict(
        title="Corgi Blanket with Sunflowers, Velveteen Plush Throw, Cheerful Cottage Sofa Decor, Gift for Dog Moms",
        opener="Corgis and puppies sit, run and nap among little sunflowers on a soft cream velveteen throw.",
        mood=("🐶", "CORGI SUNSHINE", "Corgi orange, sunflower yellow and soft cream. Happy, cozy and bright."),
        love=[("Corgis", "fluffy and full of joy"), ("Sunflowers", "bright summer blooms"), ("Cream Background", "light and bright"), PLUSH],
        where="Perfect for the sofa, the bed, a reading chair or snuggles with your pup.",
        ideal=["Living rooms", "Bedrooms", "Reading nooks", "Kids rooms", "Cottages", "Summer decor"],
        gift="A heartwarming gift for corgi owners, dog moms and dog lovers. Matches our corgi puppy pillow.",
        closer="Short legs, big hearts.",
        tags=["corgi blanket", "corgi gift", "dog blanket", "dog mom gift", "velveteen blanket", "dog lover gift", "cozy throw", "plush blanket", "sofa blanket", "puppy blanket", "sunflower blanket", "summer blanket", "pet lover gift"]),
    "cows-daisies": dict(
        title="Cow Blanket with Daisies, Velveteen Plush Throw, Farmhouse Bedroom Decor, Cute Homestead Gift",
        opener="Black and white Holstein cows and calves graze and rest among white daisies and wildflower sprigs on a soft cream velveteen throw.",
        mood=("🐄", "COWS IN THE DAISIES", "Black and white, daisy cream and fresh green. Sweet, calm and cozy."),
        love=[("Holstein Cows", "classic farm sweethearts"), ("White Daisies", "fresh farm flowers"), ("Cream Background", "light and bright"), PLUSH],
        where="Perfect for the sofa, bed, kids room or farmhouse porch.",
        ideal=["Living rooms", "Bedrooms", "Kids rooms", "Reading nooks", "Farmhouses", "Spring decor"],
        gift="A charming gift for cow lovers, farm fans and homesteaders. Matches our Holstein calf pillow.",
        closer="Snuggle in, moo-ve over.",
        tags=["cow blanket", "cow lover gift", "holstein throw", "velveteen blanket", "farm animal decor", "cozy throw", "plush blanket", "sofa blanket", "daisy blanket", "spring blanket", "farmhouse decor", "homestead gift", "cute cow gift"]),
    "squirrels-cherry-blossoms": dict(
        title="Squirrel Blanket with Cherry Blossoms, Velveteen Plush Throw, Pink Woodland Bedroom Decor, Nature Lover Gift",
        opener="Cute red squirrels sit, nibble acorns and leap among pink cherry blossom sprigs on a soft cream velveteen throw.",
        mood=("🐿️", "BLOSSOMS AND ACORNS", "Squirrel red, blossom pink and soft cream. Playful, sweet and cozy."),
        love=[("Red Squirrels", "fluffy tails, tiny acorns"), ("Cherry Blossoms", "soft pink spring blooms"), ("Cream Background", "light and calm"), PLUSH],
        where="Perfect for the bed, sofa, a reading nook or movie nights.",
        ideal=["Bedrooms", "Living rooms", "Kids rooms", "Reading nooks", "Cottages", "Spring decor"],
        gift="A sweet gift for nature lovers, backyard wildlife fans and woodland lovers. Matches our squirrel pillow.",
        closer="Cozy as a squirrel's nest.",
        tags=["squirrel blanket", "squirrel gift", "woodland throw", "velveteen blanket", "cherry blossom", "pink blanket", "nature lover gift", "cozy throw", "plush blanket", "sofa blanket", "spring blanket", "animal blanket", "cottage decor"]),
    "tuxedo-cats-daisies": dict(
        title="Tuxedo Cat Blanket with Daisies, Velveteen Plush Throw, Cottage Sofa Decor, Gift for Kitty Moms",
        opener="Black and white tuxedo cats sit, nap and stretch among white daisies and buds on a soft cream velveteen throw.",
        mood=("🐱", "DAISIES AND PURRS", "Tuxedo black, daisy white and soft green. Classic, cozy and sweet."),
        love=[("Tuxedo Cats", "always dressed to impress"), ("White Daisies", "fresh and simple"), ("Cream Background", "light and soft"), PLUSH],
        where="Perfect for the sofa, bed, window seat or a cat nap of your own.",
        ideal=["Living rooms", "Bedrooms", "Window seats", "Reading nooks", "Cottages", "Spring decor"],
        gift="A lovely gift for cat moms, cat lovers and tuxedo cat owners. Matches our tuxedo cat pillow.",
        closer="Curl up like a cat.",
        tags=["cat blanket", "tuxedo cat gift", "cat mom gift", "cat lover gift", "velveteen blanket", "daisy blanket", "cozy throw", "plush blanket", "sofa blanket", "black white throw", "spring blanket", "kitty decor", "pet lover gift"]),
    "horses-sunflowers": dict(
        title="Horse Blanket with Sunflowers, Velveteen Plush Throw, Farmhouse Ranch Bedroom Decor, Gift for Equestrians",
        opener="Palomino, chestnut and bay horses stand and trot among little sunflowers on a soft cream velveteen throw.",
        mood=("🌻", "SUNFLOWER RANCH", "Palomino gold, sunflower yellow and soft cream. Warm, cheerful and free."),
        love=[("Horses", "three colors, full of grace"), ("Sunflowers", "bright summer blooms"), ("Cream Background", "light and warm"), PLUSH],
        where="Perfect for the bed, sofa, a ranch house or a horse girl's room.",
        ideal=["Bedrooms", "Living rooms", "Kids rooms", "Ranch homes", "Farmhouses", "Western decor"],
        gift="A cheerful gift for horse lovers, riders and horse girls. Matches our palomino canvas and pillow.",
        closer="Happiness is a horse in bloom.",
        tags=["horse blanket", "horse lover gift", "equestrian gift", "velveteen blanket", "sunflower blanket", "horse girl gift", "cozy throw", "plush blanket", "sofa blanket", "western blanket", "summer blanket", "ranch decor", "country decor"]),
}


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
    json.dump(out, open(f"{REPO}/listings/batch14.json", "w"), ensure_ascii=False, indent=1)
    print(len(out), "items", [len(v["title"]) for v in out.values()])
    for p in problems:
        print("PROBLEM", p)

"""Copy for batch21 (26 Dec 2026): 6 canvases, 6 pillows, 6 blankets -> listings/batch21.json
Theme: spring/summer; cardinal crabapple, haflinger, basset hound, ragdoll cat, baby otter, indigo bunting; matching sets."""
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
    ("cardinal-crabapple-spring", "canvas",
     "Cardinal on Crabapple Blossom Branch Canvas Wall Art, Spring Red Bird Oil Painting, Memorial Gift, Farmhouse Decor",
     "A bright red cardinal perches on a branch heavy with pink crabapple blossoms against a soft, misty spring sky.",
     ("❤️", "BLOSSOM VISITOR", "Cardinal red, blossom pink and soft sky blue. Hopeful, gentle and warm."),
     [("Northern Cardinal", "a beloved symbol of hope"), ("Crabapple Blossoms", "rosy spring petals"), ("Misty Sky", "soft and dreamy"), OIL],
     "Lovely above a sofa, bed, mantel or breakfast table.",
     ["Living rooms", "Bedrooms", "Entryways", "Kitchens", "Farmhouse homes", "Spring decor"],
     "Many believe a cardinal means a loved one is near. A heartfelt sympathy, Mother's Day or birthday gift. Matches our cardinal crabapple pillow and blanket.",
     "When cardinals appear, angels are near.",
     ["cardinal wall art", "cardinal painting", "memorial gift", "sympathy gift", "blossom wall art", "spring wall art",
      "red bird art", "pink floral art", "oil painting print", "bird lover gift", "farmhouse decor", "canvas wall art", "remembrance gift"]),
    ("haflinger-horse-dandelion-meadow", "canvas",
     "Haflinger Horse in Dandelion Meadow Canvas Wall Art, Golden Pony Oil Painting, Equestrian Gift, Farmhouse Living Room Decor",
     "A golden Haflinger horse with a flowing flaxen mane grazes in a bright spring meadow full of yellow dandelions, with soft hills behind.",
     ("🐴", "GOLDEN MEADOW", "Chestnut gold, dandelion yellow and fresh green. Sunny, calm and hopeful."),
     [("Haflinger Horse", "golden coat, flaxen mane"), ("Dandelion Meadow", "sunny spring field"), ("Soft Hills", "peaceful countryside"), OIL],
     "Beautiful above a sofa, bed, fireplace or in an office.",
     ["Living rooms", "Bedrooms", "Offices", "Farmhouses", "Country homes", "Equestrian homes"],
     "A sunny gift for horse lovers, riders and Mother's Day. Matches our Haflinger pillow and blanket.",
     "Bloom where you graze.",
     ["horse wall art", "haflinger art", "horse painting", "equestrian gift", "horse lover gift", "meadow wall art",
      "spring wall art", "farmhouse decor", "gift for mom", "country decor", "oil painting print", "canvas wall art", "pony wall art"]),
    ("irises-stoneware-pitcher", "canvas",
     "Purple Irises in Stoneware Pitcher Canvas Wall Art, Floral Still Life Oil Painting, Farmhouse Kitchen Decor, Mother's Day Gift",
     "Tall purple and white irises rise from an old gray stoneware pitcher on a wooden table in soft morning window light.",
     ("💜", "IRIS BOUQUET", "Iris purple, stoneware gray and warm wood. Elegant, calm and fresh."),
     [("Bearded Irises", "ruffled purple petals"), ("Stoneware Pitcher", "rustic vintage charm"), ("Window Light", "soft and golden"), OIL],
     "Lovely in a kitchen, dining room, entryway or above a bed.",
     ["Kitchens", "Dining rooms", "Entryways", "Bedrooms", "Farmhouses", "Spring decor"],
     "A sweet Mother's Day, birthday or housewarming gift for gardeners and flower lovers.",
     "Grow with grace.",
     ["iris wall art", "floral painting", "purple wall art", "still life art", "floral wall art", "farmhouse decor",
      "kitchen wall art", "spring wall art", "gift for mom", "flower lover gift", "oil painting print", "canvas wall art", "stoneware art"]),
    ("farmhouse-porch-hollyhocks", "canvas",
     "White Farmhouse Porch with Hollyhocks Canvas Wall Art, Country Cottage Oil Painting, Rustic Decor, Housewarming Gift",
     "Tall pink and red hollyhocks bloom beside a white farmhouse porch with rocking chairs and a picket fence in warm afternoon light.",
     ("🏡", "FRONT PORCH", "Hollyhock pink, porch white and garden green. Nostalgic, warm and welcoming."),
     [("Hollyhocks", "tall cottage blooms"), ("White Porch", "rocking chairs and charm"), ("Picket Fence", "classic country welcome"), OIL],
     "Beautiful above a sofa, fireplace, entry table or in a hallway.",
     ["Living rooms", "Entryways", "Hallways", "Bedrooms", "Farmhouses", "Country homes"],
     "A warm housewarming, new home or retirement gift for anyone who loves porch life.",
     "Welcome home, stay a while.",
     ["farmhouse wall art", "hollyhock art", "porch painting", "farmhouse decor", "country wall art", "cottage wall art",
      "summer wall art", "rustic wall art", "housewarming gift", "new home gift", "oil painting print", "canvas wall art", "garden wall art"]),
    ("osprey-mountain-lake", "canvas",
     "Osprey over Mountain Lake Canvas Wall Art, Bird of Prey Oil Painting, Rustic Lodge Decor, Gift for Fishermen",
     "An osprey glides low over a calm mountain lake at dawn, with pine-covered shores and soft mist on the water.",
     ("🦅", "DAWN HUNTER", "Lake blue, pine green and soft dawn gold. Bold, calm and wild."),
     [("Osprey", "sharp eyes, wide wings"), ("Mountain Lake", "glassy morning water"), ("Pine Shores", "misty and peaceful"), OIL],
     "Striking above a sofa, fireplace, desk or in a den.",
     ["Living rooms", "Dens", "Offices", "Cabins", "Lodges", "Lake houses"],
     "A great gift for fishermen, bird watchers and lake lovers. Perfect for Father's Day.",
     "Rise early, fly free.",
     ["osprey wall art", "bird of prey art", "wildlife art", "lake painting", "lodge decor", "cabin wall art",
      "lake house decor", "rustic wall art", "nature lover gift", "fisherman gift", "oil painting print", "canvas wall art", "rustic decor"]),
    ("bison-prairie-sunrise", "canvas",
     "Bison on Prairie at Sunrise Canvas Wall Art, Buffalo Oil Painting, Western Lodge Decor, Gift for Him",
     "A mighty bison stands in tall golden prairie grass as the sun rises over distant blue hills and a wide open sky.",
     ("🦬", "PRAIRIE DAWN", "Bison brown, prairie gold and sunrise peach. Strong, calm and timeless."),
     [("American Bison", "strong and steady"), ("Golden Prairie", "tall swaying grass"), ("Sunrise Sky", "warm and wide"), OIL],
     "Striking above a sofa, fireplace, desk or in a den.",
     ["Living rooms", "Dens", "Offices", "Cabins", "Ranch homes", "Lodges"],
     "A great gift for ranchers, hunters and western decor fans. Perfect for Father's Day.",
     "Stand strong.",
     ["bison wall art", "buffalo art", "wildlife art", "bison painting", "western decor", "lodge decor",
      "cabin wall art", "prairie wall art", "ranch decor", "gift for him", "oil painting print", "canvas wall art", "rustic decor"]),
    ("cardinal-crabapple-blossoms", "pillow",
     "Cardinal Throw Pillow with Crabapple Blossoms, Painted Red Bird Cushion, Pink Spring Farmhouse Sofa Decor, Memorial Gift",
     "A bright red cardinal perches among pink crabapple blossoms, painted on a soft cream cushion.",
     ("❤️", "BLOSSOM AND HOPE", "Cardinal red, blossom pink and soft cream. Gentle, hopeful and warm."),
     [("Red Cardinal", "a cherished symbol of love"), ("Crabapple Blossoms", "rosy spring petals"), ("Cream Background", "light and fresh"), BOTH],
     "Perfect on a sofa, armchair, bed or porch swing.",
     ["Living rooms", "Bedrooms", "Reading nooks", "Sunrooms", "Farmhouse homes", "Spring decor"],
     "A comforting sympathy, Mother's Day or birthday gift. Matches our cardinal crabapple canvas and cardinal blanket.",
     "Love never leaves us.",
     ["cardinal pillow", "cardinal gift", "memorial gift", "sympathy gift", "red bird pillow", "spring pillow",
      "farmhouse pillow", "pink pillow", "cushion cover", "sofa pillow", "bird lover gift", "gift for mom", "throw pillow"]),
    ("haflinger-horse-dandelions", "pillow",
     "Haflinger Horse Throw Pillow with Dandelions, Painted Golden Pony Cushion, Spring Farmhouse Sofa Decor, Equestrian Gift",
     "A golden Haflinger horse with a flaxen mane stands among yellow dandelions, painted on a soft cream cushion.",
     ("🐴", "GOLDEN PONY", "Chestnut gold, dandelion yellow and soft cream. Sunny, gentle and cozy."),
     [("Haflinger Horse", "golden coat, flaxen mane"), ("Dandelions", "bright wish flowers"), ("Cream Background", "light and fresh"), BOTH],
     "Perfect on a sofa, bed, reading chair or in a kids room.",
     ["Living rooms", "Bedrooms", "Kids rooms", "Reading nooks", "Farmhouses", "Spring decor"],
     "A sunny gift for horse lovers, horse girls and riders. Matches our Haflinger meadow canvas and Haflinger blanket.",
     "Make a wish and ride.",
     ["horse pillow", "haflinger pillow", "horse lover gift", "equestrian gift", "horse girl gift", "dandelion pillow",
      "farmhouse pillow", "cushion cover", "sofa pillow", "yellow pillow", "spring pillow", "country decor", "throw pillow"]),
    ("basset-hound-sweet-peas", "pillow",
     "Basset Hound Throw Pillow with Sweet Peas, Painted Puppy Cushion, Pastel Cottage Sofa Decor, Gift for Dog Moms",
     "A sweet tricolor basset hound with long ears sits among pastel pink and lavender sweet peas, painted on a soft cream cushion.",
     ("🐶", "SWEET HOUND", "Tricolor brown, sweet pea pink and soft cream. Sweet, loyal and cozy."),
     [("Basset Hound", "long ears, kind eyes"), ("Sweet Peas", "pastel ruffled blooms"), ("Cream Background", "light and fresh"), BOTH],
     "Perfect on a sofa, bed, reading chair or dog nook.",
     ["Living rooms", "Bedrooms", "Reading nooks", "Farmhouses", "Cottages", "Spring decor"],
     "A heartwarming gift for basset owners, dog moms and dog lovers. Matches our basset hounds and sweet peas blanket.",
     "Home is where my hound is.",
     ["basset hound gift", "basset pillow", "dog mom gift", "dog pillow", "hound dog decor", "dog lover gift",
      "sweet pea pillow", "pastel pillow", "cushion cover", "sofa pillow", "cottage decor", "pet lover gift", "throw pillow"]),
    ("ragdoll-cat-irises", "pillow",
     "Ragdoll Cat Throw Pillow with Purple Irises, Painted Blue Eyed Kitty Cushion, Cottage Sofa Decor, Gift for Feline Lovers",
     "A fluffy cream and seal point Ragdoll cat with bright blue eyes sits among purple irises, painted on a soft cream cushion.",
     ("🐱", "IRIS GARDEN PURRS", "Seal brown, iris purple and soft cream. Sweet, elegant and cozy."),
     [("Ragdoll Cat", "fluffy coat, blue eyes"), ("Purple Irises", "ruffled garden blooms"), ("Cream Background", "light and fresh"), BOTH],
     "Perfect on a sofa, bed, window seat or reading chair.",
     ["Living rooms", "Bedrooms", "Window seats", "Reading nooks", "Cottages", "Spring decor"],
     "A lovely gift for cat moms, cat lovers and Ragdoll owners. Matches our Ragdoll cats and irises blanket.",
     "Purrfectly in bloom.",
     ["cat pillow", "ragdoll cat pillow", "cat mom gift", "cat lover gift", "kitty pillow", "iris pillow",
      "purple pillow", "ragdoll gift", "cushion cover", "sofa pillow", "cottage decor", "pet lover gift", "throw pillow"]),
    ("baby-otter-water-lilies", "pillow",
     "Baby Otter Throw Pillow with Water Lilies, Painted River Animal Cushion, Cute Lake House Sofa Decor, Nature Lover Gift",
     "A sweet baby otter floats on its back among pink water lilies and green lily pads, painted on a soft cream cushion.",
     ("🦦", "LILY POND", "Otter brown, lily pink and soft cream. Cute, playful and cozy."),
     [("Baby Otter", "fluffy and playful"), ("Water Lilies", "pink pond blooms"), ("Cream Background", "light and fresh"), BOTH],
     "Perfect on a sofa, bed, kids room or lake house chair.",
     ["Living rooms", "Bedrooms", "Kids rooms", "Nurseries", "Lake houses", "Spring decor"],
     "A charming gift for nature lovers, otter fans and lake lovers. Matches our baby otters and water lilies blanket.",
     "Go with the flow.",
     ["otter pillow", "baby otter gift", "water lily pillow", "lake house decor", "nature lover gift", "animal pillow",
      "pink pillow", "spring pillow", "cushion cover", "sofa pillow", "cottage decor", "nursery decor", "throw pillow"]),
    ("indigo-bunting-black-eyed-susans", "pillow",
     "Indigo Bunting Throw Pillow with Black Eyed Susans, Painted Bluebird Cushion, Summer Farmhouse Sofa Decor, Bird Lover Gift",
     "A vivid indigo bunting perches among golden black eyed Susan flowers, painted on a soft cream cushion.",
     ("🐦", "SUMMER SONG", "Indigo blue, golden yellow and soft cream. Bright, cheerful and cozy."),
     [("Indigo Bunting", "brilliant blue feathers"), ("Black Eyed Susans", "golden summer blooms"), ("Cream Background", "light and fresh"), BOTH],
     "Perfect on a sofa, bed, porch swing or sunroom chair.",
     ["Living rooms", "Bedrooms", "Sunrooms", "Porches", "Farmhouses", "Summer decor"],
     "A sweet gift for bird watchers, gardeners and nature lovers. Matches our indigo buntings and black eyed Susans blanket.",
     "Sing your own song.",
     ["indigo bunting", "bird pillow", "bird lover gift", "songbird decor", "black eyed susan", "garden pillow",
      "nature lover gift", "blue pillow", "cushion cover", "sofa pillow", "farmhouse pillow", "summer pillow", "throw pillow"]),
]

BLANKETS = {
    "cardinals-crabapple-blossoms": dict(
        title="Cardinal Blanket with Crabapple Blossoms, Velveteen Plush Throw, Pink Spring Farmhouse Sofa Decor, Memorial Gift",
        opener="Red cardinals perch and fly among pink crabapple blossom sprigs on a soft cream velveteen throw.",
        mood=("❤️", "WRAPPED IN BLOSSOMS", "Cardinal red, blossom pink and soft cream. Cozy, hopeful and gentle."),
        love=[("Red Cardinals", "a cherished symbol of love"), ("Crabapple Blossoms", "rosy spring petals"), ("Cream Background", "light and fresh"), PLUSH],
        where="Perfect for the sofa, bed, a reading chair or porch evenings.",
        ideal=["Living rooms", "Bedrooms", "Reading nooks", "Sunrooms", "Farmhouse homes", "Spring decor"],
        gift="A comforting sympathy, Mother's Day or birthday gift. Matches our cardinal crabapple pillow and canvas.",
        closer="Love that stays close.",
        tags=["cardinal blanket", "cardinal gift", "memorial gift", "sympathy gift", "velveteen blanket", "red bird throw", "cozy throw", "plush blanket", "sofa blanket", "spring blanket", "pink blanket", "gift for mom", "bird lover gift"]),
    "haflinger-horses-dandelions": dict(
        title="Haflinger Horse Blanket with Dandelions, Velveteen Plush Throw, Golden Pony Farmhouse Decor, Gift for Equestrians",
        opener="Golden Haflinger horses stand, trot and graze among yellow dandelion sprigs on a soft cream velveteen throw.",
        mood=("🐴", "GOLDEN PONIES", "Chestnut gold, dandelion yellow and soft cream. Sunny, gentle and cozy."),
        love=[("Haflinger Horses", "golden coats, flaxen manes"), ("Dandelions", "bright wish flowers"), ("Cream Background", "light and warm"), PLUSH],
        where="Perfect for the bed, sofa, a kids room or a horse girl's room.",
        ideal=["Bedrooms", "Living rooms", "Kids rooms", "Reading nooks", "Farmhouses", "Spring decor"],
        gift="A sunny gift for horse lovers, horse girls and riders. Matches our Haflinger pillow and meadow canvas.",
        closer="Run wild, rest cozy.",
        tags=["horse blanket", "haflinger blanket", "horse lover gift", "equestrian gift", "horse girl gift", "velveteen blanket", "cozy throw", "plush blanket", "sofa blanket", "yellow blanket", "dandelion blanket", "country decor", "spring blanket"]),
    "basset-hounds-sweet-peas": dict(
        title="Basset Hound Blanket with Sweet Peas, Velveteen Plush Throw, Pastel Puppy Cottage Decor, Gift for Dog Moms",
        opener="Sweet tricolor basset hounds sit, nap and sniff among pastel sweet pea sprigs on a soft cream velveteen throw.",
        mood=("🐶", "HOUNDS IN BLOOM", "Tricolor brown, sweet pea pink and soft cream. Sweet, loyal and cozy."),
        love=[("Basset Hounds", "long ears, kind eyes"), ("Sweet Peas", "pastel ruffled blooms"), ("Cream Background", "light and bright"), PLUSH],
        where="Perfect for the sofa, the bed, a reading chair or snuggles with your pup.",
        ideal=["Living rooms", "Bedrooms", "Reading nooks", "Farmhouses", "Cottages", "Spring decor"],
        gift="A heartwarming gift for basset owners, dog moms and dog lovers. Matches our basset hound pillow.",
        closer="Snuggles and floppy ears.",
        tags=["basset hound gift", "basset blanket", "dog blanket", "dog mom gift", "velveteen blanket", "dog lover gift", "cozy throw", "plush blanket", "sofa blanket", "sweet pea blanket", "hound dog decor", "pastel blanket", "pet lover gift"]),
    "ragdoll-cats-irises": dict(
        title="Ragdoll Cat Blanket with Purple Irises, Velveteen Plush Throw, Blue Eyed Kitty Cottage Decor, Gift for Feline Lovers",
        opener="Fluffy Ragdoll cats sit, nap and stretch among purple iris sprigs on a soft cream velveteen throw.",
        mood=("🐱", "IRIS GARDEN CAT NAP", "Seal brown, iris purple and soft cream. Sweet, elegant and cozy."),
        love=[("Ragdoll Cats", "fluffy coats, blue eyes"), ("Purple Irises", "ruffled garden blooms"), ("Cream Background", "light and soft"), PLUSH],
        where="Perfect for the sofa, bed, window seat or a cat nap of your own.",
        ideal=["Living rooms", "Bedrooms", "Window seats", "Reading nooks", "Cottages", "Spring decor"],
        gift="A lovely gift for cat moms, cat lovers and Ragdoll owners. Matches our Ragdoll cat pillow.",
        closer="Curl up like a cat.",
        tags=["cat blanket", "ragdoll cat gift", "cat mom gift", "cat lover gift", "velveteen blanket", "iris blanket", "cozy throw", "plush blanket", "sofa blanket", "purple blanket", "spring blanket", "kitty decor", "pet lover gift"]),
    "baby-otters-water-lilies": dict(
        title="Baby Otter Blanket with Water Lilies, Velveteen Plush Throw, Cute Lake House Nursery Decor, Nature Lover Gift",
        opener="Sweet baby otters float, swim and play among pink water lilies and lily pads on a soft cream velveteen throw.",
        mood=("🦦", "LILY POND", "Otter brown, lily pink and soft cream. Cute, playful and cozy."),
        love=[("Baby Otters", "fluffy and playful"), ("Water Lilies", "pink pond blooms"), ("Cream Background", "light and bright"), PLUSH],
        where="Perfect for the sofa, bed, kids room or a nursery.",
        ideal=["Living rooms", "Bedrooms", "Kids rooms", "Nurseries", "Lake houses", "Spring decor"],
        gift="A charming gift for nature lovers, otter fans and lake lovers. Matches our baby otter pillow.",
        closer="Float through the day.",
        tags=["otter blanket", "baby otter gift", "water lily blanket", "lake house decor", "velveteen blanket", "nature lover gift", "cozy throw", "plush blanket", "sofa blanket", "pink blanket", "spring blanket", "nursery blanket", "kids room decor"]),
    "indigo-buntings-black-eyed-susans": dict(
        title="Indigo Bunting Blanket with Black Eyed Susans, Velveteen Plush Throw, Songbird Farmhouse Sofa Decor, Bird Lover Gift",
        opener="Vivid indigo buntings perch and flutter among golden black eyed Susan sprigs on a soft cream velveteen throw.",
        mood=("🐦", "SUMMER SONG", "Indigo blue, golden yellow and soft cream. Bright, cheerful and cozy."),
        love=[("Indigo Buntings", "brilliant blue feathers"), ("Black Eyed Susans", "golden summer blooms"), ("Cream Background", "light and bright"), PLUSH],
        where="Perfect for the sofa, bed, porch swing or a sunroom chair.",
        ideal=["Living rooms", "Bedrooms", "Sunrooms", "Porches", "Farmhouses", "Summer decor"],
        gift="A sweet gift for bird watchers, gardeners and nature lovers. Matches our indigo bunting pillow.",
        closer="Wrapped in song.",
        tags=["indigo bunting", "bird blanket", "bird lover gift", "songbird decor", "velveteen blanket", "black eyed susan", "cozy throw", "plush blanket", "sofa blanket", "blue blanket", "summer blanket", "nature lover gift", "gardener gift"]),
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
    json.dump(out, open(f"{REPO}/listings/batch21.json", "w"), ensure_ascii=False, indent=1)
    print(len(out), "items", [len(v["title"]) for v in out.values()])
    for p in problems:
        print("PROBLEM", p)

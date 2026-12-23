"""Copy for batch18 (23 Dec 2026): 6 canvases, 6 pillows, 6 blankets -> listings/batch18.json
Theme: spring; cardinal wisteria, pinto horse daisies, aussie, black cat, raccoon, wren; matching sets."""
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
    ("cardinal-wisteria-spring", "canvas",
     "Cardinal on Wisteria Branch Canvas Wall Art, Spring Red Bird Oil Painting, Memorial Gift, Purple Farmhouse Living Room Decor",
     "A bright red cardinal perches among hanging lavender wisteria blossoms, with a soft green spring garden glowing behind.",
     ("❤️", "WISTERIA SEASON", "Cardinal red, wisteria lavender and soft green. Gentle, hopeful and fresh."),
     [("Northern Cardinal", "a beloved symbol of hope"), ("Wisteria", "cascading lavender blooms"), ("Spring Garden", "soft and dreamy"), OIL],
     "Lovely above a sofa, bed, mantel or breakfast table.",
     ["Living rooms", "Bedrooms", "Entryways", "Dining rooms", "Farmhouse homes", "Spring decor"],
     "Many believe a cardinal means a loved one is near. A heartfelt sympathy, Mother's Day or birthday gift. Matches our cardinal wisteria pillow and blanket.",
     "When cardinals appear, angels are near.",
     ["cardinal wall art", "cardinal painting", "memorial gift", "sympathy gift", "wisteria wall art", "spring wall art",
      "red bird art", "purple wall art", "oil painting print", "bird lover gift", "farmhouse decor", "canvas wall art", "remembrance gift"]),
    ("pinto-horse-daisy-meadow", "canvas",
     "Pinto Horse in Daisy Meadow Canvas Wall Art, Paint Pony Oil Painting, Equestrian Gift, Spring Farmhouse Living Room Decor",
     "A brown and white pinto horse grazes in a green meadow full of white daisies, with soft hills and a bright spring sky behind.",
     ("🐴", "DAISY PASTURE", "Chestnut brown, daisy white and meadow green. Bright, gentle and free."),
     [("Pinto Horse", "bold brown and white patches"), ("Daisy Meadow", "a field of white blooms"), ("Spring Sky", "light and peaceful"), OIL],
     "Beautiful above a sofa, bed, fireplace or in an office.",
     ["Living rooms", "Bedrooms", "Offices", "Farmhouses", "Country homes", "Equestrian homes"],
     "A cheerful gift for horse lovers, riders and barn owners. Matches our pinto horse pillow and blanket.",
     "Wild hearts run free.",
     ["horse wall art", "pinto horse art", "paint horse art", "horse painting", "equestrian gift", "horse lover gift",
      "meadow wall art", "spring wall art", "farmhouse decor", "daisy wall art", "oil painting print", "canvas wall art", "country decor"]),
    ("daisies-blue-stoneware-crock", "canvas",
     "White Daisies in Blue Stoneware Crock Canvas Wall Art, Floral Still Life Oil Painting, Farmhouse Kitchen Decor, Mother's Day Gift",
     "A generous bunch of white daisies with sunny yellow centers fills an old blue and cream stoneware crock on a wooden table.",
     ("🌼", "FARMHOUSE TABLE", "Daisy white, cobalt blue and warm wood. Fresh, simple and homey."),
     [("White Daisies", "sunny yellow centers"), ("Stoneware Crock", "vintage farmhouse charm"), ("Soft Light", "warm and calm"), OIL],
     "Lovely in a kitchen, dining room, entryway or above a bed.",
     ["Kitchens", "Dining rooms", "Entryways", "Bedrooms", "Farmhouses", "Spring decor"],
     "A sweet Mother's Day, birthday or housewarming gift for gardeners and flower lovers.",
     "Grow where you are planted.",
     ["daisy wall art", "floral painting", "daisy painting", "still life art", "floral wall art", "farmhouse decor",
      "kitchen wall art", "spring wall art", "gift for mom", "flower lover gift", "oil painting print", "canvas wall art", "blue wall art"]),
    ("stone-cottage-spring-garden", "canvas",
     "Stone Cottage with Spring Garden Canvas Wall Art, English Countryside Oil Painting, Rustic Floral Decor, Housewarming Gift",
     "An old stone cottage with a climbing rose sits behind a garden of tulips, foxgloves and forget-me-nots in warm spring light.",
     ("🏡", "COTTAGE GARDEN", "Stone gray, tulip pink and garden green. Cozy, nostalgic and calm."),
     [("Stone Cottage", "old-world country charm"), ("Spring Garden", "tulips, foxgloves and forget-me-nots"), ("Warm Light", "a gentle afternoon glow"), OIL],
     "Beautiful above a sofa, fireplace, desk or in a hallway.",
     ["Living rooms", "Offices", "Hallways", "Bedrooms", "Cottages", "Country homes"],
     "A warm housewarming or retirement gift for gardeners and anyone who loves the countryside.",
     "Bloom where you are home.",
     ["cottage wall art", "landscape painting", "spring wall art", "garden wall art", "english cottage art", "cottage decor",
      "country wall art", "flower garden art", "housewarming gift", "gardener gift", "oil painting print", "canvas wall art", "farmhouse decor"]),
    ("wood-duck-spring-pond", "canvas",
     "Wood Duck on Spring Pond Canvas Wall Art, Waterfowl Oil Painting, Rustic Lodge Decor, Gift for Hunters",
     "A colorful drake wood duck glides across a calm pond, with green reeds, soft reflections and misty trees behind.",
     ("🦆", "STILL WATERS", "Emerald, chestnut and soft pond blue. Calm, wild and rich."),
     [("Wood Duck", "jewel-toned plumage"), ("Spring Pond", "reeds and soft reflections"), ("Misty Trees", "quiet morning air"), OIL],
     "Striking above a sofa, fireplace, desk or in a den.",
     ["Living rooms", "Dens", "Offices", "Cabins", "Lodges", "Lake houses"],
     "A great gift for duck hunters, bird lovers and outdoorsmen. Perfect for Father's Day.",
     "Quiet water, full heart.",
     ["wood duck art", "duck wall art", "duck painting", "waterfowl art", "duck hunter gift", "lodge decor",
      "cabin wall art", "bird wall art", "outdoorsman gift", "pond wall art", "oil painting print", "canvas wall art", "rustic decor"]),
    ("gray-wolf-misty-pines", "canvas",
     "Gray Wolf in Misty Pines Canvas Wall Art, Wildlife Oil Painting, Rustic Lodge Decor, Gift for Nature Lovers",
     "A gray wolf stands on a mossy rise in a quiet pine forest, with soft morning mist drifting through the trees.",
     ("🐺", "FOREST SPIRIT", "Silver gray, pine green and misty blue. Wild, calm and strong."),
     [("Gray Wolf", "watchful and noble"), ("Pine Forest", "tall evergreens"), ("Morning Mist", "soft and mysterious"), OIL],
     "Striking above a sofa, fireplace, desk or bed.",
     ["Living rooms", "Dens", "Offices", "Cabins", "Lake houses", "Lodges"],
     "A great gift for wolf lovers, hikers and outdoorsmen. Lovely for a cabin or housewarming.",
     "Stay wild at heart.",
     ["wolf wall art", "wolf painting", "gray wolf art", "wildlife art", "forest wall art", "lodge decor",
      "cabin wall art", "pine forest art", "nature lover gift", "wolf lover gift", "oil painting print", "canvas wall art", "rustic decor"]),
    ("cardinal-wisteria-branch", "pillow",
     "Cardinal Throw Pillow with Wisteria, Painted Red Bird Cushion, Purple Spring Farmhouse Sofa Decor, Memorial Gift",
     "A bright red cardinal perches among hanging lavender wisteria blossoms, painted on a soft cream cushion.",
     ("❤️", "WISTERIA AND LOVE", "Cardinal red, wisteria lavender and soft cream. Gentle, hopeful and warm."),
     [("Red Cardinal", "a cherished symbol of love"), ("Wisteria", "cascading lavender blooms"), ("Cream Background", "light and fresh"), BOTH],
     "Perfect on a sofa, armchair, bed or porch swing.",
     ["Living rooms", "Bedrooms", "Reading nooks", "Sunrooms", "Farmhouse homes", "Spring decor"],
     "A comforting sympathy, Mother's Day or birthday gift. Matches our cardinal wisteria canvas and blanket.",
     "Love never leaves us.",
     ["cardinal pillow", "cardinal gift", "memorial gift", "sympathy gift", "red bird pillow", "spring pillow",
      "farmhouse pillow", "purple pillow", "cushion cover", "sofa pillow", "bird lover gift", "gift for mom", "throw pillow"]),
    ("pinto-horse-daisies", "pillow",
     "Pinto Horse Throw Pillow with Daisies, Painted Equine Cushion, Farmhouse Sofa Decor, Equestrian Gift for Riders",
     "A brown and white pinto horse stands among white daisies and green grass, painted on a soft cream cushion.",
     ("🐴", "DAISY PASTURE", "Chestnut brown, daisy white and soft cream. Bright, gentle and cozy."),
     [("Pinto Horse", "bold brown and white patches"), ("White Daisies", "sunny little blooms"), ("Cream Background", "light and fresh"), BOTH],
     "Perfect on a sofa, bed, reading chair or in a horse girl's room.",
     ["Living rooms", "Bedrooms", "Kids rooms", "Farmhouses", "Country homes", "Spring decor"],
     "A cheerful gift for horse lovers, riders and horse girls. Matches our pinto horse canvas and blanket.",
     "Happiness is a horse in bloom.",
     ["horse pillow", "horse lover gift", "equestrian gift", "horse girl gift", "pinto horse pillow", "paint horse gift",
      "daisy pillow", "farmhouse pillow", "cushion cover", "sofa pillow", "country decor", "spring pillow", "throw pillow"]),
    ("australian-shepherd-cosmos", "pillow",
     "Australian Shepherd Throw Pillow with Cosmos Flowers, Painted Aussie Cushion, Pink Cottage Sofa Decor, Gift for Dog Moms",
     "A blue merle Australian shepherd sits among pink and white cosmos flowers, painted on a soft cream cushion.",
     ("🐶", "AUSSIE IN BLOOM", "Merle gray, cosmos pink and soft cream. Sweet, cheerful and cozy."),
     [("Australian Shepherd", "merle coat, bright eyes"), ("Cosmos Flowers", "pink and white blooms"), ("Cream Background", "light and fresh"), BOTH],
     "Perfect on a sofa, bed, reading chair or dog nook.",
     ["Living rooms", "Bedrooms", "Reading nooks", "Farmhouses", "Cottages", "Summer decor"],
     "A heartwarming gift for Aussie owners, dog moms and dog lovers. Matches our Australian shepherds blanket.",
     "Home is where my Aussie is.",
     ["aussie pillow", "aussie gift", "dog mom gift", "dog pillow", "australian shepherd", "dog lover gift",
      "cosmos pillow", "pink pillow", "cushion cover", "sofa pillow", "cottage decor", "pet lover gift", "throw pillow"]),
    ("black-cat-daffodils", "pillow",
     "Black Cat Throw Pillow with Daffodils, Painted Kitty Cushion, Yellow Spring Cottage Sofa Decor, Gift for Feline Lovers",
     "A sleek black cat with golden eyes sits among cheerful yellow daffodils, painted on a soft cream cushion.",
     ("🐈‍⬛", "DAFFODIL PURRS", "Velvet black, daffodil yellow and soft cream. Sweet, bright and cozy."),
     [("Black Cat", "sleek coat, golden eyes"), ("Daffodils", "sunny spring trumpets"), ("Cream Background", "light and fresh"), BOTH],
     "Perfect on a sofa, bed, window seat or reading chair.",
     ["Living rooms", "Bedrooms", "Window seats", "Reading nooks", "Cottages", "Spring decor"],
     "A lovely gift for cat moms, cat lovers and black cat owners. Matches our black cats and daffodils blanket.",
     "Purrfectly in bloom.",
     ["cat pillow", "black cat pillow", "cat mom gift", "cat lover gift", "kitty pillow", "daffodil pillow",
      "yellow pillow", "spring pillow", "cushion cover", "sofa pillow", "cottage decor", "pet lover gift", "throw pillow"]),
    ("baby-raccoon-blackberries", "pillow",
     "Baby Raccoon Throw Pillow with Blackberries, Painted Woodland Animal Cushion, Cottagecore Sofa Decor, Cute Nature Gift",
     "A sweet baby raccoon holds a ripe blackberry among bramble leaves and little white blossoms, painted on a soft cream cushion.",
     ("🫐", "BRAMBLE PATCH", "Raccoon gray, berry purple and soft cream. Cute, cheerful and cozy."),
     [("Baby Raccoon", "masked face, tiny paws"), ("Blackberries", "ripe berries and blossoms"), ("Cream Background", "light and fresh"), BOTH],
     "Perfect on a sofa, bed, kitchen bench or reading nook.",
     ["Living rooms", "Bedrooms", "Kitchens", "Kids rooms", "Cottages", "Summer decor"],
     "A charming gift for nature lovers, gardeners and cottagecore fans. Matches our raccoons and blackberries blanket.",
     "Life is berry sweet.",
     ["raccoon pillow", "woodland pillow", "blackberry pillow", "cottagecore decor", "nature lover gift", "animal pillow",
      "summer pillow", "purple pillow", "cushion cover", "sofa pillow", "cottage decor", "raccoon gift", "throw pillow"]),
    ("wren-honeysuckle", "pillow",
     "Wren Throw Pillow with Honeysuckle, Painted Songbird Cushion, Cottage Garden Sofa Decor, Gift for Bird Lovers",
     "A little brown wren perches on a vine of creamy yellow and pink honeysuckle, painted on a soft cream cushion.",
     ("🐦", "GARDEN SONG", "Wren brown, honeysuckle gold and soft cream. Sweet, light and cozy."),
     [("Little Wren", "a cheerful garden singer"), ("Honeysuckle", "fragrant summer vines"), ("Cream Background", "light and fresh"), BOTH],
     "Perfect on a sofa, bed, porch swing or sunroom chair.",
     ["Living rooms", "Bedrooms", "Sunrooms", "Porches", "Cottages", "Summer decor"],
     "A sweet gift for bird watchers, gardeners and nature lovers. Matches our wrens and honeysuckle blanket.",
     "Sing your own song.",
     ["wren pillow", "bird pillow", "bird lover gift", "songbird decor", "honeysuckle pillow", "garden pillow",
      "nature lover gift", "summer pillow", "cushion cover", "sofa pillow", "cottage decor", "gardener gift", "throw pillow"]),
]

BLANKETS = {
    "cardinals-wisteria": dict(
        title="Cardinal Blanket with Wisteria, Velveteen Plush Throw, Purple Spring Farmhouse Sofa Decor, Memorial Gift",
        opener="Red cardinals perch and fly among hanging lavender wisteria sprigs on a soft cream velveteen throw.",
        mood=("❤️", "WRAPPED IN WISTERIA", "Cardinal red, wisteria lavender and soft cream. Cozy, hopeful and gentle."),
        love=[("Red Cardinals", "a cherished symbol of love"), ("Wisteria", "cascading lavender blooms"), ("Cream Background", "light and fresh"), PLUSH],
        where="Perfect for the sofa, bed, a reading chair or porch evenings.",
        ideal=["Living rooms", "Bedrooms", "Reading nooks", "Sunrooms", "Farmhouse homes", "Spring decor"],
        gift="A comforting sympathy, Mother's Day or birthday gift. Matches our cardinal wisteria canvas and pillow.",
        closer="Love that stays close.",
        tags=["cardinal blanket", "cardinal gift", "memorial gift", "sympathy gift", "velveteen blanket", "red bird throw", "cozy throw", "plush blanket", "sofa blanket", "spring blanket", "purple blanket", "gift for mom", "bird lover gift"]),
    "pinto-horses-daisies": dict(
        title="Pinto Horse Blanket with Daisies, Velveteen Plush Throw, Paint Pony Farmhouse Bedroom Decor, Gift for Equestrians",
        opener="Brown and white pinto horses stand and trot among white daisy sprigs on a soft cream velveteen throw.",
        mood=("🐴", "DAISY RANCH", "Chestnut brown, daisy white and soft cream. Bright, graceful and cozy."),
        love=[("Pinto Horses", "bold patches, flowing manes"), ("White Daisies", "sunny little blooms"), ("Cream Background", "light and warm"), PLUSH],
        where="Perfect for the bed, sofa, a farmhouse or a horse girl's room.",
        ideal=["Bedrooms", "Living rooms", "Kids rooms", "Farmhouses", "Country homes", "Spring decor"],
        gift="A cheerful gift for horse lovers, riders and horse girls. Matches our pinto horse canvas and pillow.",
        closer="Run wild, rest cozy.",
        tags=["horse blanket", "horse lover gift", "equestrian gift", "horse girl gift", "velveteen blanket", "cozy throw", "plush blanket", "sofa blanket", "pinto horse throw", "paint horse gift", "daisy blanket", "country decor", "spring blanket"]),
    "australian-shepherds-cosmos": dict(
        title="Australian Shepherd Blanket with Cosmos Flowers, Velveteen Plush Throw, Aussie Dog Cottage Decor, Gift for Moms",
        opener="Blue merle and red tri Australian shepherds sit, nap and play among pink and white cosmos flowers on a soft cream velveteen throw.",
        mood=("🐶", "AUSSIES IN BLOOM", "Merle gray, cosmos pink and soft cream. Sweet, cheerful and cozy."),
        love=[("Australian Shepherds", "merle coats, bright eyes"), ("Cosmos Flowers", "pink and white blooms"), ("Cream Background", "light and bright"), PLUSH],
        where="Perfect for the sofa, the bed, a reading chair or snuggles with your pup.",
        ideal=["Living rooms", "Bedrooms", "Reading nooks", "Farmhouses", "Cottages", "Summer decor"],
        gift="A heartwarming gift for Aussie owners, dog moms and dog lovers. Matches our Australian shepherd pillow.",
        closer="Snuggles and wagging tails.",
        tags=["aussie blanket", "aussie gift", "dog blanket", "dog mom gift", "velveteen blanket", "dog lover gift", "cozy throw", "plush blanket", "sofa blanket", "cosmos blanket", "australian shepherd", "pink blanket", "pet lover gift"]),
    "black-cats-daffodils": dict(
        title="Black Cat Blanket with Daffodils, Velveteen Plush Throw, Yellow Spring Cottage Sofa Decor, Gift for Feline Lovers",
        opener="Sleek black cats sit, nap and stretch among cheerful yellow daffodils on a soft cream velveteen throw.",
        mood=("🐈‍⬛", "DAFFODIL CAT NAP", "Velvet black, daffodil yellow and soft cream. Sweet, bright and cozy."),
        love=[("Black Cats", "sleek coats, golden eyes"), ("Daffodils", "sunny spring trumpets"), ("Cream Background", "light and soft"), PLUSH],
        where="Perfect for the sofa, bed, window seat or a cat nap of your own.",
        ideal=["Living rooms", "Bedrooms", "Window seats", "Reading nooks", "Cottages", "Spring decor"],
        gift="A lovely gift for cat moms, cat lovers and black cat owners. Matches our black cat pillow.",
        closer="Curl up like a cat.",
        tags=["cat blanket", "black cat gift", "cat mom gift", "cat lover gift", "velveteen blanket", "daffodil blanket", "cozy throw", "plush blanket", "sofa blanket", "yellow blanket", "spring blanket", "kitty decor", "pet lover gift"]),
    "raccoons-blackberries": dict(
        title="Raccoon Blanket with Blackberries, Velveteen Plush Throw, Cottagecore Woodland Sofa Decor, Cute Nature Gift",
        opener="Little raccoons nibble, sit and play among ripe blackberries and white blossoms on a soft cream velveteen throw.",
        mood=("🫐", "BRAMBLE PATCH", "Raccoon gray, berry purple and soft cream. Cute, cheerful and cozy."),
        love=[("Baby Raccoons", "masked faces, tiny paws"), ("Blackberries", "ripe berries and blossoms"), ("Cream Background", "light and bright"), PLUSH],
        where="Perfect for the sofa, bed, kids room or picnic-style movie nights.",
        ideal=["Living rooms", "Bedrooms", "Kids rooms", "Reading nooks", "Cottages", "Summer decor"],
        gift="A charming gift for nature lovers, gardeners and cottagecore fans. Matches our baby raccoon pillow.",
        closer="Berry sweet dreams.",
        tags=["raccoon blanket", "woodland blanket", "blackberry blanket", "cottagecore decor", "velveteen blanket", "nature lover gift", "cozy throw", "plush blanket", "sofa blanket", "purple blanket", "summer blanket", "kids room decor", "raccoon gift"]),
    "wrens-honeysuckle": dict(
        title="Wren Blanket with Honeysuckle, Velveteen Plush Throw, Songbird Cottage Garden Sofa Decor, Gift for Bird Lovers",
        opener="Little brown wrens perch and flutter among creamy yellow and pink honeysuckle vines on a soft cream velveteen throw.",
        mood=("🐦", "GARDEN SONG", "Wren brown, honeysuckle gold and soft cream. Sweet, light and cozy."),
        love=[("Little Wrens", "cheerful garden singers"), ("Honeysuckle", "fragrant summer vines"), ("Cream Background", "light and bright"), PLUSH],
        where="Perfect for the sofa, bed, porch swing or a sunroom chair.",
        ideal=["Living rooms", "Bedrooms", "Sunrooms", "Porches", "Cottages", "Summer decor"],
        gift="A sweet gift for bird watchers, gardeners and nature lovers. Matches our wren pillow.",
        closer="Wrapped in song.",
        tags=["wren blanket", "bird blanket", "bird lover gift", "songbird decor", "velveteen blanket", "honeysuckle throw", "cozy throw", "plush blanket", "sofa blanket", "garden blanket", "summer blanket", "nature lover gift", "gardener gift"]),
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
    json.dump(out, open(f"{REPO}/listings/batch18.json", "w"), ensure_ascii=False, indent=1)
    print(len(out), "items", [len(v["title"]) for v in out.values()])
    for p in problems:
        print("PROBLEM", p)

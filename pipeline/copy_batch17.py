"""Copy for batch17 (22 Dec 2026): 6 canvases, 6 pillows, 6 blankets -> listings/batch17.json
Theme: spring; cardinal cherry blossoms, friesian clover, westie, gray tabby, chipmunk, pug; matching sets."""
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
    ("cardinal-cherry-blossom-branch", "canvas",
     "Cardinal on Cherry Blossom Branch Canvas Wall Art, Spring Red Bird Oil Painting, Memorial Gift, Pink Farmhouse Living Room Decor",
     "A bright red cardinal perches on a branch of soft pink cherry blossoms, with a misty spring sky and blurred blossoms behind.",
     ("❤️", "BLOSSOM SEASON", "Cardinal red, blossom pink and soft blue. Gentle, hopeful and fresh."),
     [("Northern Cardinal", "a beloved symbol of hope"), ("Cherry Blossoms", "soft pink spring blooms"), ("Misty Sky", "light and dreamy"), OIL],
     "Lovely above a sofa, bed, mantel or breakfast table.",
     ["Living rooms", "Bedrooms", "Entryways", "Dining rooms", "Farmhouse homes", "Spring decor"],
     "Many believe a cardinal means a loved one is near. A heartfelt sympathy, Mother's Day or birthday gift. Matches our cardinal cherry blossom pillow and blanket.",
     "When cardinals appear, angels are near.",
     ["cardinal wall art", "cardinal painting", "memorial gift", "sympathy gift", "cherry blossom art", "spring wall art",
      "red bird art", "pink wall art", "oil painting print", "bird lover gift", "farmhouse decor", "canvas wall art", "remembrance gift"]),
    ("friesian-horse-spring-meadow", "canvas",
     "Black Friesian Horse in Spring Meadow Canvas Wall Art, Wildflower Oil Painting, Equestrian Gift, Farmhouse Living Room Decor",
     "A majestic black Friesian horse with a long flowing mane stands in a green meadow of white clover and wildflowers under a soft spring sky.",
     ("🖤", "SPRING MAJESTY", "Glossy black, meadow green and soft sky blue. Bold, graceful and calm."),
     [("Friesian Horse", "long mane, proud stance"), ("Spring Meadow", "clover and wildflowers"), ("Soft Sky", "light and peaceful"), OIL],
     "Beautiful above a sofa, bed, fireplace or in an office.",
     ["Living rooms", "Bedrooms", "Offices", "Farmhouses", "Country homes", "Equestrian homes"],
     "A striking gift for horse lovers, riders and barn owners. Matches our Friesian horse pillow and blanket.",
     "Strength with a gentle heart.",
     ["horse wall art", "black horse art", "friesian horse art", "horse painting", "equestrian gift", "horse lover gift",
      "meadow wall art", "spring wall art", "farmhouse decor", "wildflower art", "oil painting print", "canvas wall art", "country decor"]),
    ("sweet-peas-glass-jar", "canvas",
     "Sweet Peas in Glass Jar Canvas Wall Art, Pastel Floral Still Life Oil Painting, Cottage Kitchen Decor, Mother's Day Gift",
     "A loose bunch of pink, lavender and white sweet peas in a simple glass jar on a wooden windowsill, in soft morning light.",
     ("🌸", "COTTAGE WINDOWSILL", "Sweet pea pink, lavender and soft cream. Delicate, fresh and homey."),
     [("Sweet Peas", "ruffled pastel blooms"), ("Glass Jar", "simple cottage charm"), ("Morning Light", "soft and warm"), OIL],
     "Lovely in a kitchen, dining room, entryway or above a bed.",
     ["Kitchens", "Dining rooms", "Entryways", "Bedrooms", "Cottages", "Spring decor"],
     "A sweet Mother's Day, birthday or housewarming gift for gardeners and flower lovers.",
     "Bloom with grace.",
     ["sweet pea wall art", "floral painting", "pastel flower art", "still life art", "floral wall art", "cottage decor",
      "kitchen wall art", "spring wall art", "gift for mom", "flower lover gift", "oil painting print", "canvas wall art", "farmhouse decor"]),
    ("country-lane-spring-blossoms", "canvas",
     "Country Lane with Spring Blossoms Canvas Wall Art, Rural Landscape Oil Painting, Farmhouse Decor, Housewarming Gift",
     "A quiet country lane winds between white blossoming trees, old stone walls and green fields in soft afternoon light.",
     ("🌳", "DOWN THE OLD LANE", "Blossom white, field green and warm gold. Nostalgic, calm and gentle."),
     [("Country Lane", "a winding path home"), ("Blossoming Trees", "white spring blooms"), ("Stone Walls", "old rural charm"), OIL],
     "Beautiful above a sofa, fireplace, desk or in a hallway.",
     ["Living rooms", "Offices", "Hallways", "Bedrooms", "Farmhouses", "Country homes"],
     "A warm housewarming or retirement gift for anyone who loves the countryside.",
     "Every lane leads home.",
     ["country lane art", "landscape painting", "spring wall art", "country landscape", "country wall art", "farmhouse decor",
      "rural wall art", "blossom tree art", "housewarming gift", "rustic wall art", "oil painting print", "canvas wall art", "retirement gift"]),
    ("ring-necked-pheasant-field", "canvas",
     "Ring-Necked Pheasant in Golden Field Canvas Wall Art, Upland Bird Oil Painting, Rustic Lodge Decor, Gift for Hunters",
     "A colorful ring-necked pheasant steps through tall golden grass at the edge of a field, with soft morning light and distant trees.",
     ("🌾", "GOLDEN FIELD", "Copper, emerald and wheat gold. Bold, wild and warm."),
     [("Ring-Necked Pheasant", "copper and emerald plumage"), ("Golden Field", "tall grass at dawn"), ("Morning Light", "warm and quiet"), OIL],
     "Striking above a sofa, fireplace, desk or in a den.",
     ["Living rooms", "Dens", "Offices", "Cabins", "Lodges", "Country homes"],
     "A great gift for upland hunters, bird lovers and outdoorsmen. Perfect for Father's Day.",
     "Early fields, quiet hearts.",
     ["pheasant wall art", "pheasant painting", "upland bird art", "hunting decor", "gift for hunters", "lodge decor",
      "cabin wall art", "bird wall art", "outdoorsman gift", "field wall art", "oil painting print", "canvas wall art", "rustic decor"]),
    ("mountain-cabin-wildflower-meadow", "canvas",
     "Mountain Cabin in Wildflower Meadow Canvas Wall Art, Rocky Peaks Oil Painting, Rustic Lodge Decor, Housewarming Gift",
     "A small log cabin sits in a mountain meadow full of purple lupines and yellow wildflowers, with pine forests and snowy peaks behind.",
     ("🏔️", "HIGH MEADOW", "Lupine purple, pine green and mountain blue. Peaceful, wild and fresh."),
     [("Log Cabin", "a cozy mountain retreat"), ("Wildflower Meadow", "lupines and golden blooms"), ("Snowy Peaks", "fresh mountain air"), OIL],
     "Striking above a sofa, fireplace, desk or bed.",
     ["Living rooms", "Dens", "Offices", "Cabins", "Lake houses", "Lodges"],
     "A great gift for hikers, campers and mountain lovers. Lovely for a cabin or housewarming.",
     "Home is where the mountains are.",
     ["cabin wall art", "mountain wall art", "log cabin art", "wildflower art", "lodge decor", "rustic wall art",
      "landscape painting", "lupine wall art", "mountain lover gift", "housewarming gift", "oil painting print", "canvas wall art", "rustic decor"]),
    ("cardinal-cherry-blossoms", "pillow",
     "Cardinal Throw Pillow with Cherry Blossoms, Painted Red Bird Cushion, Pink Spring Farmhouse Sofa Decor, Memorial Gift",
     "A bright red cardinal perches on a branch of soft pink cherry blossoms, painted on a soft cream cushion.",
     ("❤️", "BLOSSOM AND LOVE", "Cardinal red, blossom pink and soft cream. Gentle, hopeful and warm."),
     [("Red Cardinal", "a cherished symbol of love"), ("Cherry Blossoms", "soft pink spring blooms"), ("Cream Background", "light and fresh"), BOTH],
     "Perfect on a sofa, armchair, bed or porch swing.",
     ["Living rooms", "Bedrooms", "Reading nooks", "Sunrooms", "Farmhouse homes", "Spring decor"],
     "A comforting sympathy, Mother's Day or birthday gift. Matches our cardinal cherry blossom canvas and blanket.",
     "Love never leaves us.",
     ["cardinal pillow", "cardinal gift", "memorial gift", "sympathy gift", "red bird pillow", "spring pillow",
      "farmhouse pillow", "pink pillow", "cushion cover", "sofa pillow", "bird lover gift", "gift for mom", "throw pillow"]),
    ("friesian-horse-clover", "pillow",
     "Black Horse Throw Pillow with Clover, Painted Friesian Cushion, Farmhouse Sofa Decor, Equestrian Gift for Riders",
     "A black Friesian horse with a long flowing mane stands among white clover and small wildflowers, painted on a soft cream cushion.",
     ("🖤", "CLOVER MEADOW", "Glossy black, clover white and soft cream. Bold, graceful and cozy."),
     [("Friesian Horse", "long mane, gentle eyes"), ("White Clover", "a lucky spring meadow"), ("Cream Background", "light and fresh"), BOTH],
     "Perfect on a sofa, bed, reading chair or in a horse girl's room.",
     ["Living rooms", "Bedrooms", "Kids rooms", "Farmhouses", "Country homes", "Spring decor"],
     "A cheerful gift for horse lovers, riders and horse girls. Matches our Friesian horse canvas and blanket.",
     "Happiness is a horse in bloom.",
     ["horse pillow", "horse lover gift", "equestrian gift", "horse girl gift", "black horse pillow", "friesian gift",
      "clover pillow", "farmhouse pillow", "cushion cover", "sofa pillow", "country decor", "spring pillow", "throw pillow"]),
    ("westie-tulips", "pillow",
     "Westie Throw Pillow with Tulips, Painted West Highland Terrier Cushion, Spring Cottage Sofa Decor, Gift for Dog Moms",
     "A fluffy white West Highland terrier sits among colorful spring tulips, painted on a soft cream cushion.",
     ("🐶", "WESTIE IN BLOOM", "Snow white, tulip pink and soft green. Sweet, cheerful and cozy."),
     [("Westie", "fluffy white and full of charm"), ("Spring Tulips", "pink, red and yellow"), ("Cream Background", "light and fresh"), BOTH],
     "Perfect on a sofa, bed, reading chair or dog nook.",
     ["Living rooms", "Bedrooms", "Reading nooks", "Apartments", "Cottages", "Spring decor"],
     "A heartwarming gift for Westie owners, dog moms and dog lovers. Matches our Westies and tulips blanket.",
     "Home is where my Westie is.",
     ["westie pillow", "westie gift", "dog mom gift", "dog pillow", "terrier gift", "dog lover gift",
      "tulip pillow", "spring pillow", "cushion cover", "sofa pillow", "cottage decor", "pet lover gift", "throw pillow"]),
    ("gray-tabby-cat-pansies", "pillow",
     "Gray Tabby Cat Throw Pillow with Pansies, Painted Kitty Cushion, Purple Cottage Sofa Decor, Gift for Feline Lovers",
     "A soft gray tabby cat with green eyes sits among purple and yellow pansies, painted on a soft cream cushion.",
     ("🐱", "PANSY PURRS", "Silver gray, pansy purple and soft cream. Sweet, calm and cozy."),
     [("Gray Tabby", "soft stripes, green eyes"), ("Pansies", "purple and golden faces"), ("Cream Background", "light and fresh"), BOTH],
     "Perfect on a sofa, bed, window seat or reading chair.",
     ["Living rooms", "Bedrooms", "Window seats", "Reading nooks", "Cottages", "Spring decor"],
     "A lovely gift for cat moms, cat lovers and tabby owners. Matches our gray tabby cats and pansies blanket.",
     "Purrfectly in bloom.",
     ["cat pillow", "tabby cat pillow", "cat mom gift", "cat lover gift", "kitty pillow", "pansy pillow",
      "purple pillow", "spring pillow", "cushion cover", "sofa pillow", "cottage decor", "pet lover gift", "throw pillow"]),
    ("chipmunk-strawberries", "pillow",
     "Chipmunk Throw Pillow with Strawberries, Painted Woodland Animal Cushion, Cottagecore Sofa Decor, Cute Nature Gift",
     "A sweet chipmunk holds a ripe strawberry among strawberry leaves and little white blossoms, painted on a soft cream cushion.",
     ("🍓", "BERRY PATCH", "Chipmunk brown, berry red and soft cream. Cute, cheerful and cozy."),
     [("Chipmunk", "tiny paws, big cheeks"), ("Strawberries", "ripe red berries and blossoms"), ("Cream Background", "light and fresh"), BOTH],
     "Perfect on a sofa, bed, kitchen bench or reading nook.",
     ["Living rooms", "Bedrooms", "Kitchens", "Kids rooms", "Cottages", "Summer decor"],
     "A charming gift for nature lovers, gardeners and cottagecore fans. Matches our chipmunks and strawberries blanket.",
     "Life is sweet.",
     ["chipmunk pillow", "woodland pillow", "strawberry pillow", "cottagecore decor", "nature lover gift", "animal pillow",
      "summer pillow", "red pillow", "cushion cover", "sofa pillow", "cottage decor", "gardener gift", "throw pillow"]),
    ("pug-sunflowers", "pillow",
     "Pug Throw Pillow with Sunflowers, Painted Puppy Cushion, Cheerful Yellow Sofa Decor, Cute Gift for Dog Moms",
     "A sweet fawn pug with a wrinkly face sits among bright sunflowers, painted on a soft cream cushion.",
     ("🌻", "SUNNY PUG", "Fawn tan, sunflower gold and soft cream. Happy, warm and cozy."),
     [("Pug", "wrinkly face, big heart"), ("Sunflowers", "bright golden blooms"), ("Cream Background", "light and fresh"), BOTH],
     "Perfect on a sofa, bed, reading chair or dog nook.",
     ["Living rooms", "Bedrooms", "Reading nooks", "Apartments", "Kids rooms", "Summer decor"],
     "A happy gift for pug owners, dog moms and dog lovers. Matches our pugs and sunflowers blanket.",
     "Sunshine and snorts.",
     ["pug pillow", "pug gift", "dog mom gift", "dog pillow", "pug lover gift", "dog lover gift",
      "sunflower pillow", "yellow pillow", "cushion cover", "sofa pillow", "farmhouse pillow", "pet lover gift", "throw pillow"]),
]

BLANKETS = {
    "cardinals-cherry-blossoms": dict(
        title="Cardinal Blanket with Cherry Blossoms, Velveteen Plush Throw, Pink Spring Farmhouse Sofa Decor, Memorial Gift",
        opener="Red cardinals perch and fly among soft pink cherry blossom sprigs on a soft cream velveteen throw.",
        mood=("❤️", "WRAPPED IN BLOSSOMS", "Cardinal red, blossom pink and soft cream. Cozy, hopeful and gentle."),
        love=[("Red Cardinals", "a cherished symbol of love"), ("Cherry Blossoms", "soft pink spring blooms"), ("Cream Background", "light and fresh"), PLUSH],
        where="Perfect for the sofa, bed, a reading chair or porch evenings.",
        ideal=["Living rooms", "Bedrooms", "Reading nooks", "Sunrooms", "Farmhouse homes", "Spring decor"],
        gift="A comforting sympathy, Mother's Day or birthday gift. Matches our cardinal cherry blossom canvas and pillow.",
        closer="Love that stays close.",
        tags=["cardinal blanket", "cardinal gift", "memorial gift", "sympathy gift", "velveteen blanket", "red bird throw", "cozy throw", "plush blanket", "sofa blanket", "spring blanket", "pink blanket", "gift for mom", "bird lover gift"]),
    "friesian-horses-clover": dict(
        title="Black Horse Blanket with Clover, Velveteen Plush Throw, Friesian Farmhouse Bedroom Decor, Gift for Equestrians",
        opener="Black Friesian, bay and gray horses stand and trot among white clover sprigs on a soft cream velveteen throw.",
        mood=("🖤", "CLOVER RANCH", "Glossy black, clover white and soft cream. Bold, graceful and cozy."),
        love=[("Horses", "flowing manes, full of grace"), ("White Clover", "a lucky spring meadow"), ("Cream Background", "light and warm"), PLUSH],
        where="Perfect for the bed, sofa, a farmhouse or a horse girl's room.",
        ideal=["Bedrooms", "Living rooms", "Kids rooms", "Farmhouses", "Country homes", "Spring decor"],
        gift="A cheerful gift for horse lovers, riders and horse girls. Matches our Friesian horse canvas and pillow.",
        closer="Run wild, rest cozy.",
        tags=["horse blanket", "horse lover gift", "equestrian gift", "horse girl gift", "velveteen blanket", "cozy throw", "plush blanket", "sofa blanket", "black horse throw", "friesian gift", "clover blanket", "country decor", "spring blanket"]),
    "westies-tulips": dict(
        title="Westie Blanket with Tulips, Velveteen Plush Throw, West Highland Terrier Cottage Decor, Gift for Dog Moms",
        opener="Fluffy white West Highland terriers sit, nap and play among pink, red and yellow tulips on a soft cream velveteen throw.",
        mood=("🐶", "WESTIES IN BLOOM", "Snow white, tulip pink and soft green. Sweet, cheerful and cozy."),
        love=[("Westies", "fluffy white and full of charm"), ("Spring Tulips", "pink, red and yellow"), ("Cream Background", "light and bright"), PLUSH],
        where="Perfect for the sofa, the bed, a reading chair or snuggles with your pup.",
        ideal=["Living rooms", "Bedrooms", "Reading nooks", "Apartments", "Cottages", "Spring decor"],
        gift="A heartwarming gift for Westie owners, dog moms and dog lovers. Matches our Westie pillow.",
        closer="Snuggles and wagging tails.",
        tags=["westie blanket", "westie gift", "dog blanket", "dog mom gift", "velveteen blanket", "dog lover gift", "cozy throw", "plush blanket", "sofa blanket", "tulip blanket", "terrier gift", "spring blanket", "pet lover gift"]),
    "gray-tabby-cats-pansies": dict(
        title="Gray Tabby Cat Blanket with Pansies, Velveteen Plush Throw, Purple Cottage Sofa Decor, Gift for Feline Lovers",
        opener="Soft gray tabby cats sit, nap and stretch among purple and yellow pansies on a soft cream velveteen throw.",
        mood=("🐱", "PANSY CAT NAP", "Silver gray, pansy purple and soft cream. Sweet, calm and cozy."),
        love=[("Gray Tabbies", "soft stripes, green eyes"), ("Pansies", "purple and golden faces"), ("Cream Background", "light and soft"), PLUSH],
        where="Perfect for the sofa, bed, window seat or a cat nap of your own.",
        ideal=["Living rooms", "Bedrooms", "Window seats", "Reading nooks", "Cottages", "Spring decor"],
        gift="A lovely gift for cat moms, cat lovers and tabby owners. Matches our gray tabby cat pillow.",
        closer="Curl up like a cat.",
        tags=["cat blanket", "tabby cat gift", "cat mom gift", "cat lover gift", "velveteen blanket", "pansy blanket", "cozy throw", "plush blanket", "sofa blanket", "purple blanket", "spring blanket", "kitty decor", "pet lover gift"]),
    "chipmunks-strawberries": dict(
        title="Chipmunk Blanket with Strawberries, Velveteen Plush Throw, Cottagecore Woodland Sofa Decor, Cute Nature Gift",
        opener="Little chipmunks nibble, sit and play among ripe strawberries and white blossoms on a soft cream velveteen throw.",
        mood=("🍓", "BERRY PATCH", "Chipmunk brown, berry red and soft cream. Cute, cheerful and cozy."),
        love=[("Chipmunks", "tiny paws, big cheeks"), ("Strawberries", "ripe red berries and blossoms"), ("Cream Background", "light and bright"), PLUSH],
        where="Perfect for the sofa, bed, kids room or picnic-style movie nights.",
        ideal=["Living rooms", "Bedrooms", "Kids rooms", "Reading nooks", "Cottages", "Summer decor"],
        gift="A charming gift for nature lovers, gardeners and cottagecore fans. Matches our chipmunk pillow.",
        closer="Sweet as summer.",
        tags=["chipmunk blanket", "woodland blanket", "strawberry blanket", "cottagecore decor", "velveteen blanket", "nature lover gift", "cozy throw", "plush blanket", "sofa blanket", "red blanket", "summer blanket", "kids room decor", "gardener gift"]),
    "pugs-sunflowers": dict(
        title="Pug Blanket with Sunflowers, Velveteen Plush Throw, Cheerful Yellow Sofa Decor, Cute Gift for Dog Moms",
        opener="Fawn and black pugs sit, nap and play among bright sunflowers on a soft cream velveteen throw.",
        mood=("🌻", "SUNNY PUGS", "Fawn tan, sunflower gold and soft cream. Happy, warm and cozy."),
        love=[("Pugs", "wrinkly faces, big hearts"), ("Sunflowers", "bright golden blooms"), ("Cream Background", "light and bright"), PLUSH],
        where="Perfect for the sofa, the bed, a reading chair or snuggles with your pup.",
        ideal=["Living rooms", "Bedrooms", "Reading nooks", "Apartments", "Kids rooms", "Summer decor"],
        gift="A happy gift for pug owners, dog moms and dog lovers. Matches our pug pillow.",
        closer="Sunshine and snorts.",
        tags=["pug blanket", "pug gift", "dog blanket", "dog mom gift", "velveteen blanket", "dog lover gift", "cozy throw", "plush blanket", "sofa blanket", "sunflower blanket", "yellow blanket", "summer blanket", "pet lover gift"]),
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
    json.dump(out, open(f"{REPO}/listings/batch17.json", "w"), ensure_ascii=False, indent=1)
    print(len(out), "items", [len(v["title"]) for v in out.values()])
    for p in problems:
        print("PROBLEM", p)

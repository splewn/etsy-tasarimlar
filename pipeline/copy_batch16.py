"""Copy for batch16 (20 Dec 2026): 6 canvases, 6 pillows, 6 blankets -> listings/batch16.json
Theme: spring; cardinal apple blossoms, gray horse bluebells, cavalier, sheep, ginger cat, fawn; matching sets."""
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
    ("cardinal-pair-apple-blossoms", "canvas",
     "Cardinal Pair on Apple Blossom Branch Canvas Wall Art, Spring Red Bird Oil Painting, Memorial Gift, Farmhouse Bedroom Decor",
     "A male and female cardinal sit together on a branch of white and pink apple blossoms, with a soft misty orchard behind.",
     ("❤️", "TOGETHER IN BLOOM", "Cardinal red, blossom pink and soft green. Tender, hopeful and warm."),
     [("Cardinal Pair", "a sweet symbol of lasting love"), ("Apple Blossoms", "soft pink and white"), ("Misty Orchard", "gentle and dreamy"), OIL],
     "Lovely above a bed, sofa, mantel or in an entryway.",
     ["Bedrooms", "Living rooms", "Entryways", "Dining rooms", "Farmhouse homes", "Spring decor"],
     "A heartfelt anniversary, wedding, sympathy or Mother's Day gift. Matches our cardinal apple blossom pillow and blanket.",
     "Two hearts, one branch.",
     ["cardinal wall art", "cardinal pair art", "memorial gift", "sympathy gift", "anniversary gift", "spring wall art",
      "red bird art", "apple blossom art", "oil painting print", "bird lover gift", "farmhouse decor", "canvas wall art", "bedroom wall art"]),
    ("dapple-gray-horse-bluebell-woods", "canvas",
     "Dapple Gray Horse in Bluebell Woods Canvas Wall Art, Spring Forest Oil Painting, Equestrian Gift, Farmhouse Decor",
     "A dapple gray horse stands in a sunlit beech wood carpeted with blue bluebells, with soft green light filtering through the trees.",
     ("💙", "BLUEBELL MORNING", "Dapple silver, bluebell blue and fresh green. Calm, magical and gentle."),
     [("Dapple Gray Horse", "silver coat, gentle eyes"), ("Bluebell Carpet", "a spring woodland in bloom"), ("Sunlit Beech Woods", "soft and glowing"), OIL],
     "Beautiful above a sofa, bed, fireplace or in an office.",
     ["Living rooms", "Bedrooms", "Offices", "Farmhouses", "Country homes", "Equestrian homes"],
     "A lovely gift for horse lovers, riders and barn owners. Matches our gray horses and bluebells pillow and blanket.",
     "Peace grows in the woods.",
     ["horse wall art", "gray horse art", "bluebell wall art", "horse painting", "equestrian gift", "horse lover gift",
      "forest wall art", "spring wall art", "farmhouse decor", "blue flower art", "oil painting print", "canvas wall art", "country decor"]),
    ("hydrangeas-galvanized-bucket", "canvas",
     "Hydrangeas in Galvanized Bucket Canvas Wall Art, Blue and White Floral Still Life Oil Painting, Farmhouse Kitchen Decor",
     "Big blue and white hydrangeas spill from an old galvanized bucket on a rustic wooden table, in soft window light.",
     ("💐", "COTTAGE BLOOMS", "Hydrangea blue, creamy white and weathered silver. Fresh, calm and homey."),
     [("Hydrangeas", "full cottage blooms"), ("Galvanized Bucket", "rustic farmhouse charm"), ("Window Light", "soft and warm"), OIL],
     "Lovely in a kitchen, dining room, entryway or above a bed.",
     ["Kitchens", "Dining rooms", "Entryways", "Bedrooms", "Farmhouse homes", "Coastal homes"],
     "A sweet Mother's Day, birthday or housewarming gift for flower lovers.",
     "Home is where the flowers bloom.",
     ["hydrangea wall art", "hydrangea painting", "blue flower art", "still life art", "floral wall art", "bucket of flowers",
      "farmhouse decor", "kitchen wall art", "spring wall art", "gift for mom", "oil painting print", "canvas wall art", "cottage decor"]),
    ("old-mill-spring-stream", "canvas",
     "Old Stone Mill by Spring Stream Canvas Wall Art, Country Landscape Oil Painting, Rustic Farmhouse Decor, Housewarming Gift",
     "An old stone mill with a wooden water wheel sits beside a clear stream, framed by blossoming trees and green hills in soft spring light.",
     ("🌳", "BY THE OLD MILL", "Stone gray, blossom white and stream blue. Nostalgic, calm and peaceful."),
     [("Stone Mill", "timeless country charm"), ("Water Wheel", "turning by the stream"), ("Spring Blossoms", "soft white trees"), OIL],
     "Beautiful above a sofa, fireplace, desk or in a hallway.",
     ["Living rooms", "Offices", "Hallways", "Bedrooms", "Farmhouses", "Country homes"],
     "A warm housewarming or retirement gift for anyone who loves the countryside.",
     "Slow down and listen to the water.",
     ["mill wall art", "water wheel art", "stream painting", "country landscape", "country wall art", "farmhouse decor",
      "spring wall art", "landscape painting", "housewarming gift", "rustic wall art", "oil painting print", "canvas wall art", "retirement gift"]),
    ("canoe-mountain-lake-dawn", "canvas",
     "Red Canoe on Mountain Lake Canvas Wall Art, Misty Dawn Oil Painting, Rustic Cabin Lodge Decor, Gift for Outdoorsmen",
     "A red canoe rests at the edge of a still mountain lake at dawn, with misty pines and soft peaks reflected in the water.",
     ("🛶", "QUIET DAWN", "Canoe red, misty blue and pine green. Calm, wild and peaceful."),
     [("Red Canoe", "ready for the morning"), ("Mountain Lake", "still, clear reflections"), ("Misty Pines", "soft and deep"), OIL],
     "Striking above a sofa, fireplace, desk or bed.",
     ["Living rooms", "Dens", "Offices", "Cabins", "Lake houses", "Lodges"],
     "A great gift for paddlers, campers, fishermen and outdoor lovers. Lovely for retirements and Father's Day.",
     "Find your quiet place.",
     ["canoe wall art", "lake wall art", "mountain lake art", "lake house decor", "lodge decor", "cabin wall art",
      "pine forest art", "outdoorsman gift", "landscape painting", "nature lover gift", "oil painting print", "canvas wall art", "rustic decor"]),
    ("wild-turkey-spring-woods", "canvas",
     "Wild Turkey in Spring Woods Canvas Wall Art, Strutting Tom Oil Painting, Rustic Lodge Decor, Gift for Hunters",
     "A wild turkey tom fans his tail in a sunlit spring forest clearing, with fresh green leaves and soft morning light.",
     ("🌲", "SPRING STRUT", "Bronze, forest green and golden light. Bold, wild and proud."),
     [("Wild Turkey", "a proud spring strut"), ("Spring Woods", "fresh green and gold"), ("Morning Light", "warm and quiet"), OIL],
     "Striking above a sofa, fireplace, desk or in a den.",
     ["Living rooms", "Dens", "Offices", "Cabins", "Lodges", "Country homes"],
     "A great gift for turkey hunters, outdoorsmen and nature lovers. Perfect for Father's Day.",
     "Up before the sun.",
     ["turkey wall art", "wild turkey art", "turkey painting", "hunting decor", "gift for hunters", "lodge decor",
      "cabin wall art", "wildlife art", "outdoorsman gift", "forest wall art", "oil painting print", "canvas wall art", "rustic decor"]),
    ("cardinal-apple-blossoms", "pillow",
     "Cardinal Throw Pillow with Apple Blossoms, Painted Red Bird Cushion, Pink Spring Farmhouse Sofa Decor, Memorial Gift",
     "A bright red cardinal perches on a branch of soft pink and white apple blossoms, painted on a soft cream cushion.",
     ("❤️", "BLOSSOM AND LOVE", "Cardinal red, blossom pink and soft cream. Gentle, hopeful and warm."),
     [("Red Cardinal", "a cherished symbol of love"), ("Apple Blossoms", "soft pink and white"), ("Cream Background", "light and fresh"), BOTH],
     "Perfect on a sofa, armchair, bed or porch swing.",
     ["Living rooms", "Bedrooms", "Reading nooks", "Sunrooms", "Farmhouse homes", "Spring decor"],
     "A comforting sympathy, Mother's Day or birthday gift. Matches our cardinal apple blossom canvas and blanket.",
     "Love never leaves us.",
     ["cardinal pillow", "cardinal gift", "memorial gift", "sympathy gift", "red bird pillow", "spring pillow",
      "farmhouse pillow", "pink pillow", "cushion cover", "sofa pillow", "bird lover gift", "gift for mom", "throw pillow"]),
    ("cavalier-spaniel-roses", "pillow",
     "Cavalier King Charles Spaniel Throw Pillow with Roses, Painted Puppy Cushion, Pink Cottage Sofa Decor, Gift for Dog Moms",
     "A sweet Blenheim Cavalier King Charles spaniel sits among soft pink garden roses, painted on a soft cream cushion.",
     ("🐶", "CAVALIER AND ROSES", "Chestnut, white and rose pink. Sweet, gentle and cozy."),
     [("Cavalier Spaniel", "silky ears, big heart"), ("Garden Roses", "soft romantic blooms"), ("Cream Background", "light and fresh"), BOTH],
     "Perfect on a sofa, bed, reading chair or dog nook.",
     ["Living rooms", "Bedrooms", "Reading nooks", "Apartments", "Cottages", "Spring decor"],
     "A heartwarming gift for Cavalier owners, dog moms and dog lovers. Matches our Cavaliers and roses blanket.",
     "Home is where my Cavalier is.",
     ["cavalier pillow", "cavalier gift", "dog mom gift", "dog pillow", "spaniel gift", "dog lover gift",
      "rose pillow", "pink pillow", "cushion cover", "sofa pillow", "cottage decor", "pet lover gift", "throw pillow"]),
    ("sheep-lavender-field", "pillow",
     "Sheep Throw Pillow with Lavender, Painted Farm Animal Cushion, Purple Farmhouse Sofa Decor, Gift for Homesteaders",
     "A fluffy white sheep stands among purple lavender sprigs, painted on a soft cream cushion.",
     ("💜", "LAVENDER FARM", "Wool white, lavender purple and soft cream. Calm, sweet and cozy."),
     [("Fluffy Sheep", "soft wool, gentle face"), ("Lavender", "calming purple sprigs"), ("Cream Background", "light and fresh"), BOTH],
     "Perfect on a sofa, bed, kitchen bench or porch swing.",
     ["Living rooms", "Bedrooms", "Kitchens", "Nurseries", "Farmhouses", "Spring decor"],
     "A charming gift for sheep lovers, knitters, farm fans and homesteaders. Matches our sheep and lavender blanket.",
     "Count blessings, not sheep.",
     ["sheep pillow", "sheep gift", "farm animal decor", "farmhouse pillow", "homestead gift", "lavender pillow",
      "spring pillow", "purple pillow", "cushion cover", "sofa pillow", "animal lover gift", "knitter gift", "throw pillow"]),
    ("ginger-cat-marigolds", "pillow",
     "Ginger Cat Throw Pillow with Marigolds, Painted Orange Tabby Cushion, Cottage Sofa Decor, Gift for Feline Lovers",
     "A fluffy orange tabby cat sits among golden marigolds and green leaves, painted on a soft cream cushion.",
     ("🐱", "GOLDEN PURRS", "Ginger orange, marigold gold and soft cream. Warm, cheerful and cozy."),
     [("Ginger Tabby", "fluffy and full of charm"), ("Marigolds", "bright golden blooms"), ("Cream Background", "light and fresh"), BOTH],
     "Perfect on a sofa, bed, window seat or reading chair.",
     ["Living rooms", "Bedrooms", "Window seats", "Reading nooks", "Cottages", "Boho homes"],
     "A lovely gift for cat moms, cat lovers and ginger cat owners. Matches our ginger cats and marigolds blanket.",
     "Life is better with a ginger cat.",
     ["cat pillow", "orange cat gift", "cat mom gift", "cat lover gift", "tabby cat pillow", "marigold pillow",
      "orange pillow", "spring pillow", "cushion cover", "sofa pillow", "cottage decor", "pet lover gift", "throw pillow"]),
    ("dapple-gray-horse-bluebells", "pillow",
     "Gray Horse Throw Pillow with Bluebells, Painted Equestrian Cushion, Blue Farmhouse Sofa Decor, Gift for Riders",
     "A dapple gray horse with a soft flowing mane stands among blue bluebells, painted on a soft cream cushion.",
     ("💙", "BLUEBELL MEADOW", "Dapple silver, bluebell blue and soft cream. Calm, gentle and cozy."),
     [("Dapple Gray Horse", "silver coat, gentle eyes"), ("Bluebells", "delicate spring blooms"), ("Cream Background", "light and fresh"), BOTH],
     "Perfect on a sofa, bed, reading chair or in a horse girl's room.",
     ["Living rooms", "Bedrooms", "Kids rooms", "Farmhouses", "Country homes", "Spring decor"],
     "A cheerful gift for horse lovers, riders and horse girls. Matches our gray horse canvas and bluebells blanket.",
     "Happiness is a horse in bloom.",
     ["horse pillow", "horse lover gift", "equestrian gift", "horse girl gift", "gray horse pillow", "bluebell pillow",
      "blue pillow", "farmhouse pillow", "cushion cover", "sofa pillow", "country decor", "spring pillow", "throw pillow"]),
    ("fawn-wildflowers", "pillow",
     "Fawn Throw Pillow with Wildflowers, Painted Baby Deer Cushion, Woodland Nursery Decor, Cute Gift for Nature Lovers",
     "A sweet spotted fawn rests among pink, yellow and blue wildflowers, painted on a soft cream cushion.",
     ("🌸", "LITTLE FAWN", "Fawn brown, wildflower pink and soft sage. Sweet, gentle and cozy."),
     [("Spotted Fawn", "soft, gentle and sweet"), ("Wildflowers", "pink, yellow and blue"), ("Cream Background", "light and fresh"), BOTH],
     "Perfect on a sofa, bed, nursery chair or reading nook.",
     ["Nurseries", "Kids rooms", "Bedrooms", "Living rooms", "Cottages", "Spring decor"],
     "A charming baby shower, nursery or birthday gift for deer and nature lovers. Matches our fawns and wildflowers blanket.",
     "Oh deer, so sweet.",
     ["fawn pillow", "deer pillow", "baby deer gift", "woodland nursery", "nursery decor", "wildflower pillow",
      "spring pillow", "baby shower gift", "cushion cover", "sofa pillow", "cottage decor", "nature lover gift", "throw pillow"]),
]

BLANKETS = {
    "cardinals-apple-blossoms": dict(
        title="Cardinal Blanket with Apple Blossoms, Velveteen Plush Throw, Pink Spring Farmhouse Sofa Decor, Memorial Gift",
        opener="Red cardinals perch and fly among soft pink and white apple blossom sprigs on a soft cream velveteen throw.",
        mood=("❤️", "WRAPPED IN BLOSSOMS", "Cardinal red, blossom pink and soft cream. Cozy, hopeful and gentle."),
        love=[("Red Cardinals", "a cherished symbol of love"), ("Apple Blossoms", "soft pink and white"), ("Cream Background", "light and fresh"), PLUSH],
        where="Perfect for the sofa, bed, a reading chair or porch evenings.",
        ideal=["Living rooms", "Bedrooms", "Reading nooks", "Sunrooms", "Farmhouse homes", "Spring decor"],
        gift="A comforting sympathy, Mother's Day or birthday gift. Matches our cardinal apple blossom canvas and pillow.",
        closer="Love that stays close.",
        tags=["cardinal blanket", "cardinal gift", "memorial gift", "sympathy gift", "velveteen blanket", "red bird throw", "cozy throw", "plush blanket", "sofa blanket", "spring blanket", "pink blanket", "gift for mom", "bird lover gift"]),
    "cavaliers-roses": dict(
        title="Cavalier King Charles Spaniel Blanket with Roses, Velveteen Plush Throw, Pink Cottage Sofa Decor, Gift for Dog Moms",
        opener="Blenheim and tricolor Cavalier King Charles spaniels sit, nap and play among pink garden roses on a soft cream velveteen throw.",
        mood=("🐶", "CAVALIERS AND ROSES", "Chestnut, white and rose pink. Sweet, cozy and gentle."),
        love=[("Cavalier Spaniels", "silky ears, big hearts"), ("Garden Roses", "soft romantic blooms"), ("Cream Background", "light and bright"), PLUSH],
        where="Perfect for the sofa, the bed, a reading chair or snuggles with your pup.",
        ideal=["Living rooms", "Bedrooms", "Reading nooks", "Apartments", "Cottages", "Spring decor"],
        gift="A heartwarming gift for Cavalier owners, dog moms and dog lovers. Matches our Cavalier pillow.",
        closer="Snuggles and soft ears.",
        tags=["cavalier blanket", "cavalier gift", "dog blanket", "dog mom gift", "velveteen blanket", "dog lover gift", "cozy throw", "plush blanket", "sofa blanket", "rose blanket", "pink blanket", "spaniel gift", "pet lover gift"]),
    "sheep-lavender": dict(
        title="Sheep Blanket with Lavender, Velveteen Plush Throw, Purple Farmhouse Bedroom Decor, Gift for Homesteaders",
        opener="Fluffy white sheep and little lambs stand, graze and rest among purple lavender sprigs on a soft cream velveteen throw.",
        mood=("💜", "LAVENDER PASTURE", "Wool white, lavender purple and soft cream. Calm, sweet and cozy."),
        love=[("Sheep and Lambs", "soft wool, gentle faces"), ("Lavender", "calming purple sprigs"), ("Cream Background", "light and bright"), PLUSH],
        where="Perfect for the sofa, bed, nursery or farmhouse porch.",
        ideal=["Living rooms", "Bedrooms", "Nurseries", "Reading nooks", "Farmhouses", "Spring decor"],
        gift="A charming gift for sheep lovers, knitters, farm fans and homesteaders. Matches our sheep pillow.",
        closer="Soft as wool, calm as lavender.",
        tags=["sheep blanket", "sheep gift", "farm animal decor", "velveteen blanket", "homestead gift", "cozy throw", "plush blanket", "sofa blanket", "lavender blanket", "purple blanket", "spring blanket", "farmhouse decor", "knitter gift"]),
    "ginger-cats-marigolds": dict(
        title="Ginger Cat Blanket with Marigolds, Velveteen Plush Throw, Orange Cottage Sofa Decor, Gift for Feline Lovers",
        opener="Fluffy orange tabby cats sit, nap and stretch among golden marigolds on a soft cream velveteen throw.",
        mood=("🐱", "GOLDEN CAT NAP", "Ginger orange, marigold gold and soft cream. Warm, cheerful and cozy."),
        love=[("Ginger Cats", "fluffy and full of charm"), ("Marigolds", "bright golden blooms"), ("Cream Background", "light and soft"), PLUSH],
        where="Perfect for the sofa, bed, window seat or a cat nap of your own.",
        ideal=["Living rooms", "Bedrooms", "Window seats", "Reading nooks", "Cottages", "Boho homes"],
        gift="A lovely gift for cat moms, cat lovers and ginger cat owners. Matches our ginger cat pillow.",
        closer="Curl up like a cat.",
        tags=["cat blanket", "orange cat gift", "cat mom gift", "cat lover gift", "velveteen blanket", "marigold blanket", "cozy throw", "plush blanket", "sofa blanket", "orange blanket", "tabby cat throw", "kitty decor", "pet lover gift"]),
    "gray-horses-bluebells": dict(
        title="Gray Horse Blanket with Bluebells, Velveteen Plush Throw, Blue Farmhouse Bedroom Decor, Gift for Equestrians",
        opener="Dapple gray, white and bay horses stand and trot among delicate blue bluebells on a soft cream velveteen throw.",
        mood=("💙", "BLUEBELL RANCH", "Dapple silver, bluebell blue and soft cream. Calm, gentle and free."),
        love=[("Horses", "three colors, full of grace"), ("Bluebells", "delicate spring blooms"), ("Cream Background", "light and soft"), PLUSH],
        where="Perfect for the bed, sofa, a farmhouse or a horse girl's room.",
        ideal=["Bedrooms", "Living rooms", "Kids rooms", "Farmhouses", "Country homes", "Spring decor"],
        gift="A cheerful gift for horse lovers, riders and horse girls. Matches our gray horse canvas and pillow.",
        closer="Run wild, rest cozy.",
        tags=["horse blanket", "horse lover gift", "equestrian gift", "horse girl gift", "velveteen blanket", "cozy throw", "plush blanket", "sofa blanket", "bluebell blanket", "blue blanket", "gray horse throw", "country decor", "spring blanket"]),
    "fawns-wildflowers": dict(
        title="Fawn Blanket with Wildflowers, Velveteen Plush Throw, Woodland Nursery Decor, Cute Baby Deer Gift",
        opener="Sweet spotted fawns stand, rest and play among pink, yellow and blue wildflowers on a soft cream velveteen throw.",
        mood=("🌸", "WOODLAND MEADOW", "Fawn brown, wildflower pink and soft sage. Sweet, gentle and cozy."),
        love=[("Spotted Fawns", "soft, gentle and sweet"), ("Wildflowers", "pink, yellow and blue"), ("Cream Background", "light and bright"), PLUSH],
        where="Perfect for the nursery, kids room, bed or movie nights.",
        ideal=["Nurseries", "Kids rooms", "Bedrooms", "Living rooms", "Cottages", "Spring decor"],
        gift="A sweet baby shower, nursery or birthday gift for deer and nature lovers. Matches our fawn pillow.",
        closer="Wrapped in the woods.",
        tags=["fawn blanket", "deer blanket", "baby deer gift", "woodland nursery", "velveteen blanket", "baby shower gift", "cozy throw", "plush blanket", "sofa blanket", "wildflower throw", "nursery decor", "spring blanket", "nature lover gift"]),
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
    json.dump(out, open(f"{REPO}/listings/batch16.json", "w"), ensure_ascii=False, indent=1)
    print(len(out), "items", [len(v["title"]) for v in out.values()])
    for p in problems:
        print("PROBLEM", p)

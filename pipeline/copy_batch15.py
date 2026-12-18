"""Copy for batch15 (19 Dec 2026): 6 canvases, 6 pillows, 6 blankets -> listings/batch15.json
Theme: spring; cardinal-lilac, chestnut horse-poppies, frenchie, donkey, siamese, alpaca; matching sets."""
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
    ("cardinal-lilac-spring", "canvas",
     "Cardinal on Lilac Branch Canvas Wall Art, Spring Red Bird Oil Painting, Memorial Gift, Purple Farmhouse Living Room Decor",
     "A bright red cardinal perches on a branch of soft purple lilacs, with a misty spring garden and pale sky behind.",
     ("❤️", "LILAC SEASON", "Cardinal red, lilac purple and soft green. Gentle, hopeful and fresh."),
     [("Northern Cardinal", "a beloved symbol of hope"), ("Lilac Blooms", "fragrant spring clusters"), ("Misty Garden", "soft and dreamy"), OIL],
     "Lovely above a sofa, bed, mantel or breakfast table.",
     ["Living rooms", "Bedrooms", "Kitchens", "Entryways", "Farmhouse homes", "Spring decor"],
     "Many believe a cardinal means a loved one is near. A heartfelt sympathy, Mother's Day or birthday gift.",
     "When cardinals appear, angels are near.",
     ["cardinal wall art", "cardinal painting", "memorial gift", "sympathy gift", "lilac wall art", "spring wall art",
      "red bird art", "purple wall art", "oil painting print", "bird lover gift", "farmhouse decor", "canvas wall art", "remembrance gift"]),
    ("chestnut-horse-poppy-field", "canvas",
     "Chestnut Horse in Poppy Field Canvas Wall Art, Red Wildflower Oil Painting, Ranch Farmhouse Decor, Equestrian Gift",
     "A glossy chestnut horse stands in a meadow of red poppies, with soft rolling hills and a warm summer sky behind.",
     ("🌺", "POPPIES IN THE WIND", "Chestnut copper, poppy red and meadow green. Bold, warm and free."),
     [("Chestnut Horse", "glossy copper coat"), ("Red Poppies", "a meadow in bloom"), ("Summer Light", "warm and glowing"), OIL],
     "Beautiful above a sofa, bed, fireplace or in an office.",
     ["Living rooms", "Bedrooms", "Offices", "Ranch homes", "Farmhouses", "Western decor"],
     "A striking gift for horse lovers, riders and barn owners. Matches our horses and poppies blanket and pillow.",
     "Wild hearts bloom free.",
     ["horse wall art", "chestnut horse art", "poppy wall art", "horse painting", "equestrian gift", "horse lover gift",
      "ranch decor", "western wall art", "farmhouse decor", "red flower art", "oil painting print", "canvas wall art", "country decor"]),
    ("pink-tulips-watering-can", "canvas",
     "Pink Tulips in Vintage Watering Can Canvas Wall Art, Floral Still Life Oil Painting, Farmhouse Kitchen Decor, Mother's Day Gift",
     "A bunch of soft pink tulips spills from an old galvanized watering can on a rustic wooden bench, in gentle morning light.",
     ("🌷", "FRESH FROM THE GARDEN", "Tulip pink, weathered silver and fresh green. Soft, sweet and homey."),
     [("Pink Tulips", "spring's sweetest bloom"), ("Vintage Watering Can", "galvanized farmhouse charm"), ("Morning Light", "soft and warm"), OIL],
     "Lovely in a kitchen, dining room, entryway or above a bed.",
     ["Kitchens", "Dining rooms", "Entryways", "Bedrooms", "Farmhouse homes", "Spring decor"],
     "A sweet Mother's Day, birthday or housewarming gift for gardeners and flower lovers.",
     "Bloom where you are planted.",
     ["tulip wall art", "tulip painting", "pink flower art", "still life art", "floral wall art", "watering can art",
      "farmhouse decor", "kitchen wall art", "spring wall art", "gift for mom", "oil painting print", "canvas wall art", "gardener gift"]),
    ("covered-bridge-spring-creek", "canvas",
     "Red Covered Bridge Canvas Wall Art, Spring Creek Landscape Oil Painting, Country Farmhouse Decor, Housewarming Gift",
     "An old red covered bridge crosses a clear creek, framed by blossoming trees and fresh green hills in soft spring light.",
     ("🌳", "ACROSS THE OLD BRIDGE", "Barn red, blossom white and creek blue. Nostalgic, calm and warm."),
     [("Covered Bridge", "classic country charm"), ("Spring Creek", "clear, gentle water"), ("Blossoming Trees", "soft white blooms"), OIL],
     "Beautiful above a sofa, fireplace, desk or in a hallway.",
     ["Living rooms", "Offices", "Hallways", "Bedrooms", "Farmhouses", "Country homes"],
     "A warm housewarming gift, and a sweet memory of home for anyone who loves the countryside.",
     "Some roads lead home.",
     ["covered bridge art", "bridge painting", "creek wall art", "country landscape", "country wall art", "farmhouse decor",
      "spring wall art", "landscape painting", "housewarming gift", "rustic wall art", "oil painting print", "canvas wall art", "country decor"]),
    ("canada-geese-marsh-sunrise", "canvas",
     "Canada Geese Flying over Marsh Canvas Wall Art, Sunrise Wetland Oil Painting, Rustic Lodge Decor, Gift for Hunters",
     "A flock of Canada geese flies low over a misty marsh at sunrise, with golden reeds and still water glowing below.",
     ("🌅", "FIRST LIGHT FLIGHT", "Misty gold, goose brown and marsh blue. Calm, wild and peaceful."),
     [("Canada Geese", "a classic flight at dawn"), ("Misty Marsh", "golden reeds and water"), ("Sunrise Glow", "warm and quiet"), OIL],
     "Striking above a sofa, fireplace, desk or in a den.",
     ["Living rooms", "Dens", "Offices", "Cabins", "Lake houses", "Lodges"],
     "A great gift for hunters, bird watchers and outdoor lovers. Lovely for retirements and Father's Day.",
     "Follow the morning home.",
     ["geese wall art", "canada geese art", "waterfowl art", "marsh painting", "wetland art", "lodge decor",
      "bird wall art", "gift for hunters", "cabin wall art", "nature lover gift", "oil painting print", "canvas wall art", "rustic decor"]),
    ("black-bear-mountain-lake", "canvas",
     "Black Bear at Mountain Lake Canvas Wall Art, Wildlife Oil Painting, Rustic Cabin Lodge Decor, Gift for Outdoorsmen",
     "A black bear stands at the edge of a calm mountain lake, with tall pines and misty peaks reflected in the water.",
     ("🌲", "QUIET WILDERNESS", "Bear black, pine green and lake blue. Strong, calm and wild."),
     [("Black Bear", "strength of the wild"), ("Mountain Lake", "calm, clear reflections"), ("Pine Forest", "misty and deep"), OIL],
     "Striking above a sofa, fireplace, desk or bed.",
     ["Living rooms", "Dens", "Offices", "Cabins", "Lake houses", "Lodges"],
     "A great gift for hikers, campers and outdoor lovers. Perfect for a cabin or Father's Day.",
     "The mountains are calling.",
     ["bear wall art", "black bear art", "bear painting", "mountain lake art", "wildlife art", "lodge decor",
      "cabin wall art", "pine forest art", "outdoorsman gift", "nature lover gift", "oil painting print", "canvas wall art", "rustic decor"]),
    ("cardinal-lilac-branch", "pillow",
     "Cardinal Throw Pillow with Lilacs, Painted Red Bird Cushion, Purple Spring Farmhouse Sofa Decor, Memorial Gift",
     "A bright red cardinal perches on a branch of soft purple lilacs, painted on a soft cream cushion.",
     ("❤️", "LILAC AND LOVE", "Cardinal red, lilac purple and soft cream. Gentle, hopeful and warm."),
     [("Red Cardinal", "a cherished symbol of love"), ("Lilac Blooms", "fragrant spring clusters"), ("Cream Background", "light and fresh"), BOTH],
     "Perfect on a sofa, armchair, bed or porch swing.",
     ["Living rooms", "Bedrooms", "Reading nooks", "Sunrooms", "Farmhouse homes", "Spring decor"],
     "A comforting sympathy, Mother's Day or birthday gift. Matches our cardinal lilac canvas and blanket.",
     "Love never leaves us.",
     ["cardinal pillow", "cardinal gift", "memorial gift", "sympathy gift", "red bird pillow", "spring pillow",
      "farmhouse pillow", "purple pillow", "cushion cover", "sofa pillow", "bird lover gift", "gift for mom", "throw pillow"]),
    ("french-bulldog-peonies", "pillow",
     "French Bulldog Throw Pillow with Peonies, Painted Frenchie Cushion, Pink Cottage Sofa Decor, Gift for Dog Moms",
     "A sweet fawn French bulldog sits among pink peonies and green leaves, painted on a soft cream cushion.",
     ("🐶", "FRENCHIE IN BLOOM", "Fawn tan, peony pink and soft cream. Sweet, cozy and charming."),
     [("French Bulldog", "bat ears, big heart"), ("Pink Peonies", "lush romantic blooms"), ("Cream Background", "light and fresh"), BOTH],
     "Perfect on a sofa, bed, reading chair or dog nook.",
     ["Living rooms", "Bedrooms", "Reading nooks", "Apartments", "Cottages", "Spring decor"],
     "A heartwarming gift for Frenchie owners, dog moms and dog lovers. Matches our French bulldogs and peonies blanket.",
     "Home is where my Frenchie is.",
     ["frenchie pillow", "french bulldog gift", "dog mom gift", "dog pillow", "frenchie gift", "dog lover gift",
      "peony pillow", "pink pillow", "cushion cover", "sofa pillow", "cottage decor", "pet lover gift", "throw pillow"]),
    ("donkey-buttercups-farm", "pillow",
     "Donkey Throw Pillow with Buttercups, Painted Farm Animal Cushion, Yellow Farmhouse Sofa Decor, Gift for Homesteaders",
     "A gentle gray donkey with soft fuzzy ears stands among yellow buttercups and wildflowers, painted on a soft cream cushion.",
     ("🌼", "BUTTERCUP MEADOW", "Donkey gray, buttercup yellow and soft cream. Sweet, calm and cheerful."),
     [("Gray Donkey", "fuzzy ears, gentle soul"), ("Buttercups", "sunny meadow flowers"), ("Cream Background", "light and fresh"), BOTH],
     "Perfect on a sofa, bed, kitchen bench or porch swing.",
     ["Living rooms", "Bedrooms", "Kitchens", "Kids rooms", "Farmhouses", "Spring decor"],
     "A charming gift for donkey lovers, farm fans and homesteaders. Matches our donkeys and buttercups blanket.",
     "Stay humble, stay kind.",
     ["donkey pillow", "donkey gift", "farm animal decor", "farmhouse pillow", "homestead gift", "buttercup pillow",
      "spring pillow", "yellow pillow", "cushion cover", "sofa pillow", "animal lover gift", "kitchen decor", "throw pillow"]),
    ("siamese-cat-hydrangeas", "pillow",
     "Siamese Cat Throw Pillow with Blue Hydrangeas, Painted Kitty Cushion, Cottage Sofa Decor, Gift for Feline Lovers",
     "A graceful Siamese cat with blue eyes sits among soft blue hydrangea blooms, painted on a soft cream cushion.",
     ("🐱", "BLUE EYES, BLUE BLOOMS", "Siamese cream, hydrangea blue and soft green. Elegant, calm and cozy."),
     [("Siamese Cat", "blue eyes, velvet points"), ("Blue Hydrangeas", "full cottage blooms"), ("Cream Background", "light and fresh"), BOTH],
     "Perfect on a sofa, bed, window seat or reading chair.",
     ["Living rooms", "Bedrooms", "Window seats", "Reading nooks", "Cottages", "Coastal homes"],
     "A lovely gift for cat moms, cat lovers and Siamese owners. Matches our Siamese cats and hydrangeas blanket.",
     "Purrfectly in bloom.",
     ["siamese cat pillow", "cat pillow", "cat mom gift", "cat lover gift", "kitty pillow", "hydrangea pillow",
      "blue pillow", "spring pillow", "cushion cover", "sofa pillow", "cottage decor", "pet lover gift", "throw pillow"]),
    ("alpaca-wildflowers", "pillow",
     "Alpaca Throw Pillow with Wildflowers, Painted Llama Cushion, Boho Cottage Sofa Decor, Cute Gift for Animal Lovers",
     "A fluffy cream alpaca with a sweet smile stands among pink, yellow and blue wildflowers, painted on a soft cream cushion.",
     ("🌸", "FLUFFY AND FLORAL", "Alpaca cream, wildflower pink and soft sage. Sweet, playful and cozy."),
     [("Fluffy Alpaca", "soft wool, sweet smile"), ("Wildflowers", "pink, yellow and blue"), ("Cream Background", "light and fresh"), BOTH],
     "Perfect on a sofa, bed, kids room or reading nook.",
     ["Living rooms", "Bedrooms", "Kids rooms", "Nurseries", "Cottages", "Spring decor"],
     "A charming gift for alpaca and llama lovers, teens and animal fans. Matches our alpacas and wildflowers blanket.",
     "No prob-llama.",
     ["alpaca pillow", "alpaca gift", "llama pillow", "llama gift", "animal lover gift", "wildflower pillow",
      "spring pillow", "boho pillow", "cushion cover", "sofa pillow", "cottage decor", "kids room decor", "throw pillow"]),
    ("chestnut-horse-poppies", "pillow",
     "Chestnut Horse Throw Pillow with Poppies, Painted Equestrian Cushion, Red Ranch Sofa Decor, Gift for Riders",
     "A chestnut horse with a flowing mane stands among bright red poppies, painted on a soft cream cushion.",
     ("🌺", "POPPY MEADOW", "Chestnut copper, poppy red and soft cream. Warm, bold and cozy."),
     [("Chestnut Horse", "glossy copper coat"), ("Red Poppies", "bright meadow blooms"), ("Cream Background", "light and fresh"), BOTH],
     "Perfect on a sofa, bed, reading chair or in a horse girl's room.",
     ["Living rooms", "Bedrooms", "Kids rooms", "Ranch homes", "Farmhouses", "Western decor"],
     "A cheerful gift for horse lovers, riders and horse girls. Matches our chestnut horse canvas and poppies blanket.",
     "Happiness is a horse in bloom.",
     ["horse pillow", "horse lover gift", "equestrian gift", "horse girl gift", "poppy pillow", "red pillow",
      "ranch decor", "western pillow", "cushion cover", "sofa pillow", "farmhouse pillow", "summer pillow", "throw pillow"]),
]

BLANKETS = {
    "cardinals-lilacs": dict(
        title="Cardinal Blanket with Lilacs, Velveteen Plush Throw, Purple Spring Farmhouse Sofa Decor, Memorial Gift",
        opener="Red cardinals perch and fly among soft purple lilac sprigs and fresh green leaves on a soft cream velveteen throw.",
        mood=("❤️", "WRAPPED IN LILACS", "Cardinal red, lilac purple and soft cream. Cozy, hopeful and gentle."),
        love=[("Red Cardinals", "a cherished symbol of love"), ("Lilac Blooms", "fragrant spring clusters"), ("Cream Background", "light and fresh"), PLUSH],
        where="Perfect for the sofa, bed, a reading chair or porch evenings.",
        ideal=["Living rooms", "Bedrooms", "Reading nooks", "Sunrooms", "Farmhouse homes", "Spring decor"],
        gift="A comforting sympathy, Mother's Day or birthday gift. Matches our cardinal lilac canvas and pillow.",
        closer="Love that stays close.",
        tags=["cardinal blanket", "cardinal gift", "memorial gift", "sympathy gift", "velveteen blanket", "red bird throw", "cozy throw", "plush blanket", "sofa blanket", "spring blanket", "purple blanket", "gift for mom", "bird lover gift"]),
    "french-bulldogs-peonies": dict(
        title="French Bulldog Blanket with Peonies, Velveteen Plush Throw, Pink Cottage Sofa Decor, Gift for Dog Moms",
        opener="Fawn, brindle and cream French bulldogs sit, nap and play among pink peonies on a soft cream velveteen throw.",
        mood=("🐶", "FRENCHIES AND FLOWERS", "Fawn tan, peony pink and soft cream. Sweet, cozy and playful."),
        love=[("French Bulldogs", "bat ears, big hearts"), ("Pink Peonies", "lush romantic blooms"), ("Cream Background", "light and bright"), PLUSH],
        where="Perfect for the sofa, the bed, a reading chair or snuggles with your pup.",
        ideal=["Living rooms", "Bedrooms", "Reading nooks", "Apartments", "Cottages", "Spring decor"],
        gift="A heartwarming gift for Frenchie owners, dog moms and dog lovers. Matches our French bulldog pillow.",
        closer="Snorts, snuggles and love.",
        tags=["frenchie blanket", "french bulldog gift", "dog blanket", "dog mom gift", "velveteen blanket", "dog lover gift", "cozy throw", "plush blanket", "sofa blanket", "peony blanket", "pink blanket", "spring blanket", "pet lover gift"]),
    "donkeys-buttercups": dict(
        title="Donkey Blanket with Buttercups, Velveteen Plush Throw, Yellow Farmhouse Bedroom Decor, Gift for Homesteaders",
        opener="Gentle gray and brown donkeys stand, graze and rest among little yellow buttercups on a soft cream velveteen throw.",
        mood=("🌼", "DONKEYS IN THE MEADOW", "Donkey gray, buttercup yellow and soft cream. Sweet, calm and cheerful."),
        love=[("Donkeys", "fuzzy ears, gentle souls"), ("Buttercups", "sunny meadow flowers"), ("Cream Background", "light and bright"), PLUSH],
        where="Perfect for the sofa, bed, kids room or farmhouse porch.",
        ideal=["Living rooms", "Bedrooms", "Kids rooms", "Reading nooks", "Farmhouses", "Spring decor"],
        gift="A charming gift for donkey lovers, farm fans and homesteaders. Matches our donkey pillow.",
        closer="Cozy, calm and kind.",
        tags=["donkey blanket", "donkey gift", "farm animal decor", "velveteen blanket", "homestead gift", "cozy throw", "plush blanket", "sofa blanket", "buttercup blanket", "yellow blanket", "spring blanket", "farmhouse decor", "animal lover gift"]),
    "siamese-cats-hydrangeas": dict(
        title="Siamese Cat Blanket with Hydrangeas, Velveteen Plush Throw, Blue Cottage Sofa Decor, Gift for Feline Lovers",
        opener="Blue-eyed Siamese cats sit, nap and stretch among soft blue hydrangea blooms on a soft cream velveteen throw.",
        mood=("🐱", "BLUE BLOOMS AND PURRS", "Siamese cream, hydrangea blue and soft green. Elegant, cozy and calm."),
        love=[("Siamese Cats", "blue eyes, velvet points"), ("Blue Hydrangeas", "full cottage blooms"), ("Cream Background", "light and soft"), PLUSH],
        where="Perfect for the sofa, bed, window seat or a cat nap of your own.",
        ideal=["Living rooms", "Bedrooms", "Window seats", "Reading nooks", "Cottages", "Coastal homes"],
        gift="A lovely gift for cat moms, cat lovers and Siamese owners. Matches our Siamese cat pillow.",
        closer="Curl up like a cat.",
        tags=["cat blanket", "siamese cat gift", "cat mom gift", "cat lover gift", "velveteen blanket", "hydrangea blanket", "cozy throw", "plush blanket", "sofa blanket", "blue blanket", "spring blanket", "kitty decor", "pet lover gift"]),
    "alpacas-wildflowers": dict(
        title="Alpaca Blanket with Wildflowers, Velveteen Plush Throw, Boho Kids Room Decor, Cute Gift for Llama Lovers",
        opener="Fluffy cream, brown and gray alpacas stand and play among pink, yellow and blue wildflowers on a soft cream velveteen throw.",
        mood=("🌸", "FLUFFY MEADOW", "Alpaca cream, wildflower pink and soft sage. Sweet, playful and cozy."),
        love=[("Alpacas", "soft wool, sweet smiles"), ("Wildflowers", "pink, yellow and blue"), ("Cream Background", "light and bright"), PLUSH],
        where="Perfect for the bed, sofa, a kids room or movie nights.",
        ideal=["Bedrooms", "Living rooms", "Kids rooms", "Nurseries", "Cottages", "Spring decor"],
        gift="A sweet gift for alpaca and llama lovers, teens and animal fans. Matches our alpaca pillow.",
        closer="Wrapped in fluff.",
        tags=["alpaca blanket", "alpaca gift", "llama blanket", "llama gift", "velveteen blanket", "animal lover gift", "cozy throw", "plush blanket", "sofa blanket", "wildflower throw", "boho blanket", "spring blanket", "kids room decor"]),
    "horses-poppies": dict(
        title="Horse Blanket with Poppies, Velveteen Plush Throw, Red Ranch Bedroom Decor, Gift for Equestrians",
        opener="Chestnut, bay and gray horses stand and trot among bright red poppies on a soft cream velveteen throw.",
        mood=("🌺", "POPPY RANCH", "Chestnut copper, poppy red and soft cream. Warm, bold and free."),
        love=[("Horses", "three colors, full of grace"), ("Red Poppies", "bright meadow blooms"), ("Cream Background", "light and warm"), PLUSH],
        where="Perfect for the bed, sofa, a ranch house or a horse girl's room.",
        ideal=["Bedrooms", "Living rooms", "Kids rooms", "Ranch homes", "Farmhouses", "Western decor"],
        gift="A cheerful gift for horse lovers, riders and horse girls. Matches our chestnut horse canvas and pillow.",
        closer="Run wild, rest cozy.",
        tags=["horse blanket", "horse lover gift", "equestrian gift", "horse girl gift", "velveteen blanket", "cozy throw", "plush blanket", "sofa blanket", "poppy blanket", "red blanket", "ranch decor", "western blanket", "summer blanket"]),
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
    json.dump(out, open(f"{REPO}/listings/batch15.json", "w"), ensure_ascii=False, indent=1)
    print(len(out), "items", [len(v["title"]) for v in out.values()])
    for p in problems:
        print("PROBLEM", p)

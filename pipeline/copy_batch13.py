"""Copy for batch13 (15 Dec 2026): 6 canvases, 6 pillows, 6 blankets -> listings/batch13.json
Theme: spring and Mother's/Father's Day; cardinal, lab, pig, koala, calico, horses; matching sets."""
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
    ("cardinal-redbud-spring", "canvas",
     "Cardinal on Redbud Branch Canvas Wall Art, Spring Red Bird Oil Painting, Memorial Gift, Farmhouse Living Room Decor",
     "A bright red cardinal rests on a branch of blooming pink-purple redbud, with fresh green buds and a soft spring garden behind.",
     ("❤️", "SPRING IN FULL COLOR", "Cardinal red, redbud pink and soft garden green. Hopeful, warm and fresh."),
     [("Northern Cardinal", "a beloved symbol of hope"), ("Redbud Blossoms", "the first color of spring"), ("Soft Garden Glow", "gentle blurred background"), OIL],
     "Lovely above a sofa, bed, mantel or dining table.",
     ["Living rooms", "Bedrooms", "Dining rooms", "Entryways", "Farmhouse homes", "Spring decor"],
     "Many believe a cardinal means a loved one is near. A heartfelt sympathy, Mother's Day or birthday gift.",
     "When cardinals appear, angels are near.",
     ["cardinal wall art", "cardinal painting", "memorial gift", "sympathy gift", "redbud wall art", "spring wall art",
      "red bird art", "oil painting print", "bird lover gift", "gift for mom", "farmhouse decor", "canvas wall art", "remembrance gift"]),
    ("horses-bluebonnet-field", "canvas",
     "Horses in Bluebonnet Field Canvas Wall Art, Texas Wildflower Oil Painting, Ranch Farmhouse Decor, Equestrian Gift",
     "A chestnut and a palomino horse graze side by side in a wide field of blue bluebonnets beneath an old oak at golden evening.",
     ("🐴", "GOLDEN HOUR ON THE RANCH", "Bluebonnet blue, golden light and warm chestnut. Peaceful, open and calm."),
     [("Two Horses", "chestnut and palomino friends"), ("Bluebonnets", "a classic spring wildflower"), ("Old Oak", "rolling hills and evening glow"), OIL],
     "Beautiful above a sofa, bed, fireplace or in an office.",
     ["Living rooms", "Bedrooms", "Offices", "Ranch homes", "Farmhouses", "Western decor"],
     "A meaningful gift for horse lovers, riders and anyone who loves Texas springs. Matches our horses and bluebonnets blanket.",
     "Wide open fields and gentle hearts.",
     ["horse wall art", "horse painting", "bluebonnet art", "texas wall art", "wildflower painting", "equestrian gift",
      "horse lover gift", "ranch decor", "western wall art", "farmhouse decor", "oil painting print", "canvas wall art", "country decor"]),
    ("carolina-wren-apple-blossoms", "canvas",
     "Carolina Wren on Apple Blossoms Canvas Wall Art, Spring Songbird Oil Painting, Cottage Kitchen Decor, Gift for Bird Watchers",
     "A small brown Carolina wren sings from a branch of white and pink apple blossoms under a soft pale blue spring sky.",
     ("🌸", "A LITTLE SONG OF SPRING", "Warm brown, blossom pink and pale sky blue. Gentle, sweet and airy."),
     [("Carolina Wren", "small bird, big song"), ("Apple Blossoms", "white and blush pink"), ("Pale Spring Sky", "light and calm"), OIL],
     "Sweet in a kitchen, breakfast nook, bedroom or sunroom.",
     ["Kitchens", "Breakfast nooks", "Bedrooms", "Sunrooms", "Cottages", "Spring decor"],
     "A charming gift for bird watchers, gardeners and moms. Lovely for Mother's Day, birthdays and housewarmings.",
     "Small joys make a happy home.",
     ["wren wall art", "songbird painting", "apple blossom art", "spring wall art", "bird wall art", "bird watcher gift",
      "cottage decor", "kitchen wall art", "oil painting print", "farmhouse decor", "gift for gardener", "mothers day gift", "canvas wall art"]),
    ("trout-mountain-stream", "canvas",
     "Rainbow Trout Leaping Canvas Wall Art, Mountain Stream Oil Painting, Rustic Cabin Lodge Decor, Gift for Fishermen",
     "A rainbow trout leaps from a clear rushing mountain stream, with mossy rocks, tall pines and a misty snowy peak behind.",
     ("🎣", "THE ONE THAT DIDN'T GET AWAY", "River blue, pine green and rainbow shimmer. Fresh, wild and alive."),
     [("Rainbow Trout", "caught mid-leap"), ("Mountain Stream", "clear, cold and rushing"), ("Pines and Peak", "soft morning mist"), OIL],
     "Great in a cabin, den, office, man cave or lake house.",
     ["Cabins", "Dens", "Offices", "Lake houses", "Man caves", "Lodge decor"],
     "A perfect gift for fishermen, fly fishers and outdoorsmen. Great for Father's Day, birthdays and retirements.",
     "Gone fishing, in spirit.",
     ["trout wall art", "fishing wall art", "fly fishing gift", "gift for fisherman", "cabin wall art", "lodge decor",
      "fish painting", "mountain wall art", "fathers day gift", "rustic wall art", "man cave decor", "oil painting print", "canvas wall art"]),
    ("pink-peonies-white-pitcher", "canvas",
     "Pink Peonies in White Pitcher Canvas Wall Art, Floral Still Life Oil Painting, Farmhouse Kitchen Decor, Mother's Day Gift",
     "A lush bouquet of pink and blush peonies fills a white ironstone pitcher on a rustic farmhouse table, a few petals fallen beside it.",
     ("🌷", "FRESH FROM THE GARDEN", "Peony pink, creamy white and warm wood. Romantic, soft and timeless."),
     [("Pink Peonies", "full, lush blooms"), ("Ironstone Pitcher", "classic farmhouse charm"), ("Window Light", "soft and warm"), OIL],
     "Lovely in a kitchen, dining room, bedroom or entryway.",
     ["Kitchens", "Dining rooms", "Bedrooms", "Entryways", "Farmhouses", "Spring decor"],
     "A timeless gift for moms, grandmas and flower lovers. Beautiful for Mother's Day, birthdays and housewarmings.",
     "Blooms that never fade.",
     ["peony wall art", "peony painting", "floral still life", "flower wall art", "farmhouse decor", "kitchen wall art",
      "mothers day gift", "pink floral art", "oil painting print", "spring wall art", "gift for mom", "cottage decor", "canvas wall art"]),
    ("bald-eagle-misty-lake", "canvas",
     "Bald Eagle on Pine Branch Canvas Wall Art, Misty Mountain Lake Oil Painting, Rustic Cabin Decor, Patriotic Gift for Dad",
     "A majestic bald eagle keeps watch from a weathered pine branch above a misty mountain lake as the sun rises over the forest.",
     ("🦅", "STRENGTH AND FREEDOM", "Sunrise gold, misty blue and evergreen. Bold, proud and peaceful."),
     [("Bald Eagle", "a symbol of freedom"), ("Mountain Lake", "soft sunrise mist"), ("Evergreen Shore", "deep forest calm"), OIL],
     "Striking above a fireplace, desk, sofa or in a den.",
     ["Living rooms", "Offices", "Dens", "Cabins", "Lake houses", "Lodge decor"],
     "A proud gift for dads, veterans and nature lovers. Great for Father's Day, birthdays and retirements.",
     "Rise above, like the eagle.",
     ["eagle wall art", "bald eagle art", "patriotic decor", "gift for dad", "cabin wall art", "lodge decor",
      "lake wall art", "wildlife painting", "fathers day gift", "veteran gift", "rustic wall art", "oil painting print", "canvas wall art"]),
    ("cardinal-redbud-branch", "pillow",
     "Cardinal Throw Pillow with Redbud Blossoms, Painted Red Bird Cushion, Spring Farmhouse Sofa Decor, Memorial Gift",
     "A bright red cardinal perches on a branch of pink-purple redbud blossoms, painted on a soft cream cushion.",
     ("❤️", "A SIGN OF SPRING", "Cardinal red, redbud pink and soft cream. Hopeful, fresh and warm."),
     [("Red Cardinal", "a cherished symbol of love"), ("Redbud Blossoms", "first color of spring"), ("Cream Background", "light and fresh"), BOTH],
     "Perfect on a sofa, armchair, bed or porch swing.",
     ["Living rooms", "Bedrooms", "Reading nooks", "Sunrooms", "Farmhouse homes", "Spring decor"],
     "A comforting sympathy, Mother's Day or birthday gift. Matches our cardinal redbud canvas and blanket.",
     "Love never leaves us.",
     ["cardinal pillow", "cardinal gift", "memorial gift", "sympathy gift", "red bird pillow", "spring pillow",
      "farmhouse pillow", "cushion cover", "sofa pillow", "bird lover gift", "gift for mom", "redbud decor", "throw pillow"]),
    ("yellow-lab-puppy-tulips", "pillow",
     "Yellow Lab Puppy Throw Pillow with Tulips, Painted Dog Cushion, Spring Cottage Sofa Decor, Gift for Labrador Moms",
     "A sweet yellow Labrador puppy sits among pink, yellow and red tulips, painted on a soft cream cushion.",
     ("🐶", "PUPPY IN THE TULIPS", "Golden yellow, tulip pink and soft cream. Happy, sweet and bright."),
     [("Yellow Lab Puppy", "full of love"), ("Spring Tulips", "pink, yellow and red"), ("Cream Background", "light and fresh"), BOTH],
     "Perfect on a sofa, bed, reading chair or dog nook.",
     ["Living rooms", "Bedrooms", "Reading nooks", "Kids rooms", "Cottages", "Spring decor"],
     "A heartwarming gift for Labrador owners, dog moms and dog lovers. Matches our yellow labs and tulips blanket.",
     "Home is where my lab is.",
     ["labrador pillow", "yellow lab gift", "dog mom gift", "dog pillow", "puppy pillow", "dog lover gift",
      "tulip pillow", "spring pillow", "cushion cover", "sofa pillow", "cottage decor", "pet lover gift", "throw pillow"]),
    ("piglet-daisies-farm", "pillow",
     "Pig Throw Pillow with Daisies, Painted Piglet Cushion, Farmhouse Kitchen Decor, Homestead Gift",
     "A cute pink piglet sits among white daisies and little wildflowers, painted on a soft cream cushion.",
     ("🐷", "HOG HEAVEN", "Piglet pink, daisy white and fresh green. Sweet, cheerful and cozy."),
     [("Pink Piglet", "too cute to resist"), ("White Daisies", "fresh farm flowers"), ("Cream Background", "light and bright"), BOTH],
     "Perfect on a sofa, bed, kitchen bench or porch chair.",
     ["Living rooms", "Bedrooms", "Kitchens", "Kids rooms", "Farmhouses", "Spring decor"],
     "A fun gift for pig lovers, farm fans and homesteaders. Matches our piglets and daisies blanket.",
     "Happy as a pig in daisies.",
     ["pig pillow", "pig lover gift", "piglet decor", "farmhouse pillow", "farm animal decor", "daisy pillow",
      "spring pillow", "cushion cover", "sofa pillow", "kitchen decor", "homestead gift", "cute pig gift", "throw pillow"]),
    ("koala-eucalyptus-blossoms", "pillow",
     "Koala Throw Pillow with Eucalyptus, Painted Cute Animal Cushion, Sage Green Bedroom Decor, Gift for Teens",
     "A cuddly koala hugs a eucalyptus branch with soft green leaves and tiny pale flowers, painted on a soft cream cushion.",
     ("🐨", "HUG IT OUT", "Soft grey, sage green and cream. Calm, gentle and cozy."),
     [("Cute Koala", "a cuddly little friend"), ("Eucalyptus", "sage green leaves and blossoms"), ("Cream Background", "light and calm"), BOTH],
     "Perfect on a bed, sofa, dorm chair or nursery glider.",
     ["Bedrooms", "Living rooms", "Dorm rooms", "Nurseries", "Kids rooms", "Reading nooks"],
     "A sweet gift for koala fans, teens, students and animal lovers. Matches our koalas and eucalyptus blanket.",
     "Hugs make everything better.",
     ["koala pillow", "koala gift", "cute animal pillow", "eucalyptus pillow", "sage green decor", "dorm decor",
      "gift for teen", "nursery decor", "cushion cover", "sofa pillow", "animal lover gift", "kids room decor", "throw pillow"]),
    ("calico-cat-peonies", "pillow",
     "Calico Cat Throw Pillow with Peonies, Painted Kitty Cushion, Romantic Cottage Sofa Decor, Gift for Mom",
     "A fluffy calico cat sits among lush pink peonies, painted on a soft cream cushion.",
     ("🐱", "PURRFECTLY IN BLOOM", "Calico orange, peony pink and soft cream. Sweet, romantic and cozy."),
     [("Calico Cat", "orange, black and white fluff"), ("Pink Peonies", "full romantic blooms"), ("Cream Background", "light and soft"), BOTH],
     "Perfect on a sofa, bed, window seat or reading chair.",
     ["Living rooms", "Bedrooms", "Window seats", "Reading nooks", "Cottages", "Spring decor"],
     "A lovely gift for cat moms, cat lovers and calico owners. Matches our calico cats and peonies blanket.",
     "Home is where the cat is.",
     ["calico cat pillow", "cat pillow", "cat mom gift", "cat lover gift", "peony pillow", "kitty decor",
      "spring pillow", "floral pillow", "cushion cover", "sofa pillow", "cottage decor", "pet lover gift", "throw pillow"]),
    ("goose-tulips-farmhouse", "pillow",
     "Goose Throw Pillow with Tulips, Painted Farm Bird Cushion, Spring Farmhouse Kitchen Decor, Gift for Homesteaders",
     "A white farm goose stands among red and yellow tulips beside a little wicker basket of blooms, painted on a soft cream cushion.",
     ("🌷", "SPRING ON THE FARM", "Goose white, tulip red and sunny yellow. Charming, bright and homey."),
     [("Farm Goose", "classic country charm"), ("Tulips", "red and yellow blooms"), ("Wicker Basket", "a sweet farmhouse touch"), BOTH],
     "Perfect on a sofa, kitchen bench, porch swing or bed.",
     ["Living rooms", "Kitchens", "Porches", "Bedrooms", "Farmhouses", "Spring decor"],
     "A cheerful gift for homesteaders, farm lovers and moms. Lovely for Easter, Mother's Day and housewarmings.",
     "Bloom where you are planted.",
     ["goose pillow", "farmhouse pillow", "farm animal decor", "tulip pillow", "spring pillow", "easter decor",
      "homestead gift", "country decor", "cushion cover", "sofa pillow", "kitchen decor", "gift for mom", "throw pillow"]),
]

BLANKETS = {
    "cardinals-redbud": dict(
        title="Cardinal Blanket with Redbud Blossoms, Velveteen Plush Throw, Spring Farmhouse Sofa Decor, Memorial Gift",
        opener="Red cardinals perch and fly among pink-purple redbud sprigs and fresh green leaves on a soft cream velveteen throw.",
        mood=("❤️", "WRAPPED IN SPRING", "Cardinal red, redbud pink and soft cream. Cozy, hopeful and warm."),
        love=[("Red Cardinals", "a cherished symbol of love"), ("Redbud Blossoms", "first color of spring"), ("Cream Background", "light and fresh"), PLUSH],
        where="Perfect for the sofa, bed, a reading chair or porch evenings.",
        ideal=["Living rooms", "Bedrooms", "Reading nooks", "Sunrooms", "Farmhouse homes", "Spring decor"],
        gift="A comforting sympathy, Mother's Day or birthday gift. Matches our cardinal redbud canvas and pillow.",
        closer="Love that stays close.",
        tags=["cardinal blanket", "cardinal gift", "memorial gift", "sympathy gift", "velveteen blanket", "red bird throw", "cozy throw", "plush blanket", "sofa blanket", "spring blanket", "redbud decor", "gift for mom", "bird lover gift"]),
    "yellow-labs-tulips": dict(
        title="Yellow Lab Blanket with Tulips, Velveteen Plush Throw, Spring Cottage Sofa Decor, Gift for Labrador Moms",
        opener="Yellow Labradors and puppies sit, play and nap among pink, yellow and red tulips on a soft cream velveteen throw.",
        mood=("🐶", "TULIP TIME", "Golden yellow, tulip pink and soft cream. Happy, cozy and bright."),
        love=[("Yellow Labs", "playful dogs and puppies"), ("Spring Tulips", "pink, yellow and red"), ("Cream Background", "light and bright"), PLUSH],
        where="Perfect for the sofa, the bed, a reading chair or snuggles with your pup.",
        ideal=["Living rooms", "Bedrooms", "Reading nooks", "Kids rooms", "Cottages", "Spring decor"],
        gift="A heartwarming gift for Labrador owners, dog moms and dog lovers. Matches our yellow lab puppy pillow.",
        closer="Every day is better with a lab.",
        tags=["labrador blanket", "yellow lab gift", "dog blanket", "dog mom gift", "velveteen blanket", "dog lover gift", "cozy throw", "plush blanket", "sofa blanket", "puppy blanket", "tulip blanket", "spring blanket", "pet lover gift"]),
    "piglets-daisies": dict(
        title="Pig Blanket with Daisies, Velveteen Plush Throw, Farmhouse Sofa Decor, Cute Homestead Gift",
        opener="Cute pink piglets sit, roll and trot among white daisies and little wildflower sprigs on a soft cream velveteen throw.",
        mood=("🐷", "PIGS IN THE DAISIES", "Piglet pink, daisy white and fresh green. Sweet, playful and cozy."),
        love=[("Pink Piglets", "too cute to resist"), ("White Daisies", "fresh farm flowers"), ("Cream Background", "light and bright"), PLUSH],
        where="Perfect for the sofa, bed, kids room or farmhouse porch.",
        ideal=["Living rooms", "Bedrooms", "Kids rooms", "Reading nooks", "Farmhouses", "Spring decor"],
        gift="A fun gift for pig lovers, farm fans and homesteaders. Matches our piglet and daisies pillow.",
        closer="Snug as a pig in a blanket.",
        tags=["pig blanket", "pig lover gift", "piglet throw", "velveteen blanket", "farm animal decor", "cozy throw", "plush blanket", "sofa blanket", "daisy blanket", "spring blanket", "farmhouse decor", "homestead gift", "cute pig gift"]),
    "koalas-eucalyptus": dict(
        title="Koala Blanket with Eucalyptus, Velveteen Plush Throw, Sage Green Bedroom Decor, Cute Gift for Teens",
        opener="Cuddly koalas hug little branches and sit among eucalyptus sprigs with pale flowers on a soft cream velveteen throw.",
        mood=("🐨", "COZY KOALA HUGS", "Soft grey, sage green and cream. Calm, gentle and dreamy."),
        love=[("Koalas", "fluffy and adorable"), ("Eucalyptus", "sage green leaves and blossoms"), ("Cream Background", "light and calm"), PLUSH],
        where="Perfect for the bed, sofa, a dorm room or movie nights.",
        ideal=["Bedrooms", "Dorm rooms", "Kids rooms", "Nurseries", "Living rooms", "Reading nooks"],
        gift="A sweet gift for koala fans, teens, students and animal lovers. Matches our koala pillow.",
        closer="Hold on to what you love.",
        tags=["koala blanket", "koala gift", "cute animal throw", "velveteen blanket", "eucalyptus decor", "sage green throw", "gift for teen", "cozy throw", "plush blanket", "sofa blanket", "dorm decor", "nursery blanket", "animal lover gift"]),
    "calico-cats-peonies": dict(
        title="Calico Cat Blanket with Peonies, Velveteen Plush Throw, Romantic Cottage Sofa Decor, Gift for Kitty Moms",
        opener="Fluffy calico cats sit, nap and stretch among pink peony blooms and buds on a soft cream velveteen throw.",
        mood=("🐱", "PEONIES AND PURRS", "Calico orange, peony pink and soft cream. Romantic, cozy and sweet."),
        love=[("Calico Cats", "orange, black and white fluff"), ("Pink Peonies", "full romantic blooms"), ("Cream Background", "light and soft"), PLUSH],
        where="Perfect for the sofa, bed, window seat or a cat nap of your own.",
        ideal=["Living rooms", "Bedrooms", "Window seats", "Reading nooks", "Cottages", "Spring decor"],
        gift="A lovely gift for cat moms, cat lovers and calico owners. Matches our calico cat pillow.",
        closer="Curl up like a cat.",
        tags=["cat blanket", "calico cat gift", "cat mom gift", "cat lover gift", "velveteen blanket", "peony blanket", "cozy throw", "plush blanket", "sofa blanket", "floral throw", "spring blanket", "kitty decor", "pet lover gift"]),
    "horses-bluebonnets": dict(
        title="Horse Blanket with Bluebonnets, Velveteen Plush Throw, Texas Ranch Bedroom Decor, Gift for Equestrians",
        opener="Chestnut, palomino, grey and bay horses stand and trot among blue bluebonnet stems on a soft cream velveteen throw.",
        mood=("🐴", "BLUEBONNET SEASON", "Bluebonnet blue, warm chestnut and soft cream. Fresh, calm and free."),
        love=[("Horses", "four colors, full of grace"), ("Bluebonnets", "a classic spring wildflower"), ("Cream Background", "light and fresh"), PLUSH],
        where="Perfect for the bed, sofa, a ranch house or a horse girl's room.",
        ideal=["Bedrooms", "Living rooms", "Kids rooms", "Ranch homes", "Farmhouses", "Western decor"],
        gift="A meaningful gift for horse lovers, riders and Texans. Matches our horses in bluebonnet field canvas.",
        closer="Happiness is a horse in bloom.",
        tags=["horse blanket", "horse lover gift", "equestrian gift", "velveteen blanket", "bluebonnet decor", "texas gift", "cozy throw", "plush blanket", "sofa blanket", "western blanket", "horse girl gift", "spring blanket", "ranch decor"]),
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
    json.dump(out, open(f"{REPO}/listings/batch13.json", "w"), ensure_ascii=False, indent=1)
    print(len(out), "items", [len(v["title"]) for v in out.values()])
    for p in problems:
        print("PROBLEM", p)

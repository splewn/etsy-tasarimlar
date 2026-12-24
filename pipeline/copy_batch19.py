"""Copy for batch19 (25 Dec 2026): 6 canvases, 6 pillows, 6 blankets -> listings/batch19.json
Theme: spring; cardinal pussy willow, buckskin tulips, bernese, maine coon, field mouse, barn swallow; matching sets."""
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
    ("cardinal-pussy-willow-spring", "canvas",
     "Cardinal on Pussy Willow Branch Canvas Wall Art, Early Spring Red Bird Oil Painting, Memorial Gift, Farmhouse Living Room Decor",
     "A bright red cardinal perches on a branch of soft silver pussy willow catkins, with a pale misty spring sky behind.",
     ("❤️", "FIRST SIGNS OF SPRING", "Cardinal red, willow silver and soft sky blue. Gentle, hopeful and calm."),
     [("Northern Cardinal", "a beloved symbol of hope"), ("Pussy Willow", "soft silver catkins"), ("Misty Sky", "light and peaceful"), OIL],
     "Lovely above a sofa, bed, mantel or breakfast table.",
     ["Living rooms", "Bedrooms", "Entryways", "Dining rooms", "Farmhouse homes", "Spring decor"],
     "Many believe a cardinal means a loved one is near. A heartfelt sympathy, Mother's Day or birthday gift. Matches our cardinal pussy willow pillow and blanket.",
     "When cardinals appear, angels are near.",
     ["cardinal wall art", "cardinal painting", "memorial gift", "sympathy gift", "pussy willow art", "spring wall art",
      "red bird art", "neutral wall art", "oil painting print", "bird lover gift", "farmhouse decor", "canvas wall art", "remembrance gift"]),
    ("buckskin-horse-tulip-field", "canvas",
     "Buckskin Horse in Tulip Field Canvas Wall Art, Spring Equine Oil Painting, Equestrian Gift, Farmhouse Living Room Decor",
     "A golden buckskin horse with a dark mane stands at the edge of a field of red, pink and yellow tulips under a soft spring sky.",
     ("🐴", "TULIP MEADOW", "Buckskin gold, tulip red and fresh green. Bright, graceful and cheerful."),
     [("Buckskin Horse", "golden coat, dark mane"), ("Tulip Field", "rows of spring color"), ("Spring Sky", "light and fresh"), OIL],
     "Beautiful above a sofa, bed, fireplace or in an office.",
     ["Living rooms", "Bedrooms", "Offices", "Farmhouses", "Country homes", "Equestrian homes"],
     "A cheerful gift for horse lovers, riders and barn owners. Matches our buckskin horse pillow and blanket.",
     "Wild hearts run free.",
     ["horse wall art", "buckskin horse art", "horse painting", "tulip wall art", "equestrian gift", "horse lover gift",
      "spring wall art", "farmhouse decor", "tulip field art", "country decor", "oil painting print", "canvas wall art", "flower field art"]),
    ("lily-of-the-valley-milk-glass", "canvas",
     "Lily of the Valley in Milk Glass Vase Canvas Wall Art, White Floral Still Life Oil Painting, Cottage Decor, Mother's Day Gift",
     "Delicate white lily of the valley stems fill a vintage milk glass vase on a windowsill in soft morning light.",
     ("🤍", "SWEET MAY MORNING", "Pure white, soft sage and warm cream. Delicate, fresh and calm."),
     [("Lily of the Valley", "tiny white bell blooms"), ("Milk Glass Vase", "vintage cottage charm"), ("Morning Light", "soft and warm"), OIL],
     "Lovely in a kitchen, dining room, entryway or above a bed.",
     ["Kitchens", "Dining rooms", "Entryways", "Bedrooms", "Cottages", "Spring decor"],
     "A sweet Mother's Day, birthday or housewarming gift for gardeners and flower lovers.",
     "Return of happiness.",
     ["lily of the valley", "floral painting", "white flower art", "still life art", "floral wall art", "cottage decor",
      "kitchen wall art", "spring wall art", "gift for mom", "flower lover gift", "oil painting print", "canvas wall art", "farmhouse decor"]),
    ("white-farmhouse-peony-garden", "canvas",
     "White Farmhouse with Peony Garden Canvas Wall Art, Country Landscape Oil Painting, Rustic Decor, Housewarming Gift",
     "An old white farmhouse with a wide porch sits behind a garden of pink peonies and a picket fence in warm late spring light.",
     ("🏡", "HOME SWEET HOME", "Farmhouse white, peony pink and garden green. Cozy, nostalgic and warm."),
     [("White Farmhouse", "a welcoming front porch"), ("Peony Garden", "lush pink blooms"), ("Picket Fence", "classic country charm"), OIL],
     "Beautiful above a sofa, fireplace, desk or in a hallway.",
     ["Living rooms", "Offices", "Hallways", "Bedrooms", "Farmhouses", "Country homes"],
     "A warm housewarming or retirement gift for gardeners and anyone who loves country life.",
     "Bloom where you are home.",
     ["farmhouse wall art", "landscape painting", "spring wall art", "peony wall art", "country wall art", "farmhouse decor",
      "garden wall art", "flower garden art", "housewarming gift", "gardener gift", "oil painting print", "canvas wall art", "rustic decor"]),
    ("black-lab-marsh-sunrise", "canvas",
     "Black Lab in Marsh at Sunrise Canvas Wall Art, Retriever Dog Oil Painting, Rustic Lodge Decor, Gift for Hunters",
     "A loyal black Labrador retriever stands alert among golden marsh reeds as the sun rises over misty water.",
     ("🐾", "DAWN RETRIEVER", "Glossy black, reed gold and sunrise peach. Loyal, calm and wild."),
     [("Black Labrador", "loyal and alert"), ("Golden Marsh", "reeds and misty water"), ("Sunrise Glow", "warm early light"), OIL],
     "Striking above a sofa, fireplace, desk or in a den.",
     ["Living rooms", "Dens", "Offices", "Cabins", "Lodges", "Lake houses"],
     "A great gift for duck hunters, dog lovers and Lab owners. Perfect for Father's Day.",
     "A good dog makes every morning better.",
     ["black lab art", "labrador wall art", "dog painting", "retriever art", "duck hunter gift", "lodge decor",
      "cabin wall art", "dog lover gift", "outdoorsman gift", "marsh wall art", "oil painting print", "canvas wall art", "rustic decor"]),
    ("bighorn-sheep-mountain-ridge", "canvas",
     "Bighorn Sheep on Mountain Ridge Canvas Wall Art, Wildlife Oil Painting, Rustic Lodge Decor, Gift for Nature Lovers",
     "A proud bighorn ram stands on a rocky ridge with curled horns, pine slopes and snowy peaks glowing behind.",
     ("🏔️", "HIGH COUNTRY", "Stone gray, pine green and alpine blue. Bold, wild and strong."),
     [("Bighorn Ram", "grand curled horns"), ("Rocky Ridge", "rugged mountain stone"), ("Snowy Peaks", "fresh alpine air"), OIL],
     "Striking above a sofa, fireplace, desk or bed.",
     ["Living rooms", "Dens", "Offices", "Cabins", "Lake houses", "Lodges"],
     "A great gift for hunters, hikers and mountain lovers. Lovely for a cabin or housewarming.",
     "Stand tall, climb higher.",
     ["bighorn sheep art", "wildlife art", "mountain wall art", "ram painting", "lodge decor", "cabin wall art",
      "western decor", "rustic wall art", "nature lover gift", "gift for hunters", "oil painting print", "canvas wall art", "rustic decor"]),
    ("cardinal-pussy-willow-branch", "pillow",
     "Cardinal Throw Pillow with Pussy Willow, Painted Red Bird Cushion, Early Spring Farmhouse Sofa Decor, Memorial Gift",
     "A bright red cardinal perches on a branch of soft silver pussy willow catkins, painted on a soft cream cushion.",
     ("❤️", "WILLOW AND LOVE", "Cardinal red, willow silver and soft cream. Gentle, hopeful and warm."),
     [("Red Cardinal", "a cherished symbol of love"), ("Pussy Willow", "soft silver catkins"), ("Cream Background", "light and fresh"), BOTH],
     "Perfect on a sofa, armchair, bed or porch swing.",
     ["Living rooms", "Bedrooms", "Reading nooks", "Sunrooms", "Farmhouse homes", "Spring decor"],
     "A comforting sympathy, Mother's Day or birthday gift. Matches our cardinal pussy willow canvas and blanket.",
     "Love never leaves us.",
     ["cardinal pillow", "cardinal gift", "memorial gift", "sympathy gift", "red bird pillow", "spring pillow",
      "farmhouse pillow", "neutral pillow", "cushion cover", "sofa pillow", "bird lover gift", "gift for mom", "throw pillow"]),
    ("buckskin-horse-tulips", "pillow",
     "Buckskin Horse Throw Pillow with Tulips, Painted Equine Cushion, Spring Farmhouse Sofa Decor, Equestrian Gift for Riders",
     "A golden buckskin horse with a dark mane stands among red, pink and yellow tulips, painted on a soft cream cushion.",
     ("🐴", "TULIP MEADOW", "Buckskin gold, tulip red and soft cream. Bright, graceful and cozy."),
     [("Buckskin Horse", "golden coat, dark mane"), ("Spring Tulips", "red, pink and yellow"), ("Cream Background", "light and fresh"), BOTH],
     "Perfect on a sofa, bed, reading chair or in a horse girl's room.",
     ["Living rooms", "Bedrooms", "Kids rooms", "Farmhouses", "Country homes", "Spring decor"],
     "A cheerful gift for horse lovers, riders and horse girls. Matches our buckskin horse canvas and blanket.",
     "Happiness is a horse in bloom.",
     ["horse pillow", "horse lover gift", "equestrian gift", "horse girl gift", "buckskin horse", "tulip pillow",
      "farmhouse pillow", "cushion cover", "sofa pillow", "country decor", "spring pillow", "western decor", "throw pillow"]),
    ("bernese-mountain-dog-forget-me-nots", "pillow",
     "Bernese Mountain Dog Throw Pillow with Forget Me Nots, Painted Berner Cushion, Blue Cottage Sofa Decor, Gift for Pet Moms",
     "A fluffy Bernese mountain dog sits among little blue forget-me-not flowers, painted on a soft cream cushion.",
     ("🐶", "BERNER IN BLOOM", "Black, rust and white with forget-me-not blue. Sweet, loyal and cozy."),
     [("Bernese Mountain Dog", "fluffy tricolor coat"), ("Forget-Me-Nots", "tiny sky blue blooms"), ("Cream Background", "light and fresh"), BOTH],
     "Perfect on a sofa, bed, reading chair or dog nook.",
     ["Living rooms", "Bedrooms", "Reading nooks", "Farmhouses", "Cottages", "Spring decor"],
     "A heartwarming gift for Berner owners, dog moms and dog lovers. A sweet pet memorial gift too. Matches our Bernese mountain dogs blanket.",
     "Forever in my heart.",
     ["bernese pillow", "berner gift", "dog mom gift", "dog pillow", "bernese mountain", "dog lover gift",
      "forget me not", "blue pillow", "cushion cover", "sofa pillow", "pet memorial gift", "pet lover gift", "throw pillow"]),
    ("maine-coon-cat-lavender", "pillow",
     "Maine Coon Cat Throw Pillow with Lavender, Painted Fluffy Kitty Cushion, Purple Cottage Sofa Decor, Gift for Feline Lovers",
     "A fluffy brown tabby Maine Coon cat with tufted ears sits among purple lavender sprigs, painted on a soft cream cushion.",
     ("🐱", "LAVENDER PURRS", "Tabby brown, lavender purple and soft cream. Sweet, calm and cozy."),
     [("Maine Coon", "fluffy coat, tufted ears"), ("Lavender", "fragrant purple sprigs"), ("Cream Background", "light and fresh"), BOTH],
     "Perfect on a sofa, bed, window seat or reading chair.",
     ["Living rooms", "Bedrooms", "Window seats", "Reading nooks", "Cottages", "Summer decor"],
     "A lovely gift for cat moms, cat lovers and Maine Coon owners. Matches our Maine Coon cats and lavender blanket.",
     "Purrfectly in bloom.",
     ["cat pillow", "maine coon pillow", "cat mom gift", "cat lover gift", "kitty pillow", "lavender pillow",
      "purple pillow", "summer pillow", "cushion cover", "sofa pillow", "cottage decor", "pet lover gift", "throw pillow"]),
    ("field-mouse-wild-roses", "pillow",
     "Field Mouse Throw Pillow with Wild Roses, Painted Woodland Animal Cushion, Cottagecore Sofa Decor, Cute Nature Gift",
     "A tiny field mouse perches among pink wild roses and rose hips, painted on a soft cream cushion.",
     ("🌹", "BRIAR ROSE", "Mouse brown, wild rose pink and soft cream. Cute, sweet and cozy."),
     [("Field Mouse", "tiny paws, big ears"), ("Wild Roses", "soft pink briar blooms"), ("Cream Background", "light and fresh"), BOTH],
     "Perfect on a sofa, bed, kitchen bench or reading nook.",
     ["Living rooms", "Bedrooms", "Kitchens", "Kids rooms", "Cottages", "Summer decor"],
     "A charming gift for nature lovers, gardeners and cottagecore fans. Matches our field mice and wild roses blanket.",
     "Small things bring big joy.",
     ["mouse pillow", "woodland pillow", "wild rose pillow", "cottagecore decor", "nature lover gift", "animal pillow",
      "summer pillow", "pink pillow", "cushion cover", "sofa pillow", "cottage decor", "gardener gift", "throw pillow"]),
    ("barn-swallow-morning-glories", "pillow",
     "Barn Swallow Throw Pillow with Morning Glories, Painted Songbird Cushion, Blue Cottage Garden Sofa Decor, Bird Lover Gift",
     "A graceful barn swallow perches on a vine of blue and purple morning glories, painted on a soft cream cushion.",
     ("🐦", "MORNING SONG", "Swallow blue, morning glory violet and soft cream. Sweet, light and fresh."),
     [("Barn Swallow", "graceful forked tail"), ("Morning Glories", "blue and violet trumpets"), ("Cream Background", "light and fresh"), BOTH],
     "Perfect on a sofa, bed, porch swing or sunroom chair.",
     ["Living rooms", "Bedrooms", "Sunrooms", "Porches", "Farmhouses", "Summer decor"],
     "A sweet gift for bird watchers, gardeners and nature lovers. Matches our barn swallows and morning glories blanket.",
     "Every morning is a fresh start.",
     ["swallow pillow", "bird pillow", "bird lover gift", "songbird decor", "morning glory", "garden pillow",
      "nature lover gift", "blue pillow", "cushion cover", "sofa pillow", "farmhouse pillow", "gardener gift", "throw pillow"]),
]

BLANKETS = {
    "cardinals-pussy-willows": dict(
        title="Cardinal Blanket with Pussy Willow, Velveteen Plush Throw, Early Spring Farmhouse Sofa Decor, Memorial Gift",
        opener="Red cardinals perch and fly among soft silver pussy willow sprigs on a soft cream velveteen throw.",
        mood=("❤️", "WRAPPED IN SPRING", "Cardinal red, willow silver and soft cream. Cozy, hopeful and gentle."),
        love=[("Red Cardinals", "a cherished symbol of love"), ("Pussy Willow", "soft silver catkins"), ("Cream Background", "light and fresh"), PLUSH],
        where="Perfect for the sofa, bed, a reading chair or porch evenings.",
        ideal=["Living rooms", "Bedrooms", "Reading nooks", "Sunrooms", "Farmhouse homes", "Spring decor"],
        gift="A comforting sympathy, Mother's Day or birthday gift. Matches our cardinal pussy willow canvas and pillow.",
        closer="Love that stays close.",
        tags=["cardinal blanket", "cardinal gift", "memorial gift", "sympathy gift", "velveteen blanket", "red bird throw", "cozy throw", "plush blanket", "sofa blanket", "spring blanket", "neutral blanket", "gift for mom", "bird lover gift"]),
    "buckskin-horses-tulips": dict(
        title="Buckskin Horse Blanket with Tulips, Velveteen Plush Throw, Spring Farmhouse Bedroom Decor, Gift for Equestrians",
        opener="Golden buckskin horses stand and trot among red, pink and yellow tulip sprigs on a soft cream velveteen throw.",
        mood=("🐴", "TULIP RANCH", "Buckskin gold, tulip red and soft cream. Bright, graceful and cozy."),
        love=[("Buckskin Horses", "golden coats, dark manes"), ("Spring Tulips", "red, pink and yellow"), ("Cream Background", "light and warm"), PLUSH],
        where="Perfect for the bed, sofa, a farmhouse or a horse girl's room.",
        ideal=["Bedrooms", "Living rooms", "Kids rooms", "Farmhouses", "Country homes", "Spring decor"],
        gift="A cheerful gift for horse lovers, riders and horse girls. Matches our buckskin horse canvas and pillow.",
        closer="Run wild, rest cozy.",
        tags=["horse blanket", "horse lover gift", "equestrian gift", "horse girl gift", "velveteen blanket", "cozy throw", "plush blanket", "sofa blanket", "buckskin horse", "tulip blanket", "country decor", "spring blanket", "western decor"]),
    "bernese-mountain-dogs-forget-me-nots": dict(
        title="Bernese Mountain Dog Blanket with Forget Me Nots, Velveteen Plush Throw, Berner Cottage Decor, Gift for Pet Moms",
        opener="Fluffy Bernese mountain dogs sit, nap and play among little blue forget-me-not flowers on a soft cream velveteen throw.",
        mood=("🐶", "BERNERS IN BLOOM", "Black, rust and white with forget-me-not blue. Sweet, loyal and cozy."),
        love=[("Bernese Mountain Dogs", "fluffy tricolor coats"), ("Forget-Me-Nots", "tiny sky blue blooms"), ("Cream Background", "light and bright"), PLUSH],
        where="Perfect for the sofa, the bed, a reading chair or snuggles with your pup.",
        ideal=["Living rooms", "Bedrooms", "Reading nooks", "Farmhouses", "Cottages", "Spring decor"],
        gift="A heartwarming gift for Berner owners, dog moms and dog lovers. A sweet pet memorial gift too. Matches our Bernese pillow.",
        closer="Snuggles and wagging tails.",
        tags=["bernese blanket", "berner gift", "dog blanket", "dog mom gift", "velveteen blanket", "dog lover gift", "cozy throw", "plush blanket", "sofa blanket", "forget me not", "pet memorial gift", "blue blanket", "pet lover gift"]),
    "maine-coon-cats-lavender": dict(
        title="Maine Coon Cat Blanket with Lavender, Velveteen Plush Throw, Purple Cottage Sofa Decor, Gift for Feline Lovers",
        opener="Fluffy Maine Coon cats sit, nap and stretch among purple lavender sprigs on a soft cream velveteen throw.",
        mood=("🐱", "LAVENDER CAT NAP", "Tabby brown, lavender purple and soft cream. Sweet, calm and cozy."),
        love=[("Maine Coon Cats", "fluffy coats, tufted ears"), ("Lavender", "fragrant purple sprigs"), ("Cream Background", "light and soft"), PLUSH],
        where="Perfect for the sofa, bed, window seat or a cat nap of your own.",
        ideal=["Living rooms", "Bedrooms", "Window seats", "Reading nooks", "Cottages", "Summer decor"],
        gift="A lovely gift for cat moms, cat lovers and Maine Coon owners. Matches our Maine Coon pillow.",
        closer="Curl up like a cat.",
        tags=["cat blanket", "maine coon gift", "cat mom gift", "cat lover gift", "velveteen blanket", "lavender blanket", "cozy throw", "plush blanket", "sofa blanket", "purple blanket", "summer blanket", "kitty decor", "pet lover gift"]),
    "field-mice-wild-roses": dict(
        title="Field Mouse Blanket with Wild Roses, Velveteen Plush Throw, Cottagecore Woodland Sofa Decor, Cute Nature Gift",
        opener="Tiny field mice sit, nibble and play among pink wild roses and rose hips on a soft cream velveteen throw.",
        mood=("🌹", "BRIAR ROSE", "Mouse brown, wild rose pink and soft cream. Cute, sweet and cozy."),
        love=[("Field Mice", "tiny paws, big ears"), ("Wild Roses", "soft pink briar blooms"), ("Cream Background", "light and bright"), PLUSH],
        where="Perfect for the sofa, bed, kids room or picnic-style movie nights.",
        ideal=["Living rooms", "Bedrooms", "Kids rooms", "Reading nooks", "Cottages", "Summer decor"],
        gift="A charming gift for nature lovers, gardeners and cottagecore fans. Matches our field mouse pillow.",
        closer="Sweet as summer.",
        tags=["mouse blanket", "woodland blanket", "wild rose blanket", "cottagecore decor", "velveteen blanket", "nature lover gift", "cozy throw", "plush blanket", "sofa blanket", "pink blanket", "summer blanket", "kids room decor", "gardener gift"]),
    "barn-swallows-morning-glories": dict(
        title="Barn Swallow Blanket with Morning Glories, Velveteen Plush Throw, Songbird Farmhouse Sofa Decor, Bird Lover Gift",
        opener="Graceful barn swallows perch and swoop among blue and violet morning glory vines on a soft cream velveteen throw.",
        mood=("🐦", "MORNING SONG", "Swallow blue, morning glory violet and soft cream. Sweet, light and cozy."),
        love=[("Barn Swallows", "graceful forked tails"), ("Morning Glories", "blue and violet trumpets"), ("Cream Background", "light and bright"), PLUSH],
        where="Perfect for the sofa, bed, porch swing or a sunroom chair.",
        ideal=["Living rooms", "Bedrooms", "Sunrooms", "Porches", "Farmhouses", "Summer decor"],
        gift="A sweet gift for bird watchers, gardeners and nature lovers. Matches our barn swallow pillow.",
        closer="Wrapped in song.",
        tags=["swallow blanket", "bird blanket", "bird lover gift", "songbird decor", "velveteen blanket", "morning glory", "cozy throw", "plush blanket", "sofa blanket", "blue blanket", "summer blanket", "nature lover gift", "gardener gift"]),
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
    json.dump(out, open(f"{REPO}/listings/batch19.json", "w"), ensure_ascii=False, indent=1)
    print(len(out), "items", [len(v["title"]) for v in out.values()])
    for p in problems:
        print("PROBLEM", p)

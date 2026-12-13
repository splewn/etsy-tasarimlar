"""Copy for batch11 (13 Dec 2026): 6 canvases, 6 pillows, 6 blankets -> listings/batch11.json
Theme: Valentine's Day, late winter and spring/Easter, animals and florals."""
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

# slug, kind, title, opener, (emoji, heading, mood), love, where, ideal, gift, closer, tags
ITEMS = [
    ("cardinal-dogwood-blossoms", "canvas",
     "Cardinal on Dogwood Blossoms Canvas Wall Art, Spring Red Bird Oil Painting, Memorial Gift, Farmhouse Living Room Decor",
     "A bright red cardinal perches on a flowering white dogwood branch, glowing in soft spring morning light.",
     ("❤️", "A SIGN OF SPRING AND LOVE", "Cardinal red, creamy white and fresh green. Hopeful, gentle and bright."),
     [("Red Cardinal", "a cherished symbol of love"), ("Dogwood Blossoms", "fresh white spring flowers"), ("Morning Light", "soft and hopeful"), OIL],
     "Lovely above a sofa, bed, dining table or desk, and in any bright spring corner.",
     ["Living rooms", "Bedrooms", "Dining rooms", "Entryways", "Farmhouse homes", "Spring decor"],
     "Many believe cardinals are a sign that loved ones are near. A heartfelt sympathy, Mother's Day or birthday gift for bird lovers.",
     "When cardinals appear, angels are near.",
     ["cardinal wall art", "cardinal painting", "memorial gift", "sympathy gift", "red bird art", "spring wall art",
      "dogwood art", "floral bird print", "oil painting print", "bird lover gift", "gift for mom", "farmhouse decor", "remembrance gift"]),
    ("bluebirds-cherry-blossoms", "canvas",
     "Bluebirds on Cherry Blossom Branch Canvas Wall Art, Spring Love Birds Oil Painting, Pastel Bedroom Decor, Anniversary Gift",
     "Two eastern bluebirds sit close together on a pink cherry blossom branch as soft petals drift through a pastel spring sky.",
     ("💙", "HAPPINESS IN BLOOM", "Sky blue, blossom pink and soft cream. Sweet, romantic and calm."),
     [("Bluebird Pair", "a classic symbol of happiness"), ("Cherry Blossoms", "soft pink spring flowers"), ("Pastel Sky", "light and airy"), OIL],
     "Beautiful above a bed, sofa or dresser, and in nurseries and sunny reading corners.",
     ["Bedrooms", "Living rooms", "Nurseries", "Reading nooks", "Cottages", "Spring decor"],
     "A sweet anniversary, wedding or Valentine's gift for couples, and a cheerful present for bird lovers and moms.",
     "Two hearts, one branch.",
     ["bluebird wall art", "bluebird painting", "cherry blossom art", "love birds art", "spring wall art", "anniversary gift",
      "pastel wall art", "bird lover gift", "oil painting print", "bedroom wall art", "wedding gift", "valentines gift", "floral bird print"]),
    ("horses-nuzzling-winter-sunset", "canvas",
     "Two Horses Nuzzling at Winter Sunset Canvas Wall Art, Romantic Horse Oil Painting, Farmhouse Decor, Equestrian Gift",
     "A chestnut and a grey horse gently touch noses over a snowy pasture fence, lit by a warm pink and gold winter sunset.",
     ("🐴", "LOVE AT FIRST NUZZLE", "Chestnut, dapple grey and sunset rose. Warm, tender and peaceful."),
     [("Horse Pair", "a tender, loving moment"), ("Winter Sunset", "warm pink and gold sky"), ("Snowy Pasture", "quiet country charm"), OIL],
     "Striking above a sofa, bed, fireplace or desk, in a farmhouse, cabin or ranch home.",
     ["Living rooms", "Bedrooms", "Farmhouse homes", "Home offices", "Cabins", "Ranch decor"],
     "A heartfelt gift for horse lovers, riders and couples. Lovely for Valentine's Day, anniversaries and birthdays.",
     "Love is a quiet, gentle thing.",
     ["horse wall art", "horse painting", "horse lover gift", "equestrian gift", "romantic wall art", "winter wall art",
      "farmhouse decor", "sunset painting", "oil painting print", "couple gift", "valentines gift", "ranch decor", "country wall art"]),
    ("foxes-pair-snowy-forest", "canvas",
     "Fox Couple in Snowy Forest Canvas Wall Art, Winter Love Oil Painting, Woodland Cabin Decor, Gift for Nature Lovers",
     "Two red foxes curl up close together in the snow beneath tall pines, glowing in warm golden evening light.",
     ("🦊", "WARM TOGETHER", "Fox orange, pine green and snowy gold. Cozy, wild and romantic."),
     [("Fox Couple", "curled up close"), ("Snowy Pines", "a quiet winter forest"), ("Golden Glow", "warm evening light"), OIL],
     "Beautiful above a sofa, bed or desk, in a cabin, lodge, office or reading nook.",
     ["Living rooms", "Bedrooms", "Cabins", "Lodges", "Home offices", "Winter decor"],
     "A cozy Valentine's or anniversary gift for couples, and a lovely present for fox fans and nature lovers.",
     "Home is wherever we're together.",
     ["fox wall art", "fox painting", "red fox art", "woodland decor", "cabin wall art", "winter wall art",
      "couple gift", "anniversary gift", "nature lover gift", "oil painting print", "lodge decor", "forest wall art", "romantic wall art"]),
    ("deer-family-spring-forest", "canvas",
     "Doe and Fawn in Spring Forest Canvas Wall Art, Misty Woodland Oil Painting, Rustic Cabin Decor, Mother's Day Gift",
     "A gentle doe and her spotted fawn stand in a misty spring clearing among ferns, wild violets and soft green birch light.",
     ("🦌", "A GENTLE SPRING MORNING", "Fern green, violet and soft gold. Peaceful, tender and fresh."),
     [("Doe and Fawn", "a sweet mother and baby"), ("Spring Forest", "ferns, birches and violets"), ("Misty Light", "calm and dreamy"), OIL],
     "Lovely above a sofa, bed or desk, and in a cabin, nursery or reading nook.",
     ["Living rooms", "Bedrooms", "Nurseries", "Cabins", "Home offices", "Reading nooks"],
     "A meaningful Mother's Day, new mom or birthday gift, and a calm piece for nature lovers.",
     "Love that grows with every spring.",
     ["deer wall art", "deer painting", "fawn wall art", "woodland decor", "cabin wall art", "mothers day gift",
      "spring wall art", "nursery wall art", "forest painting", "oil painting print", "nature lover gift", "rustic decor", "lodge decor"]),
    ("robin-nest-spring-blossoms", "canvas",
     "Robin with Nest and Blue Eggs Canvas Wall Art, Apple Blossom Oil Painting, Easter Spring Decor, Gift for Bird Lovers",
     "An American robin perches beside its nest of three blue eggs on a branch of soft apple blossoms in spring light.",
     ("🪺", "NEW BEGINNINGS", "Robin's egg blue, blossom pink and warm rust. Fresh, hopeful and cheerful."),
     [("American Robin", "the first sign of spring"), ("Blue Eggs", "a sweet nest of new life"), ("Apple Blossoms", "soft pink and white"), OIL],
     "Sweet in a kitchen, dining room, entryway, bedroom or sunny breakfast nook.",
     ["Kitchens", "Dining rooms", "Entryways", "Bedrooms", "Farmhouse homes", "Easter decor"],
     "A hopeful gift for new moms, gardeners and bird watchers. Lovely for Easter, Mother's Day and housewarmings.",
     "Every spring is a new beginning.",
     ["robin wall art", "robin painting", "bird nest art", "easter wall art", "spring wall art", "bird lover gift",
      "apple blossom art", "farmhouse decor", "oil painting print", "new mom gift", "gift for gardener", "kitchen wall art", "robin egg blue"]),
    ("cardinal-dogwood-branch", "pillow",
     "Cardinal Throw Pillow with Dogwood Blossoms, Painted Spring Bird Cushion, Farmhouse Sofa Decor, Memorial Gift",
     "A bright red cardinal perches on a white flowering dogwood branch, painted on a soft cream cushion.",
     ("❤️", "A SIGN OF SPRING AND LOVE", "Cardinal red, creamy white and fresh green on cream. Bright and gentle."),
     [("Red Cardinal", "a cherished symbol of love"), ("Dogwood Blossoms", "fresh white spring flowers"), ("Cream Background", "light and fresh"), BOTH],
     "Perfect on a sofa, bed, porch swing or reading chair.",
     ["Living rooms", "Bedrooms", "Porches", "Reading nooks", "Farmhouse homes", "Spring decor"],
     "A heartfelt sympathy or Mother's Day gift for bird lovers. Matches our cardinal and dogwood blanket and canvas.",
     "When cardinals appear, angels are near.",
     ["cardinal pillow", "bird pillow", "spring pillow", "memorial gift", "sympathy gift", "farmhouse pillow",
      "cushion cover", "red bird decor", "dogwood decor", "sofa pillow", "gift for mom", "bird lover gift", "floral pillow"]),
    ("lamb-spring-tulips", "pillow",
     "Lamb Throw Pillow with Spring Tulips, Painted Easter Cushion, Farmhouse Nursery Decor, Baby Shower Gift",
     "A fluffy little lamb rests among pink and yellow tulips and daisies, painted on a soft cream cushion.",
     ("🐑", "SOFT AS SPRING", "Cream white, tulip pink and butter yellow. Gentle, sweet and fresh."),
     [("Little Lamb", "soft and fluffy"), ("Spring Tulips", "pink and yellow blooms"), ("Cream Background", "light and gentle"), BOTH],
     "Perfect on a sofa, bed, nursery rocker or porch chair.",
     ["Living rooms", "Nurseries", "Bedrooms", "Kids rooms", "Farmhouse homes", "Easter decor"],
     "A sweet Easter, baby shower or Mother's Day gift. Matches our lambs and spring flowers blanket.",
     "Little blessings, soft and sweet.",
     ["lamb pillow", "easter pillow", "spring pillow", "sheep pillow", "nursery decor", "baby shower gift",
      "cushion cover", "farmhouse pillow", "tulip pillow", "sofa pillow", "easter decor", "gift for mom", "farm animal decor"]),
    ("dachshund-hearts-roses", "pillow",
     "Dachshund Throw Pillow with Roses and Hearts, Painted Valentine Cushion, Wiener Dog Decor, Gift for Doxie Moms",
     "A sweet brown dachshund sits among blush pink roses with little red hearts, painted on a soft cream cushion.",
     ("💕", "PUPPY LOVE", "Warm brown, blush pink and rose red. Sweet, playful and romantic."),
     [("Dachshund", "the sweetest sausage dog"), ("Pink Roses", "soft romantic blooms"), ("Little Hearts", "a sweet Valentine touch"), BOTH],
     "Perfect on a sofa, bed, reading chair or dog-friendly armchair.",
     ["Living rooms", "Bedrooms", "Reading nooks", "Dorm rooms", "Cottages", "Valentine decor"],
     "A fun Valentine's or birthday gift for dachshund owners and dog moms. Pairs with our dachshund blanket.",
     "Love is a wiggly little tail.",
     ["dachshund pillow", "wiener dog pillow", "dog mom gift", "valentine pillow", "dog lover gift", "doxie decor",
      "cushion cover", "heart pillow", "rose pillow", "sofa pillow", "valentines gift", "dog pillow", "romantic decor"]),
    ("barn-owl-spring-blossoms", "pillow",
     "Barn Owl Throw Pillow with Apple Blossoms, Painted Spring Cushion, Cottagecore Bedroom Decor, Gift for Bird Lovers",
     "A barn owl with a heart-shaped face perches on a branch of pink apple blossoms, painted on a soft cream cushion.",
     ("🦉", "SPRING IN BLOOM", "Golden tan, blossom pink and soft cream. Elegant, calm and dreamy."),
     [("Barn Owl", "a sweet heart-shaped face"), ("Apple Blossoms", "soft pink spring flowers"), ("Cream Background", "light and soft"), BOTH],
     "Perfect on a bed, sofa, window seat or reading chair.",
     ["Bedrooms", "Living rooms", "Reading nooks", "Cottages", "Dorm rooms", "Spring decor"],
     "A thoughtful gift for owl lovers, teachers and nature fans. Great for birthdays and Mother's Day.",
     "Wise, calm and in full bloom.",
     ["owl pillow", "barn owl pillow", "spring pillow", "cottagecore decor", "owl lover gift", "floral pillow",
      "cushion cover", "teacher gift", "blossom pillow", "sofa pillow", "bird pillow", "bedroom decor", "nature gift"]),
    ("tabby-cat-tulips", "pillow",
     "Orange Tabby Cat Throw Pillow with Tulips, Painted Spring Cushion, Cozy Cottage Decor, Gift for Kitty Moms",
     "A fluffy orange tabby cat sits beside a bunch of red, pink and white tulips, painted on a soft cream cushion.",
     ("🐱", "SPRING PURRS", "Ginger orange, tulip red and blush pink. Cozy, cheerful and sweet."),
     [("Tabby Cat", "fluffy and full of charm"), ("Tulips", "red, pink and white blooms"), ("Cream Background", "light and fresh"), BOTH],
     "Perfect on a sofa, bed, window seat or favorite reading chair.",
     ["Living rooms", "Bedrooms", "Reading nooks", "Cottages", "Dorm rooms", "Spring decor"],
     "A sweet gift for cat moms, cat dads and tulip lovers. Pairs with our cats and tulips blanket.",
     "Home is where the cat is.",
     ["cat pillow", "tabby cat pillow", "cat lover gift", "spring pillow", "tulip pillow", "cat mom gift",
      "cushion cover", "cottage decor", "orange cat decor", "sofa pillow", "floral pillow", "crazy cat lady", "cozy decor"]),
    ("goat-kid-wildflowers", "pillow",
     "Baby Goat Throw Pillow with Wildflowers, Painted Farm Animal Cushion, Farmhouse Porch Decor, Homestead Gift",
     "A cute baby goat stands among daisies, cornflowers and wild grasses, painted on a soft cream cushion.",
     ("🐐", "LITTLE FARM JOY", "Cream, warm tan and cornflower blue. Playful, fresh and cheerful."),
     [("Baby Goat", "playful and cute"), ("Wildflowers", "daisies and cornflowers"), ("Cream Background", "light and fresh"), BOTH],
     "Perfect on a sofa, porch swing, bed or nursery chair.",
     ["Living rooms", "Porches", "Bedrooms", "Nurseries", "Farmhouse homes", "Spring decor"],
     "A fun gift for goat lovers, farm families and homesteaders. Great for birthdays and housewarmings.",
     "Life is better on the farm.",
     ["goat pillow", "baby goat decor", "goat lover gift", "farm animal pillow", "farmhouse pillow", "spring pillow",
      "cushion cover", "porch decor", "wildflower pillow", "sofa pillow", "homestead decor", "nursery decor", "country decor"]),
]

BLANKETS = {
    "cardinals-dogwood-blossoms": dict(
        title="Cardinal Blanket with Dogwood Blossoms, Velveteen Plush Throw, Spring Farmhouse Sofa Decor, Memorial Gift",
        opener="Red cardinals perch and fly among white dogwood blossoms, buds and green leaves on a soft cream velveteen throw.",
        mood=("❤️", "A SIGN OF SPRING AND LOVE", "Cardinal red, creamy white and leaf green. Fresh, hopeful and cozy."),
        love=[("Red Cardinals", "a cherished symbol of love"), ("Dogwood Blossoms", "fresh white spring flowers"), ("Cream Background", "light and bright"), PLUSH],
        where="Perfect for the sofa, a reading chair, the bed or a cozy porch swing.",
        ideal=["Living rooms", "Bedrooms", "Reading nooks", "Porches", "Farmhouse homes", "Spring decor"],
        gift="Many believe cardinals are a sign that loved ones are near. A heartfelt sympathy or Mother's Day gift. Matches our cardinal pillow and canvas.",
        closer="Wrapped in love, always.",
        tags=["cardinal blanket", "bird blanket", "spring blanket", "velveteen blanket", "memorial gift", "sympathy gift", "cozy throw", "plush blanket", "sofa blanket", "red bird decor", "dogwood decor", "gift for mom", "farmhouse throw"]),
    "frogs-lily-pads": dict(
        title="Frog Blanket with Lily Pads, Velveteen Plush Throw, Cottagecore Pond Sofa Decor, Cute Gift for Nature Lovers",
        opener="Cute green frogs sit on lily pads and leap among pink water lilies, dragonflies and cattails on a soft cream velveteen throw.",
        mood=("🐸", "LIFE ON THE LILY PAD", "Frog green, lily pink and soft teal. Playful, whimsical and calm."),
        love=[("Cute Frogs", "sitting and leaping"), ("Water Lilies", "soft pink pond flowers"), ("Dragonflies", "a whimsical touch"), PLUSH],
        where="Perfect for the sofa, a dorm bed, a reading chair or movie nights.",
        ideal=["Living rooms", "Bedrooms", "Dorm rooms", "Kids rooms", "Reading nooks", "Cottagecore decor"],
        gift="A fun gift for frog lovers, teens, students and nature fans. Great for birthdays and holidays.",
        closer="Hop into something cozy.",
        tags=["frog blanket", "frog lover gift", "cottagecore throw", "velveteen blanket", "cute frog decor", "lily pad decor", "cozy throw", "plush blanket", "sofa blanket", "dorm decor", "gift for teen", "pond decor", "whimsical throw"]),
    "golden-retrievers-tulips": dict(
        title="Golden Retriever Blanket with Tulips, Velveteen Plush Throw, Cute Puppy Spring Sofa Decor, Gift for Dog Moms",
        opener="Golden retrievers and puppies sit, play and nap among pink, red and yellow tulips on a soft cream velveteen throw.",
        mood=("🐶", "GOLDEN HEARTS", "Golden honey, tulip pink and leaf green. Warm, happy and cheerful."),
        love=[("Golden Retrievers", "happy dogs and puppies"), ("Spring Tulips", "pink, red and yellow blooms"), ("Cream Background", "light and bright"), PLUSH],
        where="Perfect for the sofa, the bed, a reading chair or snuggles with your pup.",
        ideal=["Living rooms", "Bedrooms", "Reading nooks", "Kids rooms", "Farmhouse homes", "Spring decor"],
        gift="A heartwarming gift for golden retriever owners, dog moms and dog lovers. Great for birthdays and Mother's Day.",
        closer="Happiness is a golden heart.",
        tags=["golden retriever", "dog blanket", "dog mom gift", "velveteen blanket", "dog lover gift", "puppy blanket", "cozy throw", "plush blanket", "sofa blanket", "spring blanket", "tulip decor", "golden lover gift", "pet lover gift"]),
    "horses-cherry-blossoms": dict(
        title="Horse Blanket with Cherry Blossoms, Velveteen Plush Throw, Romantic Spring Bedroom Decor, Gift for Equestrians",
        opener="Chestnut, bay and grey horses stand and trot among pink cherry blossom sprigs and drifting petals on a soft cream velveteen throw.",
        mood=("🐴", "GRACE IN BLOOM", "Chestnut brown, blush pink and soft grey. Elegant, romantic and calm."),
        love=[("Horses", "standing and trotting"), ("Cherry Blossoms", "soft pink spring flowers"), ("Cream Background", "light and airy"), PLUSH],
        where="Perfect for the bed, sofa, a reading chair or the tack room lounge.",
        ideal=["Bedrooms", "Living rooms", "Reading nooks", "Dorm rooms", "Farmhouse homes", "Spring decor"],
        gift="A lovely gift for horse girls, riders and equestrians. Great for birthdays, graduations and Valentine's Day.",
        closer="Born to ride, made to dream.",
        tags=["horse blanket", "horse lover gift", "equestrian gift", "velveteen blanket", "horse girl gift", "cherry blossom", "cozy throw", "plush blanket", "sofa blanket", "spring blanket", "romantic decor", "pony blanket", "gift for rider"]),
    "lambs-spring-flowers": dict(
        title="Lamb Blanket with Spring Flowers, Velveteen Plush Throw, Easter Farmhouse Nursery Decor, Baby Shower Gift",
        opener="Fluffy white lambs stand, rest and leap among pink tulips, daisies and green sprigs on a soft cream velveteen throw.",
        mood=("🐑", "SOFT AS SPRING", "Cream white, tulip pink and butter yellow. Gentle, sweet and fresh."),
        love=[("Little Lambs", "soft and playful"), ("Spring Flowers", "tulips and daisies"), ("Cream Background", "light and gentle"), PLUSH],
        where="Perfect for the nursery, sofa, a rocking chair or an Easter picnic.",
        ideal=["Nurseries", "Living rooms", "Bedrooms", "Kids rooms", "Farmhouse homes", "Easter decor"],
        gift="A sweet Easter, baby shower or new grandma gift. Matches our lamb and tulips pillow.",
        closer="Little blessings, wrapped in softness.",
        tags=["lamb blanket", "easter blanket", "sheep blanket", "velveteen blanket", "baby shower gift", "nursery blanket", "cozy throw", "plush blanket", "sofa blanket", "spring blanket", "easter decor", "farmhouse throw", "new baby gift"]),
    "cats-tulips-spring": dict(
        title="Cat Blanket with Tulips, Velveteen Plush Throw, Cozy Spring Cottage Sofa Decor, Gift for Kitty Moms",
        opener="Orange tabby, grey and tuxedo cats sit, stretch and nap among red, pink and white tulips on a soft cream velveteen throw.",
        mood=("🐱", "SPRING PURRS", "Ginger orange, tulip red and blush pink. Cozy, cheerful and sweet."),
        love=[("Lazy Cats", "sitting, stretching and napping"), ("Tulips", "red, pink and white blooms"), ("Cream Background", "light and fresh"), PLUSH],
        where="Perfect for the sofa, the bed, a window seat or a sunny reading chair.",
        ideal=["Living rooms", "Bedrooms", "Reading nooks", "Dorm rooms", "Cottages", "Spring decor"],
        gift="A sweet gift for cat moms, cat dads and tulip lovers. Matches our tabby cat pillow.",
        closer="Home is where the cat is.",
        tags=["cat blanket", "cat lover gift", "cat mom gift", "velveteen blanket", "tulip blanket", "spring blanket", "cozy throw", "plush blanket", "sofa blanket", "kitty decor", "cottage decor", "crazy cat lady", "pet lover gift"]),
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
    json.dump(out, open(f"{REPO}/listings/batch11.json", "w"), ensure_ascii=False, indent=1)
    print(len(out), "items", [len(v["title"]) for v in out.values()])
    for p in problems:
        print("PROBLEM", p)

"""Copy for batch12 (14 Dec 2026): 6 canvases, 6 pillows, 6 blankets -> listings/batch12.json
Theme: spring, Valentine's and Mother's Day; cardinals, dogs, horses, frogs; matching sets."""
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
    ("cardinal-pair-magnolia", "canvas",
     "Cardinal Pair on Magnolia Branch Canvas Wall Art, Spring Love Birds Oil Painting, Memorial Gift, Farmhouse Bedroom Decor",
     "A bright red male cardinal and his soft brown mate sit together on a branch of pink and white magnolia blossoms.",
     ("❤️", "TOGETHER IN BLOOM", "Cardinal red, magnolia pink and soft sky blue. Romantic, hopeful and fresh."),
     [("Cardinal Pair", "a cherished symbol of love"), ("Magnolia Blossoms", "soft pink and white"), ("Spring Sky", "light and airy"), OIL],
     "Lovely above a bed, sofa, dresser or dining table.",
     ["Bedrooms", "Living rooms", "Dining rooms", "Entryways", "Farmhouse homes", "Spring decor"],
     "Many believe cardinals are a sign that loved ones are near. A heartfelt anniversary, sympathy or Mother's Day gift.",
     "Love that blooms every spring.",
     ["cardinal wall art", "cardinal pair art", "memorial gift", "sympathy gift", "magnolia wall art", "love birds art",
      "spring wall art", "anniversary gift", "oil painting print", "bird lover gift", "gift for mom", "farmhouse decor", "red bird painting"]),
    ("bluebird-birdhouse-spring", "canvas",
     "Bluebird on Birdhouse Canvas Wall Art, Spring Lilac Garden Oil Painting, Cottage Farmhouse Decor, Gift for Gardeners",
     "A cheerful eastern bluebird perches on a weathered wooden birdhouse surrounded by blooming lilacs and fresh spring greenery.",
     ("💙", "A HAPPY GARDEN MORNING", "Bluebird blue, lilac purple and fresh green. Cheerful, calm and cozy."),
     [("Eastern Bluebird", "a classic symbol of happiness"), ("Rustic Birdhouse", "weathered farmhouse charm"), ("Lilac Blooms", "soft spring color"), OIL],
     "Sweet in a kitchen, breakfast nook, entryway, bedroom or sunroom.",
     ["Kitchens", "Entryways", "Bedrooms", "Sunrooms", "Cottages", "Spring decor"],
     "A cheerful gift for gardeners, bird watchers and moms. Lovely for Mother's Day, birthdays and housewarmings.",
     "Happiness lives in little things.",
     ["bluebird wall art", "bluebird painting", "birdhouse art", "spring wall art", "lilac wall art", "gift for gardener",
      "cottage decor", "bird lover gift", "oil painting print", "farmhouse decor", "kitchen wall art", "mothers day gift", "garden wall art"]),
    ("appaloosa-lupine-meadow", "canvas",
     "Appaloosa Horse in Lupine Meadow Canvas Wall Art, Spring Wildflower Oil Painting, Farmhouse Decor, Equestrian Gift",
     "A spotted appaloosa horse stands in a meadow of purple and pink lupines, glowing in warm golden spring light.",
     ("🐴", "WILD AND FREE", "Lupine purple, blush pink and warm gold. Peaceful, bright and free."),
     [("Appaloosa Horse", "a beautiful spotted coat"), ("Lupine Meadow", "purple and pink wildflowers"), ("Golden Light", "warm and glowing"), OIL],
     "Striking above a sofa, bed, fireplace or desk, in a farmhouse or ranch home.",
     ["Living rooms", "Bedrooms", "Home offices", "Farmhouse homes", "Ranch decor", "Spring decor"],
     "A meaningful gift for horse lovers, riders and equestrians. Great for birthdays and Mother's Day.",
     "Every horse has a story.",
     ["horse wall art", "horse painting", "appaloosa horse", "horse lover gift", "equestrian gift", "lupine wall art",
      "spring wall art", "farmhouse decor", "oil painting print", "ranch decor", "wildflower art", "horse girl gift", "country wall art"]),
    ("elk-misty-mountain-meadow", "canvas",
     "Bull Elk in Misty Mountain Meadow Canvas Wall Art, Wildlife Oil Painting, Rustic Cabin Lodge Decor, Gift for Hunters",
     "A majestic bull elk stands in a misty mountain meadow at dawn, with pine forest and soft blue peaks behind.",
     ("🦌", "MOUNTAIN MORNING", "Misty blue, pine green and golden dawn. Majestic, calm and wild."),
     [("Bull Elk", "majestic and strong"), ("Mountain Meadow", "misty and wild"), ("Dawn Light", "soft golden glow"), OIL],
     "Impressive above a fireplace, sofa, desk or bed, in a cabin, lodge or office.",
     ["Living rooms", "Cabins", "Lodges", "Home offices", "Man caves", "Mountain homes"],
     "A great gift for hunters, hikers, dads and nature lovers. Perfect for Father's Day, birthdays and retirements.",
     "The mountains are calling.",
     ["elk wall art", "elk painting", "wildlife art", "cabin wall art", "lodge decor", "mountain wall art",
      "gift for hunter", "gift for dad", "oil painting print", "rustic decor", "nature lover gift", "man cave decor", "western decor"]),
    ("lilacs-mason-jar-still-life", "canvas",
     "Lilacs in Mason Jar Canvas Wall Art, Purple Floral Still Life Oil Painting, Farmhouse Kitchen Decor, Mother's Day Gift",
     "A lush bouquet of purple and white lilacs sits in a vintage glass mason jar on a rustic wooden table in soft window light.",
     ("💜", "THE SCENT OF SPRING", "Lilac purple, creamy white and warm wood. Fresh, gentle and cozy."),
     [("Lilac Bouquet", "purple and white blooms"), ("Mason Jar", "vintage farmhouse charm"), ("Window Light", "soft and warm"), OIL],
     "Lovely in a kitchen, dining room, entryway, bedroom or breakfast nook.",
     ["Kitchens", "Dining rooms", "Entryways", "Bedrooms", "Farmhouse homes", "Spring decor"],
     "A heartfelt Mother's Day, birthday or housewarming gift for flower lovers and gardeners.",
     "Bring the garden inside.",
     ["lilac wall art", "floral still life", "flower painting", "farmhouse decor", "kitchen wall art", "mason jar art",
      "mothers day gift", "spring wall art", "oil painting print", "purple wall art", "gift for gardener", "dining room art", "cottage decor"]),
    ("loon-misty-lake-sunrise", "canvas",
     "Loon on Misty Lake at Sunrise Canvas Wall Art, Northwoods Oil Painting, Rustic Cabin Decor, Nature Lover Gift",
     "A common loon glides across a calm misty lake at sunrise, with pink and gold reflections and a dark pine shoreline.",
     ("🌅", "QUIET LAKE MORNING", "Sunrise pink, misty gold and deep pine. Peaceful, serene and timeless."),
     [("Common Loon", "the voice of the northwoods"), ("Misty Lake", "calm reflections"), ("Sunrise Glow", "soft pink and gold"), OIL],
     "Peaceful above a sofa, bed, fireplace or desk, in a lake house, cabin or office.",
     ["Living rooms", "Bedrooms", "Lake houses", "Cabins", "Home offices", "Lodges"],
     "A calming gift for lake lovers, birders, dads and nature fans. Great for birthdays and retirements.",
     "Life is better at the lake.",
     ["loon wall art", "loon painting", "lake house decor", "cabin wall art", "northwoods decor", "sunrise painting",
      "lake wall art", "nature lover gift", "oil painting print", "lodge decor", "bird lover gift", "gift for dad", "rustic decor"]),
    ("frog-strawberry-patch", "pillow",
     "Frog Throw Pillow with Strawberries, Painted Cottagecore Cushion, Cute Garden Sofa Decor, Gift for Teens",
     "A cute green frog sits among ripe red strawberries and white blossoms, painted on a soft cream cushion.",
     ("🐸", "BERRY SWEET", "Frog green, strawberry red and soft white. Whimsical, cheerful and fresh."),
     [("Cute Frog", "full of charm"), ("Strawberries", "ripe red berries and blossoms"), ("Cream Background", "light and fresh"), BOTH],
     "Perfect on a sofa, bed, dorm chair or reading nook.",
     ["Living rooms", "Bedrooms", "Dorm rooms", "Kids rooms", "Reading nooks", "Cottagecore decor"],
     "A fun gift for frog lovers, teens and students. Matches our frogs and strawberries blanket.",
     "Hoppy days ahead.",
     ["frog pillow", "frog lover gift", "cottagecore pillow", "strawberry pillow", "cute frog decor", "dorm decor",
      "cushion cover", "gift for teen", "garden pillow", "sofa pillow", "whimsical decor", "kids room decor", "spring pillow"]),
    ("border-collie-wildflowers", "pillow",
     "Border Collie Throw Pillow with Wildflowers, Painted Farm Cushion, Farmhouse Sofa Decor, Gift for Dog Moms",
     "A black and white border collie sits among daisies, cornflowers and wild grasses, painted on a soft cream cushion.",
     ("🐾", "LOYAL AND BRIGHT", "Black, white and cornflower blue. Fresh, friendly and cheerful."),
     [("Border Collie", "smart and loyal"), ("Wildflowers", "daisies and cornflowers"), ("Cream Background", "light and fresh"), BOTH],
     "Perfect on a sofa, bed, porch swing or reading chair.",
     ["Living rooms", "Bedrooms", "Porches", "Reading nooks", "Farmhouse homes", "Spring decor"],
     "A sweet gift for border collie owners, dog moms and farm families. Matches our border collie blanket.",
     "Home is where my dog is.",
     ["border collie", "dog pillow", "dog mom gift", "dog lover gift", "farmhouse pillow", "wildflower pillow",
      "cushion cover", "farm dog decor", "sofa pillow", "spring pillow", "pet lover gift", "collie gift", "country decor"]),
    ("cardinal-heart-wreath", "pillow",
     "Cardinal Throw Pillow with Heart Wreath, Painted Valentine Cushion, Rose Farmhouse Decor, Memorial Gift",
     "A bright red cardinal perches on a heart-shaped wreath of twigs, berries and pink roses, painted on a soft cream cushion.",
     ("❤️", "WRAPPED IN LOVE", "Cardinal red, rose pink and warm twig brown. Romantic and heartfelt."),
     [("Red Cardinal", "a cherished symbol of love"), ("Heart Wreath", "twigs, berries and roses"), ("Cream Background", "light and soft"), BOTH],
     "Perfect on a sofa, bed, porch chair or reading nook.",
     ["Living rooms", "Bedrooms", "Porches", "Reading nooks", "Farmhouse homes", "Valentine decor"],
     "A heartfelt sympathy, Valentine's or Mother's Day gift for bird lovers.",
     "When cardinals appear, angels are near.",
     ["cardinal pillow", "valentine pillow", "heart pillow", "memorial gift", "sympathy gift", "farmhouse pillow",
      "cushion cover", "red bird decor", "rose pillow", "sofa pillow", "gift for mom", "bird lover gift", "romantic decor"]),
    ("beagle-puppy-daisies", "pillow",
     "Beagle Puppy Throw Pillow with Daisies, Painted Dog Cushion, Cottage Sofa Decor, Gift for Hound Moms",
     "A cute beagle puppy sits among white daisies and yellow buttercups, painted on a soft cream cushion.",
     ("🐶", "PUPPY LOVE", "Warm tan, white and daisy yellow. Sweet, cheerful and cozy."),
     [("Beagle Puppy", "big eyes and floppy ears"), ("Daisies", "white and yellow blooms"), ("Cream Background", "light and fresh"), BOTH],
     "Perfect on a sofa, bed, reading chair or kids room.",
     ["Living rooms", "Bedrooms", "Reading nooks", "Kids rooms", "Cottages", "Spring decor"],
     "A sweet gift for beagle owners, dog moms and dog lovers. Matches our beagles and daisies blanket.",
     "Life is better with a beagle.",
     ["beagle pillow", "beagle gift", "dog pillow", "dog mom gift", "dog lover gift", "puppy pillow",
      "cushion cover", "daisy pillow", "sofa pillow", "spring pillow", "pet lover gift", "cottage decor", "hound dog decor"]),
    ("red-panda-cherry-blossoms", "pillow",
     "Red Panda Throw Pillow with Cherry Blossoms, Painted Cute Animal Cushion, Whimsical Bedroom Decor, Gift for Teens",
     "A cute red panda sits on a branch of pink cherry blossoms, painted on a soft cream cushion.",
     ("🌸", "BLOSSOM BUDDY", "Russet orange, blossom pink and soft brown. Cute, gentle and dreamy."),
     [("Red Panda", "fluffy and adorable"), ("Cherry Blossoms", "soft pink spring flowers"), ("Cream Background", "light and soft"), BOTH],
     "Perfect on a bed, sofa, dorm chair or reading nook.",
     ["Bedrooms", "Dorm rooms", "Kids rooms", "Living rooms", "Reading nooks", "Spring decor"],
     "A fun gift for red panda fans, teens, students and animal lovers. Matches our red panda blanket.",
     "Small, fluffy and full of joy.",
     ["red panda pillow", "red panda gift", "cute animal decor", "cherry blossom", "gift for teen", "dorm decor",
      "cushion cover", "kawaii pillow", "sofa pillow", "spring pillow", "animal lover gift", "kids room decor", "whimsical decor"]),
    ("hen-teacup-roses", "pillow",
     "Hen in Teacup Throw Pillow with Roses, Painted Chicken Cushion, Farmhouse Kitchen Decor, Homestead Gift",
     "A fluffy brown hen sits in a vintage floral teacup surrounded by pink roses, painted on a soft cream cushion.",
     ("🐔", "TEA TIME ON THE FARM", "Warm brown, rose pink and teacup blue. Charming, fun and cozy."),
     [("Fluffy Hen", "full of farmhouse charm"), ("Vintage Teacup", "floral and sweet"), ("Pink Roses", "soft romantic blooms"), BOTH],
     "Perfect on a kitchen bench, sofa, porch chair or breakfast nook.",
     ["Kitchens", "Living rooms", "Porches", "Breakfast nooks", "Farmhouse homes", "Cottages"],
     "A fun gift for chicken keepers, tea lovers and farm families. Great for birthdays and housewarmings.",
     "Life is better with chickens.",
     ["chicken pillow", "hen pillow", "chicken lover gift", "farmhouse pillow", "teacup decor", "tea lover gift",
      "cushion cover", "kitchen decor", "rose pillow", "sofa pillow", "farm animal decor", "homestead gift", "country decor"]),
]

BLANKETS = {
    "beagles-daisies": dict(
        title="Beagle Blanket with Daisies, Velveteen Plush Throw, Cute Puppy Sofa Decor, Gift for Dog Moms",
        opener="Beagles and puppies sit, play and nap among white daisies and yellow buttercups on a soft cream velveteen throw.",
        mood=("🐶", "PUPPY LOVE", "Warm tan, white and daisy yellow. Happy, cozy and cheerful."),
        love=[("Beagles", "playful dogs and puppies"), ("Daisies", "white and yellow blooms"), ("Cream Background", "light and bright"), PLUSH],
        where="Perfect for the sofa, the bed, a reading chair or snuggles with your pup.",
        ideal=["Living rooms", "Bedrooms", "Reading nooks", "Kids rooms", "Cottages", "Spring decor"],
        gift="A heartwarming gift for beagle owners, dog moms and dog lovers. Matches our beagle puppy pillow.",
        closer="Life is better with a beagle.",
        tags=["beagle blanket", "beagle gift", "dog blanket", "velveteen blanket", "dog mom gift", "dog lover gift", "cozy throw", "plush blanket", "sofa blanket", "puppy blanket", "daisy decor", "spring blanket", "pet lover gift"]),
    "frogs-strawberries": dict(
        title="Frog Blanket with Strawberries, Velveteen Plush Throw, Cottagecore Sofa Decor, Cute Gift for Teens",
        opener="Cute green frogs sit and leap among red strawberries, white blossoms and leaves on a soft cream velveteen throw.",
        mood=("🐸", "BERRY SWEET", "Frog green, strawberry red and soft white. Whimsical, cheerful and cozy."),
        love=[("Cute Frogs", "sitting and leaping"), ("Strawberries", "ripe berries and blossoms"), ("Cream Background", "light and fresh"), PLUSH],
        where="Perfect for the sofa, a dorm bed, a reading chair or movie nights.",
        ideal=["Living rooms", "Bedrooms", "Dorm rooms", "Kids rooms", "Reading nooks", "Cottagecore decor"],
        gift="A fun gift for frog lovers, teens and students. Matches our frog and strawberry pillow.",
        closer="Hoppy days ahead.",
        tags=["frog blanket", "frog lover gift", "cottagecore throw", "velveteen blanket", "strawberry decor", "cute frog decor", "cozy throw", "plush blanket", "sofa blanket", "dorm decor", "gift for teen", "whimsical throw", "spring blanket"]),
    "cardinals-magnolia": dict(
        title="Cardinal Blanket with Magnolia Blossoms, Velveteen Plush Throw, Spring Farmhouse Sofa Decor, Memorial Gift",
        opener="Red cardinals perch and fly among pink and white magnolia blossoms and buds on a soft cream velveteen throw.",
        mood=("❤️", "TOGETHER IN BLOOM", "Cardinal red, blush pink and soft brown. Fresh, hopeful and cozy."),
        love=[("Red Cardinals", "a cherished symbol of love"), ("Magnolia Blossoms", "soft pink and white"), ("Cream Background", "light and bright"), PLUSH],
        where="Perfect for the sofa, a reading chair, the bed or a cozy porch swing.",
        ideal=["Living rooms", "Bedrooms", "Reading nooks", "Porches", "Farmhouse homes", "Spring decor"],
        gift="Many believe cardinals are a sign that loved ones are near. A heartfelt sympathy or Mother's Day gift. Matches our cardinal magnolia canvas.",
        closer="Wrapped in love, always.",
        tags=["cardinal blanket", "bird blanket", "spring blanket", "velveteen blanket", "memorial gift", "sympathy gift", "cozy throw", "plush blanket", "sofa blanket", "red bird decor", "magnolia decor", "gift for mom", "farmhouse throw"]),
    "horses-lupines": dict(
        title="Horse Blanket with Lupine Flowers, Velveteen Plush Throw, Spring Farmhouse Bedroom Decor, Gift for Equestrians",
        opener="Chestnut, bay, grey and appaloosa horses stand and trot among purple and pink lupines on a soft cream velveteen throw.",
        mood=("🐴", "MEADOW DREAMS", "Chestnut brown, lupine purple and blush pink. Gentle, free and cozy."),
        love=[("Horses", "standing and trotting"), ("Lupine Flowers", "purple and pink spires"), ("Cream Background", "light and airy"), PLUSH],
        where="Perfect for the bed, sofa, a reading chair or the barn lounge.",
        ideal=["Bedrooms", "Living rooms", "Reading nooks", "Dorm rooms", "Farmhouse homes", "Spring decor"],
        gift="A lovely gift for horse girls, riders and equestrians. Matches our appaloosa lupine canvas.",
        closer="Born to ride, made to dream.",
        tags=["horse blanket", "horse lover gift", "equestrian gift", "velveteen blanket", "horse girl gift", "lupine decor", "cozy throw", "plush blanket", "sofa blanket", "spring blanket", "wildflower throw", "pony blanket", "gift for rider"]),
    "border-collies-wildflowers": dict(
        title="Border Collie Blanket with Wildflowers, Velveteen Plush Throw, Farmhouse Sofa Decor, Gift for Dog Moms",
        opener="Black and white border collies sit, run and rest among daisies, cornflowers and wildflower sprigs on a soft cream velveteen throw.",
        mood=("🐾", "LOYAL AND BRIGHT", "Black, white and cornflower blue. Fresh, friendly and cozy."),
        love=[("Border Collies", "smart and playful"), ("Wildflowers", "daisies and cornflowers"), ("Cream Background", "light and fresh"), PLUSH],
        where="Perfect for the sofa, the bed, a reading chair or snuggles with your dog.",
        ideal=["Living rooms", "Bedrooms", "Reading nooks", "Porches", "Farmhouse homes", "Spring decor"],
        gift="A sweet gift for border collie owners, dog moms and farm families. Matches our border collie pillow.",
        closer="Home is where my dog is.",
        tags=["border collie", "dog blanket", "dog mom gift", "velveteen blanket", "dog lover gift", "collie gift", "cozy throw", "plush blanket", "sofa blanket", "spring blanket", "wildflower throw", "farm dog decor", "pet lover gift"]),
    "red-pandas-cherry-blossoms": dict(
        title="Red Panda Blanket with Cherry Blossoms, Velveteen Plush Throw, Cute Animal Bedroom Decor, Gift for Teens",
        opener="Cute red pandas sit, nap and climb among pink cherry blossom sprigs and petals on a soft cream velveteen throw.",
        mood=("🌸", "BLOSSOM BUDDIES", "Russet orange, blush pink and soft brown. Cute, gentle and dreamy."),
        love=[("Red Pandas", "fluffy and adorable"), ("Cherry Blossoms", "soft pink spring flowers"), ("Cream Background", "light and soft"), PLUSH],
        where="Perfect for the bed, sofa, a dorm room or movie nights.",
        ideal=["Bedrooms", "Dorm rooms", "Kids rooms", "Living rooms", "Reading nooks", "Spring decor"],
        gift="A fun gift for red panda fans, teens, students and animal lovers. Matches our red panda pillow.",
        closer="Small, fluffy and full of joy.",
        tags=["red panda blanket", "red panda gift", "cute animal throw", "velveteen blanket", "cherry blossom", "gift for teen", "cozy throw", "plush blanket", "sofa blanket", "dorm decor", "kawaii blanket", "spring blanket", "animal lover gift"]),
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
    json.dump(out, open(f"{REPO}/listings/batch12.json", "w"), ensure_ascii=False, indent=1)
    print(len(out), "items", [len(v["title"]) for v in out.values()])
    for p in problems:
        print("PROBLEM", p)

"""Copy for batch22 (28 Dec 2026): 6 canvases, 6 pillows, 6 blankets -> listings/batch22.json
Theme: spring; cardinal viburnum, clydesdale, shih tzu, british shorthair, baby chick, cedar waxwing; matching sets."""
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
    ("cardinal-snowball-viburnum-spring", "canvas",
     "Cardinal on Snowball Viburnum Canvas Wall Art, Spring Red Bird Oil Painting, Memorial Gift, White Blossom Farmhouse Decor",
     "A bright red cardinal perches among round white snowball viburnum blooms and fresh green leaves under a soft spring sky.",
     ("❤️", "SNOWBALL BLOOMS", "Cardinal red, snowball white and fresh leaf green. Hopeful, gentle and calm."),
     [("Northern Cardinal", "a beloved symbol of hope"), ("Snowball Viburnum", "round white spring blooms"), ("Soft Sky", "light and airy"), OIL],
     "Lovely above a sofa, bed, mantel or breakfast table.",
     ["Living rooms", "Bedrooms", "Entryways", "Kitchens", "Farmhouse homes", "Spring decor"],
     "Many believe a cardinal means a loved one is near. A heartfelt sympathy, Mother's Day or birthday gift. Matches our cardinal viburnum pillow and blanket.",
     "When cardinals appear, angels are near.",
     ["cardinal wall art", "cardinal painting", "memorial gift", "sympathy gift", "white floral art", "spring wall art",
      "red bird art", "viburnum art", "oil painting print", "bird lover gift", "farmhouse decor", "canvas wall art", "remembrance gift"]),
    ("clydesdale-horses-spring-orchard", "canvas",
     "Clydesdale Horses in Spring Orchard Canvas Wall Art, Draft Horse Oil Painting, Equestrian Gift, Farmhouse Living Room Decor",
     "Two bay Clydesdale horses with white feathered legs graze beneath blossoming apple trees in a sunny spring orchard.",
     ("🐴", "ORCHARD GIANTS", "Bay brown, blossom pink and fresh green. Strong, gentle and peaceful."),
     [("Clydesdale Horses", "gentle giants with feathered legs"), ("Spring Orchard", "pink and white blossoms"), ("Sunny Meadow", "warm and calm"), OIL],
     "Beautiful above a sofa, bed, fireplace or in an office.",
     ["Living rooms", "Bedrooms", "Offices", "Farmhouses", "Country homes", "Equestrian homes"],
     "A heartwarming gift for horse lovers, farm families and Mother's Day. Matches our Clydesdale pillow and blanket.",
     "Gentle strength, quiet grace.",
     ["horse wall art", "clydesdale art", "horse painting", "equestrian gift", "horse lover gift", "orchard wall art",
      "spring wall art", "farmhouse decor", "draft horse art", "country decor", "oil painting print", "canvas wall art", "gift for mom"]),
    ("zinnias-mason-jar", "canvas",
     "Zinnias in Mason Jar Canvas Wall Art, Colorful Floral Still Life Oil Painting, Farmhouse Kitchen Decor, Mother's Day Gift",
     "Bright pink, orange and red zinnias spill from a vintage glass mason jar on a wooden table in warm summer window light.",
     ("🌸", "SUMMER BOUQUET", "Zinnia pink, coral orange and warm wood. Cheerful, bright and cozy."),
     [("Zinnias", "bold garden colors"), ("Mason Jar", "vintage country charm"), ("Window Light", "soft and golden"), OIL],
     "Lovely in a kitchen, dining room, entryway or above a bed.",
     ["Kitchens", "Dining rooms", "Entryways", "Bedrooms", "Farmhouses", "Summer decor"],
     "A sweet Mother's Day, birthday or housewarming gift for gardeners and flower lovers.",
     "Bloom with joy.",
     ["zinnia wall art", "floral painting", "colorful wall art", "still life art", "floral wall art", "farmhouse decor",
      "kitchen wall art", "summer wall art", "gift for mom", "flower lover gift", "oil painting print", "canvas wall art", "mason jar art"]),
    ("cottage-garden-gate-roses", "canvas",
     "Cottage Garden Gate with Climbing Roses Canvas Wall Art, Country Oil Painting, Rustic Decor, Housewarming Gift",
     "Pink climbing roses tumble over a weathered wooden garden gate and stone wall, with a winding path and cottage flowers beyond.",
     ("🌹", "GARDEN GATE", "Rose pink, stone gray and leafy green. Nostalgic, romantic and welcoming."),
     [("Climbing Roses", "soft pink blooms"), ("Wooden Gate", "weathered and charming"), ("Garden Path", "inviting and peaceful"), OIL],
     "Beautiful above a sofa, fireplace, entry table or in a hallway.",
     ["Living rooms", "Entryways", "Hallways", "Bedrooms", "Cottages", "Country homes"],
     "A warm housewarming, new home or retirement gift for anyone who loves a garden.",
     "Come in, the roses are blooming.",
     ["cottage wall art", "rose garden art", "garden gate art", "farmhouse decor", "country wall art", "garden wall art",
      "summer wall art", "rustic wall art", "housewarming gift", "new home gift", "oil painting print", "canvas wall art", "romantic decor"]),
    ("trumpeter-swans-mountain-lake", "canvas",
     "Trumpeter Swans on Mountain Lake Canvas Wall Art, Wildlife Oil Painting, Rustic Lodge Decor, Nature Lover Gift",
     "A pair of white trumpeter swans glide across a calm mountain lake at dawn, with misty pines and soft golden light on the water.",
     ("🦢", "LAKE AT DAWN", "Swan white, lake blue and soft dawn gold. Serene, graceful and wild."),
     [("Trumpeter Swans", "a graceful pair"), ("Mountain Lake", "glassy morning water"), ("Misty Pines", "quiet and peaceful"), OIL],
     "Striking above a sofa, fireplace, bed or in a den.",
     ["Living rooms", "Bedrooms", "Dens", "Cabins", "Lodges", "Lake houses"],
     "A lovely anniversary, wedding or housewarming gift for nature and lake lovers.",
     "Together, always.",
     ["swan wall art", "swan painting", "wildlife art", "lake painting", "lodge decor", "cabin wall art",
      "lake house decor", "rustic wall art", "nature lover gift", "anniversary gift", "oil painting print", "canvas wall art", "rustic decor"]),
    ("lynx-spring-forest", "canvas",
     "Lynx in Spring Forest Canvas Wall Art, Wild Cat Oil Painting, Rustic Lodge Decor, Gift for Him",
     "A Canada lynx with tufted ears steps through a misty spring forest of birch and pine, soft light falling through the trees.",
     ("🐾", "FOREST WATCHER", "Lynx gray, birch white and moss green. Quiet, wild and strong."),
     [("Canada Lynx", "tufted ears, calm gaze"), ("Spring Forest", "birch and pine"), ("Misty Light", "soft and moody"), OIL],
     "Striking above a sofa, fireplace, desk or in a den.",
     ["Living rooms", "Dens", "Offices", "Cabins", "Lodges", "Mountain homes"],
     "A great gift for hunters, hikers and wildlife lovers. Perfect for Father's Day.",
     "Stay wild.",
     ["lynx wall art", "wild cat art", "wildlife art", "lynx painting", "forest wall art", "lodge decor",
      "cabin wall art", "rustic wall art", "nature lover gift", "gift for him", "oil painting print", "canvas wall art", "rustic decor"]),
    ("cardinal-snowball-viburnum", "pillow",
     "Cardinal Throw Pillow with Snowball Viburnum, Painted Red Bird Cushion, White Blossom Farmhouse Sofa Decor, Memorial Gift",
     "A bright red cardinal perches among round white snowball viburnum blooms, painted on a soft cream cushion.",
     ("❤️", "SNOWBALL AND HOPE", "Cardinal red, blossom white and soft cream. Gentle, hopeful and warm."),
     [("Red Cardinal", "a cherished symbol of love"), ("Snowball Viburnum", "round white blooms"), ("Cream Background", "light and fresh"), BOTH],
     "Perfect on a sofa, armchair, bed or porch swing.",
     ["Living rooms", "Bedrooms", "Reading nooks", "Sunrooms", "Farmhouse homes", "Spring decor"],
     "A comforting sympathy, Mother's Day or birthday gift. Matches our cardinal viburnum canvas and cardinal blanket.",
     "Love never leaves us.",
     ["cardinal pillow", "cardinal gift", "memorial gift", "sympathy gift", "red bird pillow", "spring pillow",
      "farmhouse pillow", "white floral pillow", "cushion cover", "sofa pillow", "bird lover gift", "gift for mom", "throw pillow"]),
    ("clydesdale-horse-lupines", "pillow",
     "Clydesdale Horse Throw Pillow with Lupines, Painted Gentle Giant Cushion, Spring Farmhouse Sofa Decor, Equestrian Gift",
     "A bay Clydesdale horse with white feathered legs stands among purple and pink lupines, painted on a soft cream cushion.",
     ("🐴", "GENTLE GIANT", "Bay brown, lupine purple and soft cream. Strong, gentle and cozy."),
     [("Clydesdale Horse", "feathered legs, kind eyes"), ("Lupines", "tall spring spires"), ("Cream Background", "light and fresh"), BOTH],
     "Perfect on a sofa, bed, reading chair or in a kids room.",
     ["Living rooms", "Bedrooms", "Kids rooms", "Reading nooks", "Farmhouses", "Spring decor"],
     "A sweet gift for horse lovers, horse girls and riders. Matches our Clydesdale orchard canvas and Clydesdale blanket.",
     "Gentle strength.",
     ["horse pillow", "clydesdale pillow", "horse lover gift", "equestrian gift", "horse girl gift", "lupine pillow",
      "farmhouse pillow", "cushion cover", "sofa pillow", "purple pillow", "spring pillow", "country decor", "throw pillow"]),
    ("shih-tzu-peonies", "pillow",
     "Shih Tzu Throw Pillow with Pink Peonies, Painted Puppy Cushion, Pastel Cottage Sofa Decor, Gift for Dog Moms",
     "A fluffy white and gold Shih Tzu with a tiny topknot sits among soft pink peonies, painted on a soft cream cushion.",
     ("🐶", "PEONY PUP", "Shih Tzu gold, peony pink and soft cream. Sweet, playful and cozy."),
     [("Shih Tzu", "fluffy coat, sweet face"), ("Pink Peonies", "lush ruffled blooms"), ("Cream Background", "light and fresh"), BOTH],
     "Perfect on a sofa, bed, reading chair or dog nook.",
     ["Living rooms", "Bedrooms", "Reading nooks", "Farmhouses", "Cottages", "Spring decor"],
     "A heartwarming gift for Shih Tzu owners, dog moms and dog lovers. Matches our Shih Tzus and peonies blanket.",
     "Life is better with a Shih Tzu.",
     ["shih tzu gift", "shih tzu pillow", "dog mom gift", "dog pillow", "peony pillow", "dog lover gift",
      "pink pillow", "pastel pillow", "cushion cover", "sofa pillow", "cottage decor", "pet lover gift", "throw pillow"]),
    ("british-shorthair-cat-hydrangeas", "pillow",
     "British Shorthair Cat Throw Pillow with Blue Hydrangeas, Painted Gray Kitty Cushion, Cottage Sofa Decor, Gift for Feline Lovers",
     "A round-faced blue gray British Shorthair cat with copper eyes sits among soft blue hydrangeas, painted on a soft cream cushion.",
     ("🐱", "HYDRANGEA PURRS", "Blue gray, hydrangea blue and soft cream. Calm, sweet and cozy."),
     [("British Shorthair", "plush gray coat, copper eyes"), ("Blue Hydrangeas", "soft garden blooms"), ("Cream Background", "light and fresh"), BOTH],
     "Perfect on a sofa, bed, window seat or reading chair.",
     ["Living rooms", "Bedrooms", "Window seats", "Reading nooks", "Cottages", "Spring decor"],
     "A lovely gift for cat moms, cat lovers and British Shorthair owners. Matches our British Shorthair cats and hydrangeas blanket.",
     "Purrfectly calm.",
     ["cat pillow", "gray cat pillow", "cat mom gift", "cat lover gift", "kitty pillow", "hydrangea pillow",
      "blue pillow", "british shorthair", "cushion cover", "sofa pillow", "cottage decor", "pet lover gift", "throw pillow"]),
    ("baby-chick-forget-me-nots", "pillow",
     "Baby Chick Throw Pillow with Forget Me Nots, Painted Yellow Peep Cushion, Spring Farmhouse Sofa Decor, Easter Gift",
     "A fluffy yellow baby chick stands among tiny blue forget me not flowers, painted on a soft cream cushion.",
     ("🐣", "LITTLE PEEP", "Chick yellow, forget me not blue and soft cream. Sweet, fresh and cheerful."),
     [("Baby Chick", "fluffy and sweet"), ("Forget Me Nots", "tiny blue blooms"), ("Cream Background", "light and fresh"), BOTH],
     "Perfect on a sofa, bed, kitchen chair or kids room.",
     ["Living rooms", "Bedrooms", "Kids rooms", "Kitchens", "Farmhouses", "Spring decor"],
     "A charming Easter, spring or housewarming gift for farm lovers. Matches our baby chicks and forget me nots blanket.",
     "Hello, spring.",
     ["chick pillow", "baby chick decor", "easter pillow", "spring pillow", "farmhouse pillow", "farm animal pillow",
      "yellow pillow", "blue floral pillow", "cushion cover", "sofa pillow", "easter decor", "easter gift", "throw pillow"]),
    ("cedar-waxwing-dogwood", "pillow",
     "Cedar Waxwing Throw Pillow with Dogwood Blossoms, Painted Songbird Cushion, Spring Farmhouse Sofa Decor, Bird Lover Gift",
     "A sleek cedar waxwing with a soft crest perches among white dogwood blossoms, painted on a soft cream cushion.",
     ("🐦", "SPRING SONGBIRD", "Waxwing tan, dogwood white and soft cream. Elegant, calm and cozy."),
     [("Cedar Waxwing", "silky feathers, soft crest"), ("Dogwood Blossoms", "white spring petals"), ("Cream Background", "light and fresh"), BOTH],
     "Perfect on a sofa, bed, porch swing or sunroom chair.",
     ["Living rooms", "Bedrooms", "Sunrooms", "Porches", "Farmhouses", "Spring decor"],
     "A sweet gift for bird watchers, gardeners and nature lovers. Matches our cedar waxwings and dogwood blanket.",
     "Sing your own song.",
     ["cedar waxwing", "bird pillow", "bird lover gift", "songbird decor", "dogwood pillow", "garden pillow",
      "nature lover gift", "white floral pillow", "cushion cover", "sofa pillow", "farmhouse pillow", "spring pillow", "throw pillow"]),
]

BLANKETS = {
    "cardinals-snowball-viburnum": dict(
        title="Cardinal Blanket with Snowball Viburnum, Velveteen Plush Throw, White Blossom Farmhouse Sofa Decor, Memorial Gift",
        opener="Red cardinals perch and fly among white snowball viburnum sprigs on a soft cream velveteen throw.",
        mood=("❤️", "WRAPPED IN BLOOMS", "Cardinal red, blossom white and soft cream. Cozy, hopeful and gentle."),
        love=[("Red Cardinals", "a cherished symbol of love"), ("Snowball Viburnum", "round white blooms"), ("Cream Background", "light and fresh"), PLUSH],
        where="Perfect for the sofa, bed, a reading chair or porch evenings.",
        ideal=["Living rooms", "Bedrooms", "Reading nooks", "Sunrooms", "Farmhouse homes", "Spring decor"],
        gift="A comforting sympathy, Mother's Day or birthday gift. Matches our cardinal viburnum pillow and canvas.",
        closer="Love that stays close.",
        tags=["cardinal blanket", "cardinal gift", "memorial gift", "sympathy gift", "velveteen blanket", "red bird throw", "cozy throw", "plush blanket", "sofa blanket", "spring blanket", "white floral throw", "gift for mom", "bird lover gift"]),
    "clydesdale-horses-lupines": dict(
        title="Clydesdale Horse Blanket with Lupines, Velveteen Plush Throw, Gentle Giant Farmhouse Decor, Gift for Equestrians",
        opener="Bay Clydesdale horses stand, trot and graze among purple lupine sprigs on a soft cream velveteen throw.",
        mood=("🐴", "GENTLE GIANTS", "Bay brown, lupine purple and soft cream. Strong, gentle and cozy."),
        love=[("Clydesdale Horses", "feathered legs, kind eyes"), ("Lupines", "tall spring spires"), ("Cream Background", "light and warm"), PLUSH],
        where="Perfect for the bed, sofa, a kids room or a horse girl's room.",
        ideal=["Bedrooms", "Living rooms", "Kids rooms", "Reading nooks", "Farmhouses", "Spring decor"],
        gift="A sweet gift for horse lovers, horse girls and riders. Matches our Clydesdale pillow and orchard canvas.",
        closer="Strong and cozy.",
        tags=["horse blanket", "clydesdale blanket", "horse lover gift", "equestrian gift", "horse girl gift", "velveteen blanket", "cozy throw", "plush blanket", "sofa blanket", "purple blanket", "lupine blanket", "country decor", "spring blanket"]),
    "shih-tzus-peonies": dict(
        title="Shih Tzu Blanket with Pink Peonies, Velveteen Plush Throw, Pastel Puppy Cottage Decor, Gift for Dog Moms",
        opener="Fluffy Shih Tzus sit, nap and play among pink peony sprigs on a soft cream velveteen throw.",
        mood=("🐶", "PEONY PUPS", "Shih Tzu gold, peony pink and soft cream. Sweet, playful and cozy."),
        love=[("Shih Tzus", "fluffy coats, sweet faces"), ("Pink Peonies", "lush ruffled blooms"), ("Cream Background", "light and bright"), PLUSH],
        where="Perfect for the sofa, the bed, a reading chair or snuggles with your pup.",
        ideal=["Living rooms", "Bedrooms", "Reading nooks", "Farmhouses", "Cottages", "Spring decor"],
        gift="A heartwarming gift for Shih Tzu owners, dog moms and dog lovers. Matches our Shih Tzu pillow.",
        closer="Snuggles and topknots.",
        tags=["shih tzu gift", "shih tzu blanket", "dog blanket", "dog mom gift", "velveteen blanket", "dog lover gift", "cozy throw", "plush blanket", "sofa blanket", "peony blanket", "pink blanket", "pastel blanket", "pet lover gift"]),
    "british-shorthair-cats-hydrangeas": dict(
        title="British Shorthair Cat Blanket with Blue Hydrangeas, Velveteen Plush Throw, Gray Kitty Cottage Decor, Gift for Feline Lovers",
        opener="Round-faced blue gray British Shorthair cats sit, nap and stretch among blue hydrangea sprigs on a soft cream velveteen throw.",
        mood=("🐱", "HYDRANGEA CAT NAP", "Blue gray, hydrangea blue and soft cream. Calm, sweet and cozy."),
        love=[("British Shorthairs", "plush gray coats, copper eyes"), ("Blue Hydrangeas", "soft garden blooms"), ("Cream Background", "light and soft"), PLUSH],
        where="Perfect for the sofa, bed, window seat or a cat nap of your own.",
        ideal=["Living rooms", "Bedrooms", "Window seats", "Reading nooks", "Cottages", "Spring decor"],
        gift="A lovely gift for cat moms, cat lovers and British Shorthair owners. Matches our British Shorthair cat pillow.",
        closer="Curl up like a cat.",
        tags=["cat blanket", "gray cat blanket", "cat mom gift", "cat lover gift", "velveteen blanket", "hydrangea blanket", "cozy throw", "plush blanket", "sofa blanket", "blue blanket", "spring blanket", "british shorthair", "pet lover gift"]),
    "baby-chicks-forget-me-nots": dict(
        title="Baby Chick Blanket with Forget Me Nots, Velveteen Plush Throw, Yellow Spring Farmhouse Decor, Easter Gift",
        opener="Fluffy yellow baby chicks peep, hop and play among tiny blue forget me not sprigs on a soft cream velveteen throw.",
        mood=("🐣", "LITTLE PEEPS", "Chick yellow, forget me not blue and soft cream. Sweet, fresh and cheerful."),
        love=[("Baby Chicks", "fluffy and sweet"), ("Forget Me Nots", "tiny blue blooms"), ("Cream Background", "light and bright"), PLUSH],
        where="Perfect for the sofa, bed, kids room or a nursery.",
        ideal=["Living rooms", "Bedrooms", "Kids rooms", "Nurseries", "Farmhouses", "Spring decor"],
        gift="A charming Easter, spring or baby shower gift for farm lovers. Matches our baby chick pillow.",
        closer="Hello, spring.",
        tags=["chick blanket", "baby chick decor", "easter blanket", "spring blanket", "velveteen blanket", "farm animal throw", "cozy throw", "plush blanket", "sofa blanket", "yellow blanket", "easter gift", "nursery blanket", "kids room decor"]),
    "cedar-waxwings-dogwood": dict(
        title="Cedar Waxwing Blanket with Dogwood Blossoms, Velveteen Plush Throw, Songbird Farmhouse Sofa Decor, Bird Lover Gift",
        opener="Sleek cedar waxwings perch and flutter among white dogwood blossom sprigs on a soft cream velveteen throw.",
        mood=("🐦", "SPRING SONG", "Waxwing tan, dogwood white and soft cream. Elegant, calm and cozy."),
        love=[("Cedar Waxwings", "silky feathers, soft crests"), ("Dogwood Blossoms", "white spring petals"), ("Cream Background", "light and bright"), PLUSH],
        where="Perfect for the sofa, bed, porch swing or a sunroom chair.",
        ideal=["Living rooms", "Bedrooms", "Sunrooms", "Porches", "Farmhouses", "Spring decor"],
        gift="A sweet gift for bird watchers, gardeners and nature lovers. Matches our cedar waxwing pillow.",
        closer="Wrapped in song.",
        tags=["cedar waxwing", "bird blanket", "bird lover gift", "songbird decor", "velveteen blanket", "dogwood blanket", "cozy throw", "plush blanket", "sofa blanket", "spring blanket", "white floral throw", "nature lover gift", "gardener gift"]),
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
    json.dump(out, open(f"{REPO}/listings/batch22.json", "w"), ensure_ascii=False, indent=1)
    print(len(out), "items", [len(v["title"]) for v in out.values()])
    for p in problems:
        print("PROBLEM", p)

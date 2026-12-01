"""Copy for the velveteen blanket batch -> listings/blankets.json"""
import json
import os
import re

from copy_v3 import THANKS

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

SIZES = """📏 AVAILABLE SIZES
• 30 × 40 inches (76 × 102 cm), a lap or baby size throw
• 50 × 60 inches (127 × 152 cm), the classic sofa throw
• 60 × 80 inches (152 × 203 cm), big enough to share or to cover a bed
Pick your size from the menu before adding to cart. The size guide photo shows all three side by side."""

GOOD = """🧺 GOOD TO KNOW
• Velveteen plush, 100% polyester, medium heavy weight and extra soft to the touch
• Printed on one side in rich, vivid color, soft white back
• Machine wash cold on a gentle cycle, tumble dry low, do not iron or bleach
• Sizes can run up to 3 inches (7 cm) smaller than listed because of the way the fabric is cut and sewn
• Made to order just for you, ready to ship in 2 to 5 business days
• FREE shipping worldwide
• Arrived damaged? Send us a photo within 14 days and we will replace it free of charge
• Not sure about the size? Send us a message before ordering and we're happy to help
• Colors can look slightly different from screen to screen
• Room decor in the photos is not included"""

ITEMS = {
    "cats-wildflowers": dict(
        title="Cat Blanket with Wildflowers, Velveteen Plush Throw, Cottagecore Sofa Decor, Cozy Gift for Kitty Lovers and Moms",
        opener="Painted cats nap, stretch and play among daisies, poppies and forget-me-nots on this soft velveteen throw.",
        mood=("🐈", "A HAPPY LITTLE CAT GARDEN", "Tabby, ginger, black, grey and calico cats tumble through a meadow of wildflowers in warm cream, sage and terracotta. Sweet, cozy and full of character."),
        love=[("Painted Cats", "five coat colors, each with its own pose"), ("Wildflowers", "daisies, poppies, clover and forget-me-nots"), ("Cozy Palette", "warm cream, sage, terracotta and dusty blue"), ("Velveteen Plush", "smooth, soft and warm")],
        where="Throw it over the sofa, fold it at the foot of the bed or keep it in a reading chair for chilly evenings.",
        ideal=["Living rooms", "Bedrooms", "Reading nooks", "Dorm rooms", "Cottagecore decor", "Cat lovers' homes"],
        gift="The purr-fect gift for a cat mom, cat dad or any friend who loves cats. Lovely for birthdays, Christmas and Mother's Day.",
        closer="Soft, warm and full of cats, just how it should be.",
        tags=["cat blanket", "cat lover gift", "cat mom gift", "velveteen blanket", "cottagecore blanket", "floral blanket", "cat throw blanket", "wildflower decor", "cozy throw", "plush blanket", "gift for her", "cat lady gift", "sofa blanket"],
    ),
    "vintage-mushrooms": dict(
        title="Vintage Mushroom Blanket, Velveteen Plush Throw, Cottagecore Woodland Botanical Decor, Forest Lover Gift",
        opener="Toadstools, chanterelles, ferns and acorns in an antique botanical style, printed on a soft velveteen throw.",
        mood=("🍄", "A WALK THROUGH AN OLD FOREST BOOK", "Rust red caps, ochre chanterelles and olive ferns on warm parchment cream, like a page from a vintage naturalist's notebook."),
        love=[("Woodland Mushrooms", "fly agaric, morels, chanterelles and porcini"), ("Little Details", "ferns, moss, acorns and tiny snails"), ("Vintage Palette", "rust, ochre, olive and brown on cream"), ("Velveteen Plush", "smooth, soft and warm")],
        where="Perfect on a sofa, a reading chair, the end of a bed or packed for cabin weekends.",
        ideal=["Living rooms", "Bedrooms", "Cabins", "Cottagecore decor", "Dark academia rooms", "Dorm rooms"],
        gift="A charming gift for mushroom lovers, foragers, gardeners and nature fans. Great for birthdays, Christmas and housewarmings.",
        closer="Cozy up with a little bit of the forest floor.",
        tags=["mushroom blanket", "cottagecore blanket", "woodland decor", "velveteen blanket", "mushroom gift", "botanical blanket", "forest throw", "goblincore decor", "plush throw", "cozy blanket", "nature lover gift", "fall throw blanket", "cabin blanket"],
    ),
    "highland-cows-winter": dict(
        title="Highland Cow Blanket, Winter Velveteen Plush Throw with Pine Trees, Rustic Farmhouse Sofa Decor, Country Christmas Gift",
        opener="Shaggy highland cows wander among snowy pines and winter berries on this soft, cozy velveteen throw.",
        mood=("🐮", "COZY CABIN COWS", "Rust and cream highland cows, little evergreens and cranberry reds on warm ivory. Rustic, cheerful and made for snuggling up on cold days."),
        love=[("Highland Cows", "fluffy coats and gentle faces"), ("Winter Woods", "snowy pines, pinecones and berries"), ("Warm Palette", "rust, forest green and cranberry"), ("Velveteen Plush", "smooth, soft and warm")],
        where="Drape it over a farmhouse sofa, a rocking chair or the foot of the bed all winter long.",
        ideal=["Living rooms", "Farmhouse homes", "Cabins and lodges", "Bedrooms", "Winter decor", "Kids rooms"],
        gift="A sweet gift for cow lovers, farm girls and anyone who loves the country. Perfect for Christmas, birthdays and winter housewarmings.",
        closer="A herd of fluffy friends to keep you warm.",
        tags=["highland cow", "cow blanket", "cow lover gift", "velveteen blanket", "farmhouse blanket", "winter blanket", "rustic decor", "cow throw blanket", "cozy throw", "plush blanket", "cabin decor", "western blanket", "farm animal gift"],
    ),
    "strawberries-blossoms": dict(
        title="Strawberry Blanket, Velveteen Plush Throw with Blossoms, Cottagecore Bedroom Decor, Cute Fruit Gift for Her",
        opener="Ripe strawberries, white blossoms and leafy vines painted on a soft velveteen throw in sweet pink and green.",
        mood=("🍓", "BERRY SWEET AND COZY", "Juicy red berries, tiny white flowers and fresh greens on soft blush cream. Cheerful, girly and perfect for slow mornings."),
        love=[("Strawberries", "ripe red berries with painted highlights"), ("Blossoms", "little white flowers and leafy vines"), ("Soft Palette", "blush, cream, red and leaf green"), ("Velveteen Plush", "smooth, soft and warm")],
        where="Lovely on a bed, a reading chair, a dorm room sofa or a sunny window seat.",
        ideal=["Bedrooms", "Dorm rooms", "Living rooms", "Girls rooms", "Cottagecore decor", "Kitchens and breakfast nooks"],
        gift="A cute gift for daughters, best friends and anyone who loves strawberries. Sweet for birthdays, graduations and Christmas.",
        closer="A little sweetness to wrap up in.",
        tags=["strawberry blanket", "strawberry gift", "cottagecore blanket", "velveteen blanket", "fruit blanket", "cute blanket", "coquette decor", "pink throw blanket", "girly room decor", "plush throw", "dorm blanket", "gift for daughter", "floral throw"],
    ),
    "scandi-folk-floral": dict(
        title="Scandinavian Folk Art Blanket, Nordic Floral Velveteen Plush Throw, Hygge Winter Sofa Decor, Cozy Home Gift",
        opener="Red and green folk flowers, little birds and hearts in a Nordic style, printed on a soft velveteen throw.",
        mood=("❄️", "HYGGE IN EVERY STITCH", "Cranberry red, pine green and mustard blooms on warm cream, inspired by old Scandinavian folk painting. Cozy for winter and lovely all year."),
        love=[("Folk Flowers", "bold blooms, leaves and vines"), ("Little Birds", "sweet birds and hearts tucked in between"), ("Nordic Palette", "cranberry, pine green and mustard on cream"), ("Velveteen Plush", "smooth, soft and warm")],
        where="Throw it over the sofa, an armchair by the fire or the bed in the guest room.",
        ideal=["Living rooms", "Scandinavian homes", "Cabins", "Bedrooms", "Holiday decor", "Farmhouse homes"],
        gift="A warm gift for anyone with Nordic roots or a love for folk art. Perfect for Christmas, housewarmings and hostess gifts.",
        closer="Wrap yourself in a little hygge.",
        tags=["folk art blanket", "scandinavian decor", "nordic blanket", "velveteen blanket", "hygge decor", "winter blanket", "floral throw", "red floral blanket", "cozy throw", "plush blanket", "housewarming gift", "christmas blanket", "swedish decor"],
    ),
    "dogs-daisies": dict(
        title="Dog Blanket with Daisies, Velveteen Plush Throw, Cute Puppy Sofa Decor, Cozy Gift for Pet Lovers and Moms",
        opener="Happy painted pups play, nap and roll among daisies and little wildflowers on this soft velveteen throw.",
        mood=("🐶", "A FIELD FULL OF GOOD DOGS", "Golden, black, brown and spotted pups in a meadow of daisies on warm cream. Cheerful, sweet and full of wagging tails."),
        love=[("Painted Pups", "playful dogs in all kinds of coats"), ("Daisies", "white daisies, buttercups and leafy sprigs"), ("Warm Palette", "cream, honey, sage and soft blue"), ("Velveteen Plush", "smooth, soft and warm")],
        where="Great on the couch for movie nights, in the car for road trips or on the bed where the dog sleeps anyway.",
        ideal=["Living rooms", "Bedrooms", "Kids rooms", "Dorm rooms", "Farmhouse homes", "Dog lovers' homes"],
        gift="The perfect gift for a dog mom, dog dad or new puppy owner. Lovely for birthdays, Christmas and Mother's Day.",
        closer="Cozy, cheerful and full of puppy love.",
        tags=["dog blanket", "dog lover gift", "dog mom gift", "velveteen blanket", "puppy blanket", "daisy blanket", "dog throw blanket", "cute blanket", "cozy throw", "plush blanket", "pet lover gift", "floral blanket", "new puppy gift"],
    ),
}


def desc(it):
    e, head, mood = it["mood"]
    love = "\n".join(f"• {a}: {b}" for a, b in it["love"])
    ideal = "\n".join(f"• {x}" for x in it["ideal"])
    return f"""{it['opener']}

{e} {head}
{mood}

✨ WHY YOU'LL LOVE IT
{love}

{e} PERFECT FOR YOUR SPACE
{it['where']}
Ideal for:
{ideal}

🎁 A THOUGHTFUL GIFT IDEA
{it['gift']}

{SIZES}

💖 MAKE IT YOURS
{it['closer']}

{GOOD}

{THANKS}"""


def check(slug, it):
    t = it["title"]
    assert len(t) <= 140, (slug, len(t))
    assert ":" not in t, slug
    words = [w.lower() for w in re.findall(r"[A-Za-z']+", t)]
    stop = {"and", "with", "for", "a", "the", "of", "in"}
    dup = {w for w in words if w not in stop and words.count(w) > 1}
    assert not dup, (slug, dup)
    tags = it["tags"]
    assert len(tags) == 13 and len(set(tags)) == 13, (slug, len(tags))
    assert all(len(x) <= 20 for x in tags), (slug, [x for x in tags if len(x) > 20])


out = {}
for slug, it in ITEMS.items():
    check(slug, it)
    out[slug] = {"kind": "blanket", "title": it["title"], "desc": desc(it), "tags": it["tags"]}
json.dump(out, open(os.path.join(REPO, "listings", "blankets.json"), "w"), ensure_ascii=False, indent=1)
print("ok", len(out), [len(v["title"]) for v in out.values()])

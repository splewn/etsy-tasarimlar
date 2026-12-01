"""Copy for the 2 Dec 2026 batch: 6 canvases, 6 pillows, 6 blankets -> listings/batch4.json"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
from copy_v3 import CANVAS_SIZES, CANVAS_GOOD, PILLOW_SIZES, PILLOW_GOOD, THANKS

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SMALL = {"and", "with", "for", "a", "the", "of", "in", "on", "to", "at", "by", "an"}

BLANKET_SIZES = """📏 AVAILABLE SIZES
• 30 × 40 inches (76 × 102 cm), a lap or baby size throw
• 50 × 60 inches (127 × 152 cm), the classic sofa throw
• 60 × 80 inches (152 × 203 cm), big enough to share or to cover a bed
Pick your size from the menu before adding to cart. The size guide photo shows all three side by side."""

BLANKET_GOOD = """🧺 GOOD TO KNOW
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

# slug, kind, title, opener, (emoji, heading, mood), love, where, ideal, gift, closer, tags
ITEMS = [
    ("horse-golden-meadow", "canvas",
     "Chestnut Horse Galloping in a Golden Meadow Canvas Wall Art, Equestrian Oil Painting, Gift for Riders",
     "A chestnut horse with a flowing mane gallops through tall golden grass and wildflowers as the sun goes down.",
     ("🐎", "FREE AND WILD AT GOLDEN HOUR", "Warm backlight on a shining coat, soft hills and a glowing summer sky. Full of energy, freedom and grace."),
     [("Galloping Horse", "a powerful, graceful focal point"), ("Golden Meadow", "tall grass and little wildflowers"), ("Sunset Glow", "warm amber and peach light"), ("Oil Brushwork", "rich, textured strokes")],
     "Striking above a sofa, bed, desk or fireplace, in a farmhouse, office or teen room.",
     ["Living rooms", "Farmhouse homes", "Home offices", "Teen and girls rooms", "Ranch decor", "Western decor"],
     "A gift horse lovers will treasure. Perfect for riders, barn friends, birthdays, Christmas and graduations.",
     "Bring the spirit of the open meadow home.",
     ["horse wall art", "equestrian art", "horse lover gift", "horse painting", "horse canvas print", "western wall art",
      "farmhouse wall art", "country wall decor", "ranch decor", "oil painting print", "living room art", "gift for rider", "sunset landscape"]),
    ("cherry-blossom-river", "canvas",
     "Cherry Blossom Tree over a River Canvas Wall Art, Spring Japanese Landscape Oil Painting, Bedroom Decor",
     "A blooming pink cherry tree arches over a calm river and a little wooden bridge as petals drift on the morning mist.",
     ("🌸", "A QUIET SPRING MORNING", "Soft pinks, gentle blues and misty light. Peaceful and dreamy, like a breath of fresh spring air."),
     [("Cherry Blossoms", "clouds of soft pink petals"), ("Wooden Bridge", "a charming little focal point"), ("Calm River", "gentle reflections"), ("Misty Light", "soft and serene")],
     "Lovely above the bed, in a living room, reading corner, office or meditation space.",
     ["Bedrooms", "Living rooms", "Zen and calm spaces", "Home offices", "Spring decor", "Japandi homes"],
     "A thoughtful gift for nature lovers and anyone who adores spring. Sweet for Mother's Day, birthdays and housewarmings.",
     "Let spring bloom on your wall all year.",
     ["cherry blossom art", "japanese wall art", "spring wall art", "pink tree painting", "sakura canvas print", "landscape canvas",
      "bedroom wall art", "zen wall decor", "river painting", "oil painting print", "japandi decor", "pink wall art", "nature canvas"]),
    ("snowy-bookshop-dusk", "canvas",
     "Snowy Village Bookshop at Dusk Canvas Wall Art, Cozy Winter Oil Painting, Book Lover Gift for Reading Nook",
     "A little bookshop glows on a snowy street at blue dusk, its window stacked with books and warm golden light.",
     ("📚", "THE COZIEST PLACE IN TOWN", "Soft falling snow, a glowing lantern and shelves full of stories. It feels like stepping in from the cold with a good book."),
     [("Glowing Window", "warm light and stacks of books"), ("Snowy Street", "fresh snow and a vintage bicycle"), ("Blue Dusk", "a calm winter evening sky"), ("Oil Brushwork", "rich, cozy texture")],
     "Perfect in a reading nook, library, home office, living room or classroom.",
     ["Reading nooks", "Home libraries", "Home offices", "Living rooms", "Bookish decor", "Winter decor"],
     "A heartwarming gift for readers, librarians, teachers and writers. Great for Christmas, birthdays and retirements.",
     "For everyone who believes a good book makes any winter cozy.",
     ["bookish wall art", "book lover gift", "bookshop painting", "reading nook decor", "winter wall art", "library wall art",
      "cozy winter art", "snowy village art", "gift for teacher", "oil painting print", "librarian gift", "christmas wall art", "bookworm gift"]),
    ("lavender-field-farmhouse", "canvas",
     "Lavender Field and Stone Farmhouse Canvas Wall Art, Provence Landscape Oil Painting, French Country Decor",
     "Rows of purple lavender lead to an old stone farmhouse and a tall cypress under the golden Provence sun.",
     ("💜", "A SUMMER AFTERNOON IN PROVENCE", "Soft purples, warm stone and a clear blue sky. Calm, sunny and full of French countryside charm."),
     [("Lavender Rows", "rich purple lines that lead the eye"), ("Stone Farmhouse", "rustic French charm"), ("Cypress Tree", "a classic Provence touch"), ("Golden Light", "warm late afternoon glow")],
     "Beautiful in a living room, bedroom, kitchen, dining room or hallway.",
     ["French country homes", "Living rooms", "Bedrooms", "Kitchens", "Dining rooms", "Cottage decor"],
     "A lovely gift for travelers, gardeners and Francophiles. Great for housewarmings, Mother's Day and birthdays.",
     "A little French sunshine for every day.",
     ["lavender wall art", "provence painting", "french country art", "lavender field art", "landscape canvas", "farmhouse painting",
      "purple wall art", "france wall decor", "cottage wall art", "oil painting print", "living room art", "travel wall art", "summer landscape"]),
    ("oranges-copper-still-life", "canvas",
     "Oranges and Copper Pot Still Life Canvas Wall Art, Vintage Kitchen Oil Painting, Rustic Dining Room Decor",
     "Fresh oranges, a cut half and glossy leaves rest beside a hammered copper pot on a rustic table, painted in warm old master light.",
     ("🍊", "A WARM VINTAGE KITCHEN", "Glowing orange, burnished copper and soft linen against a deep, cozy background. Classic and inviting."),
     [("Fresh Oranges", "juicy, glowing citrus"), ("Copper Pot", "a warm, rustic shine"), ("Linen Cloth", "soft, creamy folds"), ("Old Master Light", "rich and dramatic")],
     "Perfect above a kitchen counter, sideboard, breakfast nook or in a dining room.",
     ["Kitchens", "Dining rooms", "Breakfast nooks", "Farmhouse homes", "Traditional decor", "Gallery walls"],
     "A cheerful gift for cooks, foodies and new homeowners. Lovely for housewarmings, birthdays and Christmas.",
     "Brighten every meal with a splash of citrus.",
     ["kitchen wall art", "still life painting", "orange wall art", "vintage kitchen art", "copper pot art", "fruit painting",
      "dining room art", "citrus decor", "rustic kitchen decor", "oil painting print", "housewarming gift", "moody still life", "farmhouse kitchen"]),
    ("english-cottage-garden", "canvas",
     "English Cottage Garden Canvas Wall Art, Thatched Roof and Hollyhocks Oil Painting, Country Living Room Decor",
     "A thatched cottage peeks out from a summer garden of pink hollyhocks, foxgloves and roses along a winding stone path.",
     ("🏡", "A STORYBOOK SUMMER GARDEN", "Pinks, purples and fresh greens under warm sunshine. Sweet, nostalgic and full of English countryside charm."),
     [("Thatched Cottage", "storybook charm"), ("Hollyhocks and Roses", "tall blooms in soft pinks"), ("Stone Path", "invites you into the scene"), ("Sunny Brushwork", "bright and textured")],
     "Lovely above a sofa, bed or console, in a hallway, kitchen or sunroom.",
     ["Cottage homes", "Living rooms", "Bedrooms", "Hallways", "Sunrooms", "Spring and summer decor"],
     "A charming gift for gardeners, grandmothers and anyone who loves the English countryside. Great for Mother's Day and birthdays.",
     "Step into a garden that blooms all year long.",
     ["cottage garden art", "english cottage", "garden painting", "hollyhock art", "cottagecore wall art", "flower garden art",
      "country wall decor", "spring wall art", "gift for gardener", "oil painting print", "living room art", "storybook art", "grandma gift"]),
    ("book-stack-peonies", "pillow",
     "Stack of Books and Peonies Throw Pillow, Bookish Reading Nook Cushion, Book Lover Gift for Her",
     "A stack of old books, a little teacup and lush pink peonies, painted on a soft cushion for every reader.",
     ("📚", "MADE FOR SLOW READING DAYS", "Soft cream, dusty pink and sage tones. Cozy, sweet and perfect for curling up with a good story."),
     [("Vintage Books", "a cozy stack with a teacup"), ("Pink Peonies", "lush, romantic blooms"), ("Soft Palette", "cream, blush and sage"), ("Same Art Both Sides", "looks lovely from any angle")],
     "Perfect for a reading chair, window seat, bed or library sofa.",
     ["Reading nooks", "Bedrooms", "Home libraries", "Living rooms", "Dorm rooms", "Bookish decor"],
     "A sweet gift for readers, book club friends, teachers and librarians. Great for birthdays and Christmas.",
     "Just one more chapter, then a cozy nap.",
     ["book pillow", "book lover gift", "bookish decor", "reading nook pillow", "peony pillow", "gift for reader",
      "librarian gift", "floral throw pillow", "teacher gift", "cushion cover", "cozy home decor", "gift for her", "bookworm gift"]),
    ("sleeping-cat-quilt", "pillow",
     "Sleeping Ginger Cat Throw Pillow, Painted Tabby on a Patchwork Quilt Cushion, Kitty Lover Gift for Her",
     "A sweet ginger tabby curled up asleep on a cozy patchwork quilt, painted on a soft cushion.",
     ("🐈", "NAP TIME, ALL THE TIME", "Warm orange fur, soft sage and quilt colors. Peaceful, cozy and full of feline charm."),
     [("Sleeping Cat", "a sweet curled up tabby"), ("Patchwork Quilt", "homey, nostalgic detail"), ("Soft Palette", "ginger, sage and cream"), ("Same Art Both Sides", "looks lovely from any angle")],
     "Perfect on the sofa, bed, reading chair or the cat's favorite window seat.",
     ["Living rooms", "Bedrooms", "Reading nooks", "Farmhouse homes", "Cottagecore decor", "Cat lovers' homes"],
     "The purr-fect gift for a cat mom, cat dad or new kitten owner. Lovely for birthdays, Christmas and Mother's Day.",
     "Cozy enough for a cat nap.",
     ["cat pillow", "cat lover gift", "ginger cat decor", "cat mom gift", "tabby cat art", "cozy throw pillow",
      "cat lady gift", "cottagecore pillow", "cushion cover", "pet lover gift", "quilt pillow", "gift for her", "sofa pillow"]),
    ("hen-chicks-farmhouse", "pillow",
     "Hen and Chicks Throw Pillow, Painted Chicken Farmhouse Cushion, Country Kitchen Decor, Backyard Flock Gift",
     "A proud brown hen and her three fluffy chicks among daisies and clover, painted on a soft cushion.",
     ("🐔", "LIFE ON THE LITTLE FARM", "Warm browns, sunny yellows and fresh greens on cream. Cheerful, homey and full of country charm."),
     [("Mama Hen", "proud and full of character"), ("Fluffy Chicks", "three sweet little peeps"), ("Daisies and Clover", "a fresh meadow touch"), ("Same Art Both Sides", "looks lovely from any angle")],
     "Perfect on a farmhouse sofa, kitchen bench, porch swing or breakfast nook chair.",
     ["Farmhouse homes", "Kitchens", "Porches", "Living rooms", "Country decor", "Spring decor"],
     "A fun gift for chicken keepers, farm families and grandmas. Great for birthdays, Mother's Day and housewarmings.",
     "Home is where the hens are.",
     ["chicken pillow", "chicken lover gift", "farmhouse pillow", "hen decor", "country decor", "farm animal pillow",
      "kitchen decor", "spring pillow", "cushion cover", "grandma gift", "porch decor", "rustic pillow", "backyard chickens"]),
    ("cardinal-pair-berries", "pillow",
     "Cardinal Pair on a Snowy Branch Throw Pillow, Red Bird Winter Cushion, Memorial Gift, Cozy Cabin Decor",
     "Two red cardinals snuggle together on a snowy branch with winter berries and pine sprigs, painted on a soft cushion.",
     ("❤️", "TWO HEARTS IN THE SNOW", "Bright cardinal red, pine green and soft blue grey. Cozy, wintry and full of meaning."),
     [("Cardinal Pair", "a sweet symbol of love and remembrance"), ("Winter Berries", "little pops of red"), ("Snowy Pine", "fresh winter greens"), ("Same Art Both Sides", "looks lovely from any angle")],
     "Lovely on a sofa, armchair, bed or cabin window seat all winter long.",
     ["Living rooms", "Cabins", "Bedrooms", "Farmhouse homes", "Winter decor", "Holiday decor"],
     "A meaningful gift for bird lovers and a gentle memorial gift for someone remembering a loved one. Thoughtful for Christmas and birthdays.",
     "When cardinals appear, loved ones are near.",
     ["cardinal pillow", "red bird decor", "memorial gift", "winter pillow", "bird lover gift", "cardinal decor",
      "cabin decor", "christmas pillow", "sympathy gift", "cushion cover", "farmhouse pillow", "snowy branch", "cozy home decor"]),
    ("frog-mushroom-cottagecore", "pillow",
     "Frog on a Toadstool Throw Pillow, Cottagecore Mushroom Cushion, Cute Woodland Room Decor, Nature Lover Gift",
     "A cute little green frog sits on a red toadstool among ferns, clover and tiny wildflowers, painted on a soft cushion.",
     ("🐸", "A LITTLE WOODLAND FRIEND", "Fresh greens, toadstool red and warm cream. Whimsical, sweet and perfectly cottagecore."),
     [("Cute Frog", "a happy little character"), ("Red Toadstool", "a classic fairytale touch"), ("Ferns and Clover", "lush woodland details"), ("Same Art Both Sides", "looks lovely from any angle")],
     "Perfect on a bed, reading chair, dorm sofa or kids room.",
     ["Bedrooms", "Dorm rooms", "Kids rooms", "Cottagecore decor", "Goblincore decor", "Living rooms"],
     "A fun gift for frog lovers, nature kids and cottagecore fans. Great for birthdays and Christmas.",
     "Hop into something cozy.",
     ["frog pillow", "frog lover gift", "cottagecore pillow", "mushroom pillow", "goblincore decor", "cute frog decor",
      "woodland pillow", "toadstool art", "cushion cover", "dorm decor", "kids room pillow", "nature lover gift", "whimsical decor"]),
    ("sunflower-bee", "pillow",
     "Sunflower and Honeybee Throw Pillow, Painted Summer Cushion, Farmhouse Porch Decor, Cheerful Gift for Mom",
     "A big bright sunflower and a friendly honeybee on a soft sky blue background, painted on a cushion.",
     ("🌻", "A LITTLE SUNSHINE EVERY DAY", "Golden yellow petals, fresh green leaves and soft sky blue. Happy, bright and full of summer."),
     [("Big Sunflower", "a cheerful burst of yellow"), ("Honeybee", "a sweet little visitor"), ("Sky Blue", "fresh and calming"), ("Same Art Both Sides", "looks lovely from any angle")],
     "Perfect on a porch swing, sofa, kitchen bench or sunroom chair.",
     ["Porches", "Living rooms", "Sunrooms", "Kitchens", "Farmhouse homes", "Summer decor"],
     "A bright gift for moms, gardeners and anyone who needs a smile. Lovely for Mother's Day, birthdays and get well wishes.",
     "Be the sunflower, bloom where you are.",
     ["sunflower pillow", "bee pillow", "sunflower decor", "farmhouse pillow", "porch decor", "summer pillow",
      "gift for mom", "honey bee decor", "cushion cover", "yellow pillow", "garden lover gift", "kitchen decor", "cheerful gift"]),
]

BLANKETS = {
    "frogs-mushrooms": dict(
        title="Frog Blanket with Mushrooms, Velveteen Plush Throw, Cottagecore Goblincore Sofa Decor, Cute Gift for Nature Lovers",
        opener="Happy little frogs hop, sit and shelter under leaves among red toadstools and ferns on this soft velveteen throw.",
        mood=("🐸", "A WHIMSICAL WOODLAND POND", "Frog green, moss, toadstool red and mustard on warm cream. Playful, cozy and full of storybook charm."),
        love=[("Cute Frogs", "each with its own little pose"), ("Toadstools", "red caps and tiny mushrooms"), ("Ferns and Clover", "lush woodland details"), ("Velveteen Plush", "smooth, soft and warm")],
        where="Throw it over a sofa, a bed, a dorm chair or keep it for movie nights.",
        ideal=["Bedrooms", "Dorm rooms", "Living rooms", "Kids rooms", "Cottagecore decor", "Goblincore decor"],
        gift="A fun gift for frog lovers, teens and nature fans. Great for birthdays, Christmas and graduations.",
        closer="Hop into something cozy.",
        tags=["frog blanket", "frog lover gift", "cottagecore blanket", "goblincore decor", "velveteen blanket", "mushroom blanket", "cute blanket", "frog throw blanket", "woodland decor", "plush throw", "dorm blanket", "gift for teen", "whimsical decor"]),
    "sunflowers-bees": dict(
        title="Sunflower Blanket with Honeybees, Velveteen Plush Throw, Farmhouse Sofa Decor, Cheerful Gift for Mom",
        opener="Bright sunflowers and friendly honeybees bloom across this soft velveteen throw.",
        mood=("🌻", "SUNSHINE YOU CAN CUDDLE", "Golden yellow, honey, leaf green and warm brown on cream. Happy, bright and cozy at the same time."),
        love=[("Sunflowers", "full blooms, buds and leaves"), ("Honeybees", "sweet little garden visitors"), ("Warm Palette", "yellow, honey and green"), ("Velveteen Plush", "smooth, soft and warm")],
        where="Perfect on a farmhouse sofa, porch swing, bed or reading chair.",
        ideal=["Living rooms", "Farmhouse homes", "Bedrooms", "Porches", "Kids rooms", "Summer decor"],
        gift="A bright gift for moms, grandmas and gardeners. Lovely for Mother's Day, birthdays and get well wishes.",
        closer="Wrap yourself in a little sunshine.",
        tags=["sunflower blanket", "bee blanket", "sunflower gift", "velveteen blanket", "farmhouse blanket", "floral blanket", "gift for mom", "yellow throw", "cozy throw", "plush blanket", "honey bee decor", "summer blanket", "grandma gift"]),
    "books-tea-flowers": dict(
        title="Book Lover Blanket with Tea and Flowers, Velveteen Plush Throw, Bookish Reading Nook Decor, Gift for Reader",
        opener="Little stacks of vintage books, teacups, candles and roses on a soft velveteen throw made for reading days.",
        mood=("📚", "CURL UP WITH A GOOD STORY", "Dusty rose, sage, navy and ochre on warm cream. Cozy, nostalgic and perfect for bookworms."),
        love=[("Vintage Books", "cozy little stacks"), ("Teacups and Candles", "for slow reading nights"), ("Roses and Peonies", "soft romantic blooms"), ("Velveteen Plush", "smooth, soft and warm")],
        where="Keep it in the reading chair, on the bed or by the bookshelf.",
        ideal=["Reading nooks", "Bedrooms", "Home libraries", "Living rooms", "Dorm rooms", "Bookish decor"],
        gift="A sweet gift for readers, book club friends, teachers and librarians. Great for birthdays and Christmas.",
        closer="Just one more chapter.",
        tags=["book blanket", "book lover gift", "bookish gift", "velveteen blanket", "reading blanket", "gift for reader", "librarian gift", "teacher gift", "cozy throw", "plush blanket", "bookworm gift", "floral blanket", "reading nook decor"]),
    "horses-wildflowers": dict(
        title="Horse Blanket with Wildflowers, Velveteen Plush Throw, Equestrian Farmhouse Decor, Gift for Riders and Teens",
        opener="Graceful horses graze, stand and trot among little wildflowers on this soft velveteen throw.",
        mood=("🐎", "A MEADOW FULL OF HORSES", "Chestnut, bay, dapple grey and palomino coats with sage, dusty blue and ochre on cream. Calm, country and elegant."),
        love=[("Painted Horses", "four coat colors, many poses"), ("Wildflowers", "soft grasses and little blooms"), ("Country Palette", "chestnut, sage and dusty blue"), ("Velveteen Plush", "smooth, soft and warm")],
        where="Perfect on the sofa, the bed, in a teen room or the tack room lounge.",
        ideal=["Living rooms", "Bedrooms", "Teen and girls rooms", "Farmhouse homes", "Ranch decor", "Cabins"],
        gift="A gift every horse girl and rider will love. Great for birthdays, Christmas and show season.",
        closer="Cozy up with your favorite herd.",
        tags=["horse blanket", "horse lover gift", "equestrian gift", "velveteen blanket", "horse girl gift", "farmhouse blanket", "western blanket", "gift for rider", "cozy throw", "plush blanket", "floral blanket", "ranch decor", "gift for teen"]),
    "cardinals-winter-berries": dict(
        title="Cardinal Blanket with Winter Berries, Velveteen Plush Throw, Snowy Pine Cabin Decor, Red Bird Memorial Gift",
        opener="Red cardinals perch on snowy pine sprigs and berry branches on this soft velveteen throw.",
        mood=("❄️", "A COZY WINTER WINDOW", "Cardinal red, pine green and warm brown on soft ivory. Peaceful, wintry and full of meaning."),
        love=[("Red Cardinals", "a symbol of love and remembrance"), ("Snowy Pine", "fresh winter greens"), ("Winter Berries", "little pops of red"), ("Velveteen Plush", "smooth, soft and warm")],
        where="Wrap up on the sofa, drape it over a cabin chair or keep it at the foot of the bed.",
        ideal=["Living rooms", "Cabins", "Bedrooms", "Farmhouse homes", "Winter decor", "Holiday decor"],
        gift="A comforting memorial gift and a lovely present for bird watchers and grandparents. Thoughtful for Christmas and birthdays.",
        closer="When cardinals appear, loved ones are near.",
        tags=["cardinal blanket", "red bird blanket", "memorial gift", "velveteen blanket", "winter blanket", "bird lover gift", "cabin decor", "christmas blanket", "sympathy gift", "cozy throw", "plush blanket", "grandma gift", "farmhouse blanket"]),
    "hearts-roses-pink": dict(
        title="Pink Hearts and Roses Blanket, Romantic Velveteen Plush Throw, Valentines Gift for Her, Girly Bedroom Decor",
        opener="Painted red and blush hearts, little roses and sweet love letters on a soft velveteen throw.",
        mood=("💗", "WRAPPED IN LOVE", "Blush pink, red, rose and cream with soft sage leaves. Sweet, romantic and cozy."),
        love=[("Painted Hearts", "red and blush, full of love"), ("Roses", "blooms, buds and leaves"), ("Love Letters", "a sweet vintage touch"), ("Velveteen Plush", "smooth, soft and warm")],
        where="Perfect on the bed, a reading chair, a dorm sofa or a girly bedroom.",
        ideal=["Bedrooms", "Dorm rooms", "Girls rooms", "Living rooms", "Romantic decor", "Coquette decor"],
        gift="A cozy gift for your wife, girlfriend, daughter or best friend. Perfect for Valentine's Day, Galentine's and birthdays.",
        closer="A hug you can keep on the sofa.",
        tags=["heart blanket", "valentines gift", "pink blanket", "velveteen blanket", "gift for her", "romantic gift", "coquette decor", "rose blanket", "girly room decor", "plush throw", "gift for wife", "gift for girlfriend", "cozy throw"]),
}


def check(slug, title, tags, problems):
    ws = [w.lower() for w in re.findall(r"[A-Za-z']+", title)]
    dup = sorted({w for w in ws if ws.count(w) > 1 and w not in SMALL})
    if len(title) > 140 or ":" in title or dup:
        problems.append(("title", slug, len(title), dup))
    bad = [t for t in tags if len(t) > 20]
    if len(tags) != 13 or bad or len(set(tags)) != 13:
        problems.append(("tags", slug, len(tags), bad))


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
    json.dump(out, open(f"{REPO}/listings/batch4.json", "w"), ensure_ascii=False, indent=1)
    print(len(out), "items", [len(v["title"]) for v in out.values()])
    for p in problems:
        print("PROBLEM", p)

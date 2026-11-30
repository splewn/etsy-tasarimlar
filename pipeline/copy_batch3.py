"""Copy for the 30 Nov 2026 batch (6 canvases, 6 pillows). Same v3 layout.

Writes listings/batch3.json {slug: {kind, title, desc, tags}} and checks:
title <=140, no colon, no repeated words; exactly 13 tags, each <=20 chars, no duplicates.
"""
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(__file__))
from copy_v3 import CANVAS_SIZES, CANVAS_GOOD, PILLOW_SIZES, PILLOW_GOOD, THANKS

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# slug, kind, title, opener, (emoji, heading, mood), love, where, ideal, gift, closer, tags
ITEMS = [
    ("highland-cow-snowy-meadow", "canvas",
     "Highland Cow in a Snowy Meadow Canvas Wall Art, Winter Sunset Oil Painting, Rustic Farmhouse Living Room Decor",
     "A shaggy highland cow stands in a snowy meadow as the winter sun sets behind frosted pines, ready to hang on your wall.",
     ("🐂", "GOLDEN LIGHT ON A SNOWY DAY", "Ginger fur glowing in the sunset, soft falling snow and a peach and lavender sky. Cozy, calm and full of country charm."),
     [("Highland Cow", "a lovable, shaggy focal point"), ("Sunset Glow", "warm amber light on fresh snow"), ("Frosted Pines", "deep greens dusted in white"), ("Impasto Texture", "thick brushstrokes you can almost feel")],
     "Lovely above a sofa or fireplace, in a farmhouse kitchen, cabin, entryway or kids room.",
     ["Farmhouse homes", "Living rooms", "Cabins and lodges", "Kitchens", "Kids rooms", "Winter decor"],
     "A cheerful gift for cow lovers, farm families and anyone who loves the countryside. Great for Christmas, housewarmings and birthdays.",
     "A little bit of countryside warmth for every season.",
     ["highland cow art", "cow canvas print", "farmhouse wall art", "winter landscape", "highland cow decor", "rustic wall decor",
      "cow lover gift", "snowy painting", "cabin wall art", "oil painting print", "country decor", "living room art", "farm animal art"]),
    ("lemons-blue-white-pitcher", "canvas",
     "Lemons and Blue White Pitcher Canvas Wall Art, Mediterranean Still Life Oil Painting, Kitchen Dining Room Decor",
     "Fresh lemons in a blue and white bowl beside a painted pitcher and a sunny window over the sea, a bright Mediterranean still life.",
     ("🍋", "A SUNNY MEDITERRANEAN MORNING", "Juicy yellows, cobalt blue porcelain and soft coastal light. It feels like breakfast in a seaside village."),
     [("Fresh Lemons", "bright, cheerful citrus"), ("Blue and White Pottery", "classic chinoiserie charm"), ("Sea View", "a window to the coast"), ("Palette Knife Texture", "rich, sculpted paint")],
     "Perfect in a kitchen, dining room, breakfast nook or above a sideboard.",
     ["Kitchens", "Dining rooms", "Breakfast nooks", "Coastal homes", "European farmhouse decor", "Cafes"],
     "A fresh gift for cooks, travel lovers and new homeowners. Lovely for housewarmings, Mother's Day and birthdays.",
     "Bring a little Mediterranean sunshine home.",
     ["lemon wall art", "kitchen wall art", "still life painting", "lemon canvas print", "blue white pottery", "mediterranean art",
      "citrus decor", "dining room art", "italian kitchen art", "oil painting print", "coastal kitchen", "housewarming gift", "amalfi wall art"]),
    ("wildflower-meadow-oak-path", "canvas",
     "Wildflower Meadow Path at Sunset Canvas Wall Art, Poppy Field Oil Painting, Countryside Living Room Decor",
     "A winding path runs through poppies, daisies and cornflowers toward an old oak on a sunset hill, a warm and peaceful countryside view.",
     ("🌾", "A WALK THROUGH THE MEADOW", "Golden grasses, red poppies and a glowing evening sky. It invites you to slow down and breathe."),
     [("Red Poppies", "bold pops of color"), ("Winding Path", "draws the eye into the scene"), ("Old Oak Tree", "a calm, steady focal point"), ("Golden Hour", "warm, soft light everywhere")],
     "Beautiful above a sofa, bed or console, in a hallway or home office.",
     ["Living rooms", "Bedrooms", "Home offices", "Cottage homes", "Hallways", "Spring and summer decor"],
     "A peaceful gift for nature lovers, gardeners and anyone who misses the countryside. Great for housewarmings, retirements and birthdays.",
     "Every day can feel like a walk in the sun.",
     ["wildflower painting", "poppy wall art", "landscape canvas", "meadow wall art", "countryside art", "oak tree painting",
      "sunset wall art", "cottage wall decor", "nature canvas print", "oil painting print", "living room art", "spring wall art", "farmhouse landscape"]),
    ("sailboat-sunset-lighthouse", "canvas",
     "Sailboat at Sunset Canvas Wall Art, Coastal Seascape Oil Painting with Lighthouse, Beach House Decor",
     "A classic sailboat glides across a glowing turquoise sea at sunset, with a little white lighthouse on the rocky shore.",
     ("⛵", "SAILING INTO THE GOLDEN HOUR", "Peach and lavender skies, sparkling waves and white sails in the wind. Calm, fresh and full of summer memories."),
     [("Sailboat", "timeless nautical charm"), ("Turquoise Sea", "sparkling, textured waves"), ("Lighthouse", "a sweet coastal detail"), ("Sunset Sky", "soft peach, pink and lavender")],
     "Perfect in a living room, bedroom, bathroom, office or lake house.",
     ["Beach houses", "Coastal homes", "Lake houses", "Living rooms", "Bathrooms", "Home offices"],
     "A lovely gift for sailors, ocean lovers and dads. Great for Father's Day, retirements, birthdays and housewarmings.",
     "Let the sea breeze into your home.",
     ["sailboat wall art", "coastal wall art", "seascape painting", "nautical decor", "beach house decor", "ocean canvas print",
      "lighthouse art", "sunset seascape", "sailing gift", "oil painting print", "lake house decor", "bathroom wall art", "gift for dad"]),
    ("couple-red-umbrella-rain", "canvas",
     "Couple Under a Red Umbrella in the Rain Canvas Wall Art, Romantic City Street Oil Painting, Anniversary Gift",
     "A couple strolls together under one red umbrella on a rainy cobblestone street, warm lamps glowing on the wet stones.",
     ("☔", "A RAINY EVENING TOGETHER", "Golden street lights, cozy cafe windows and soft rain. A romantic moment that feels like a scene from an old movie."),
     [("Red Umbrella", "a bold, romantic focal point"), ("Glowing Lamps", "warm reflections on wet stones"), ("Cafe Street", "flowers and cozy windows"), ("Palette Knife Style", "rich, textured brushwork")],
     "Beautiful above the bed, in a living room, hallway or dining room.",
     ["Bedrooms", "Living rooms", "Dining rooms", "Hallways", "Romantic decor", "Apartments"],
     "A heartfelt gift for your wife, husband or partner. Perfect for anniversaries, Valentine's Day, weddings and engagements.",
     "Love makes every rainy day beautiful.",
     ["romantic wall art", "couple painting", "rainy street art", "red umbrella art", "anniversary gift", "valentines gift",
      "city street painting", "bedroom wall art", "gift for wife", "oil painting print", "love wall decor", "wedding gift", "rain wall art"]),
    ("dark-moody-peony-still-life", "canvas",
     "Dark Moody Peony Still Life Canvas Wall Art, Vintage Dutch Floral Oil Painting, Elegant Dining Room Decor",
     "A lush bouquet of blush and deep red peonies, roses and ranunculus in a bronze vase, painted in the moody style of old Dutch masters.",
     ("🌹", "DARK ROMANCE IN FULL BLOOM", "Velvety reds, soft pinks and creamy whites glow against a deep, shadowy background. Elegant, dramatic and timeless."),
     [("Peonies and Roses", "full, romantic blooms"), ("Bronze Vase", "an antique, classic touch"), ("Moody Background", "deep, rich and dramatic"), ("Old Master Style", "museum inspired elegance")],
     "Stunning in a dining room, bedroom, library, hallway or above a mantel.",
     ["Dining rooms", "Bedrooms", "Libraries", "Moody decor", "Traditional homes", "Gallery walls"],
     "An elegant gift for flower lovers, moms and art lovers. Lovely for Mother's Day, birthdays, anniversaries and housewarmings.",
     "A bouquet that never fades.",
     ["moody floral art", "peony wall art", "dark floral print", "still life painting", "dutch flower art", "vintage floral",
      "dark academia decor", "dining room art", "flower canvas print", "oil painting print", "moody wall decor", "gift for mom", "romantic flowers"]),
    # pillows
    ("bunny-spring-blossom-wreath", "pillow",
     "Bunny in a Spring Blossom Wreath Throw Pillow, Hand Painted Rabbit Cushion, Easter Nursery Decor Gift",
     "A fluffy little bunny sits inside a wreath of pink blossoms, daisies and forget-me-nots, painted on a soft throw pillow.",
     ("🐰", "HELLO, SPRING", "Soft pinks, gentle blues and a sweet little rabbit bring a fresh, happy feeling to any room."),
     [("Little Bunny", "soft, fluffy and sweet"), ("Blossom Wreath", "pink and white spring flowers"), ("Painted Look", "delicate brushwork details"), ("Gentle Colors", "pastel and calm")],
     "Lovely on a sofa, bed, nursery chair or window seat.",
     ["Nurseries", "Kids rooms", "Living rooms", "Bedrooms", "Easter decor", "Spring decor"],
     "A sweet gift for new parents, bunny lovers and little ones. Perfect for Easter, baby showers and birthdays.",
     "A soft little hello from spring.",
     ["bunny pillow", "easter pillow", "rabbit throw pillow", "spring pillow", "nursery pillow", "floral wreath pillow",
      "easter decor", "bunny lover gift", "spring home decor", "baby shower gift", "painted pillow", "cottage pillow", "kids room decor"]),
    ("hummingbird-trumpet-vine", "pillow",
     "Hummingbird and Trumpet Vine Flowers Throw Pillow, Painted Bird Cushion, Garden Living Room Decor Gift",
     "A ruby throated hummingbird hovers beside coral trumpet vine flowers, painted on a soft and cozy throw pillow.",
     ("🐦", "A LITTLE GARDEN VISITOR", "Shimmering feathers and warm coral blooms bring the joy of a summer garden to your sofa."),
     [("Hummingbird", "a tiny, shimmering jewel"), ("Trumpet Flowers", "warm coral blooms"), ("Painted Look", "fine, delicate details"), ("Fresh Colors", "coral, green and cream")],
     "Perfect on a sofa, armchair, porch bench or bed.",
     ["Living rooms", "Sunrooms", "Bedrooms", "Garden lovers homes", "Farmhouse decor", "Reading nooks"],
     "A charming gift for bird watchers, gardeners, moms and grandmas. Lovely for Mother's Day, birthdays and housewarmings.",
     "A little garden magic for every day.",
     ["hummingbird pillow", "bird throw pillow", "floral pillow", "garden pillow", "hummingbird gift", "bird lover gift",
      "painted pillow", "spring pillow", "summer decor", "gift for mom", "botanical pillow", "sunroom decor", "cottage pillow"]),
    ("lemon-branch-blossoms", "pillow",
     "Lemon Branch with Blossoms Throw Pillow, Painted Citrus Cushion, Mediterranean Kitchen Nook Decor",
     "Ripe lemons, white blossoms and glossy leaves on a sunny branch, painted on a soft throw pillow.",
     ("🍋", "A TOUCH OF SUNSHINE", "Bright yellows and fresh greens bring a cheerful, Mediterranean summer feeling to your home."),
     [("Fresh Lemons", "bright and cheerful"), ("White Blossoms", "delicate and fragrant looking"), ("Glossy Leaves", "rich, fresh greens"), ("Painted Look", "soft brushwork details")],
     "Lovely on a breakfast nook bench, sofa, patio chair or bed.",
     ["Kitchens and breakfast nooks", "Living rooms", "Sunrooms", "Coastal homes", "Summer decor", "Patios"],
     "A fresh gift for cooks, citrus lovers and new homeowners. Great for housewarmings, birthdays and Mother's Day.",
     "When life gives you lemons, make it cozy.",
     ["lemon pillow", "citrus throw pillow", "lemon decor", "summer pillow", "kitchen nook pillow", "botanical pillow",
      "mediterranean decor", "fruit pillow", "painted pillow", "sunroom decor", "housewarming gift", "yellow pillow", "spring pillow"]),
    ("woodland-mushrooms-ferns", "pillow",
     "Woodland Mushrooms and Ferns Throw Pillow, Cottagecore Forest Cushion, Cozy Cabin Living Room Decor",
     "Red capped and brown forest mushrooms grow among ferns, moss and wild strawberries, painted on a cozy throw pillow.",
     ("🍄", "A LITTLE FOREST WORLD", "Earthy browns, berry reds and fresh greens bring the magic of a woodland walk to your sofa."),
     [("Forest Mushrooms", "charming and whimsical"), ("Ferns and Moss", "lush woodland greens"), ("Wild Strawberries", "tiny pops of red"), ("Painted Look", "storybook detail")],
     "Perfect on a sofa, armchair, reading nook or cabin bed.",
     ["Cabins", "Living rooms", "Reading nooks", "Cottagecore homes", "Kids rooms", "Fall decor"],
     "A whimsical gift for nature lovers, foragers and cottagecore fans. Great for birthdays, housewarmings and the holidays.",
     "Bring a little woodland magic home.",
     ["mushroom pillow", "cottagecore pillow", "woodland pillow", "forest decor", "fern throw pillow", "mushroom decor",
      "cabin decor", "nature lover gift", "painted pillow", "cozy home decor", "fall pillow", "botanical pillow", "whimsical decor"]),
    ("bumblebee-wildflower-bouquet", "pillow",
     "Bumblebee and Wildflower Bouquet Throw Pillow, Painted Daisy Coneflower Cushion, Spring Living Room Decor",
     "A fuzzy bumblebee visits a little bouquet of daisies, coneflowers, buttercups and clover, painted on a soft throw pillow.",
     ("🐝", "BUZZING IN THE GARDEN", "Soft purples, sunny yellows and fresh greens bring a cheerful meadow feeling to any room."),
     [("Bumblebee", "a happy little garden friend"), ("Wildflowers", "daisies, coneflowers and clover"), ("Painted Look", "soft, detailed brushwork"), ("Fresh Colors", "purple, yellow and green")],
     "Lovely on a sofa, bed, porch swing or reading chair.",
     ["Living rooms", "Bedrooms", "Sunrooms", "Farmhouse homes", "Cottage decor", "Spring and summer decor"],
     "A sweet gift for gardeners, bee lovers, moms and grandmas. Perfect for Mother's Day, birthdays and housewarmings.",
     "Bee happy, every single day.",
     ["bee pillow", "bumblebee pillow", "wildflower pillow", "spring pillow", "daisy throw pillow", "floral pillow",
      "bee lover gift", "garden pillow", "painted pillow", "cottage decor", "gift for mom", "meadow pillow", "summer decor"]),
    ("golden-retriever-puppy-daisies", "pillow",
     "Golden Retriever Puppy with Daisies Throw Pillow, Painted Pet Cushion, Dog Lover Gift for Living Room",
     "A happy golden retriever puppy sits among white daisies and little yellow wildflowers, painted on a soft throw pillow.",
     ("🐶", "PURE PUPPY JOY", "A fluffy golden coat, a sweet smile and a bunch of daisies. It makes everyone smile."),
     [("Golden Puppy", "fluffy and full of joy"), ("White Daisies", "fresh and cheerful"), ("Painted Look", "soft, detailed fur"), ("Warm Colors", "golden, cream and green")],
     "Perfect on a sofa, bed, reading chair or in a kids room.",
     ["Living rooms", "Kids rooms", "Bedrooms", "Family homes", "Farmhouse decor", "Pet corners"],
     "A heartwarming gift for dog moms, dog dads and golden retriever lovers. Great for birthdays, Christmas and new puppy celebrations.",
     "Home is where the dog is.",
     ["golden retriever", "dog pillow", "puppy throw pillow", "dog lover gift", "dog mom gift", "daisy pillow",
      "retriever lover gift", "pet lover pillow", "painted pillow", "kids room decor", "dog decor", "cute pillow", "farmhouse pillow"]),
]

SMALL = {"and", "a", "in", "on", "with", "of", "the", "for", "to", "an", "at", "under"}


def build():
    out, problems = {}, []
    for (slug, kind, title, opener, (emo, head, mood), love, where, ideal, gift, closer, tags) in ITEMS:
        ws = [w.lower() for w in re.findall(r"[A-Za-z]+", title)]
        dup = sorted({w for w in ws if ws.count(w) > 1 and w not in SMALL})
        if len(title) > 140 or ":" in title or dup:
            problems.append(("title", slug, len(title), dup))
        bad = [t for t in tags if len(t) > 20]
        if len(tags) != 13 or bad or len(set(tags)) != 13:
            problems.append(("tags", slug, len(tags), bad))
        parts = [opener, "", f"{emo} {head}", mood, "", "✨ WHY YOU'LL LOVE IT"]
        parts += [f"• {a}: {b}" for a, b in love]
        parts += ["", f"{emo} PERFECT FOR YOUR SPACE", where, "Ideal for:"]
        parts += [f"• {x}" for x in ideal]
        parts += ["", "🎁 A THOUGHTFUL GIFT IDEA", gift, ""]
        parts += [CANVAS_SIZES if kind == "canvas" else PILLOW_SIZES, ""]
        parts += ["💖 MAKE IT YOURS", closer, ""]
        parts += [CANVAS_GOOD if kind == "canvas" else PILLOW_GOOD, "", THANKS]
        out[slug] = {"kind": kind, "title": title, "desc": "\n".join(parts), "tags": tags}
    return out, problems


if __name__ == "__main__":
    out, problems = build()
    json.dump(out, open(f"{REPO}/listings/batch3.json", "w"), ensure_ascii=False, indent=1)
    print(len(out), "items")
    for p in problems:
        print("PROBLEM", p)

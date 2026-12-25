"""Copy for batch20 (25 Dec 2026): 6 canvases, 6 pillows, 6 blankets -> listings/batch20.json
Theme: spring; cardinal daffodils, bay foal, sheltie, persian cat, baby skunk, blue jay; matching sets."""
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
    ("cardinal-birdhouse-daffodils", "canvas",
     "Cardinal on Birdhouse with Daffodils Canvas Wall Art, Spring Red Bird Oil Painting, Memorial Gift, Farmhouse Garden Decor",
     "A bright red cardinal perches on a weathered wooden birdhouse surrounded by cheerful yellow daffodils in soft spring light.",
     ("❤️", "GARDEN VISITOR", "Cardinal red, daffodil yellow and weathered wood. Cheerful, hopeful and warm."),
     [("Northern Cardinal", "a beloved symbol of hope"), ("Rustic Birdhouse", "weathered farmhouse charm"), ("Daffodils", "sunny spring blooms"), OIL],
     "Lovely above a sofa, bed, mantel or breakfast table.",
     ["Living rooms", "Bedrooms", "Entryways", "Kitchens", "Farmhouse homes", "Spring decor"],
     "Many believe a cardinal means a loved one is near. A heartfelt sympathy, Mother's Day or birthday gift. Matches our cardinal daffodil pillow and blanket.",
     "When cardinals appear, angels are near.",
     ["cardinal wall art", "cardinal painting", "memorial gift", "sympathy gift", "birdhouse art", "spring wall art",
      "red bird art", "daffodil wall art", "oil painting print", "bird lover gift", "farmhouse decor", "canvas wall art", "remembrance gift"]),
    ("bay-mare-foal-spring-pasture", "canvas",
     "Bay Mare and Foal in Spring Pasture Canvas Wall Art, Horse Oil Painting, Equestrian Gift, Farmhouse Living Room Decor",
     "A bay mare stands close to her young foal in a green spring pasture dotted with buttercups, with soft hills and blossoming trees behind.",
     ("🐴", "NEW BEGINNINGS", "Bay brown, buttercup yellow and fresh green. Tender, calm and hopeful."),
     [("Bay Mare", "gentle and protective"), ("Little Foal", "long legs, sweet face"), ("Spring Pasture", "buttercups and soft hills"), OIL],
     "Beautiful above a sofa, bed, fireplace or in a nursery.",
     ["Living rooms", "Bedrooms", "Nurseries", "Farmhouses", "Country homes", "Equestrian homes"],
     "A tender gift for horse lovers, new moms and Mother's Day. Matches our bay foal pillow and blanket.",
     "Love grows here.",
     ["horse wall art", "mare and foal art", "horse painting", "equestrian gift", "horse lover gift", "foal wall art",
      "spring wall art", "farmhouse decor", "gift for mom", "country decor", "oil painting print", "canvas wall art", "pasture wall art"]),
    ("ranunculus-copper-pitcher", "canvas",
     "Ranunculus in Copper Pitcher Canvas Wall Art, Pastel Floral Still Life Oil Painting, Farmhouse Kitchen Decor, Mother's Day Gift",
     "Soft pink, peach and cream ranunculus blooms spill from an old copper pitcher on a wooden table in warm window light.",
     ("🌸", "PASTEL BOUQUET", "Blush pink, peach and warm copper. Romantic, soft and cozy."),
     [("Ranunculus", "layered pastel petals"), ("Copper Pitcher", "warm vintage shine"), ("Window Light", "soft and golden"), OIL],
     "Lovely in a kitchen, dining room, entryway or above a bed.",
     ["Kitchens", "Dining rooms", "Entryways", "Bedrooms", "Farmhouses", "Spring decor"],
     "A sweet Mother's Day, birthday or housewarming gift for gardeners and flower lovers.",
     "Bloom with grace.",
     ["ranunculus art", "floral painting", "pastel wall art", "still life art", "floral wall art", "farmhouse decor",
      "kitchen wall art", "spring wall art", "gift for mom", "flower lover gift", "oil painting print", "canvas wall art", "pink wall art"]),
    ("farm-pond-weeping-willow", "canvas",
     "Farm Pond with Weeping Willow Canvas Wall Art, Country Landscape Oil Painting, Rustic Decor, Housewarming Gift",
     "A calm farm pond reflects a graceful weeping willow, a little wooden dock and a red barn in the distance under a soft spring sky.",
     ("🌳", "QUIET POND", "Willow green, pond blue and barn red. Peaceful, nostalgic and calm."),
     [("Weeping Willow", "graceful hanging branches"), ("Farm Pond", "calm reflections"), ("Red Barn", "classic country charm"), OIL],
     "Beautiful above a sofa, fireplace, desk or in a hallway.",
     ["Living rooms", "Offices", "Hallways", "Bedrooms", "Farmhouses", "Country homes"],
     "A warm housewarming or retirement gift for anyone who loves peaceful country life.",
     "Slow down and stay a while.",
     ["landscape painting", "willow tree art", "pond wall art", "farmhouse decor", "country wall art", "spring wall art",
      "red barn art", "rustic wall art", "housewarming gift", "retirement gift", "oil painting print", "canvas wall art", "nature wall art"]),
    ("cougar-rocky-ledge", "canvas",
     "Cougar on Rocky Ledge Canvas Wall Art, Mountain Lion Oil Painting, Rustic Lodge Decor, Gift for Hunters",
     "A powerful cougar rests on a sunlit rocky ledge above a pine valley, with blue mountains fading into the distance.",
     ("🐾", "MOUNTAIN WATCH", "Tawny gold, pine green and mountain blue. Bold, calm and wild."),
     [("Cougar", "powerful and watchful"), ("Rocky Ledge", "sunlit mountain stone"), ("Pine Valley", "deep and peaceful"), OIL],
     "Striking above a sofa, fireplace, desk or in a den.",
     ["Living rooms", "Dens", "Offices", "Cabins", "Lodges", "Lake houses"],
     "A great gift for hunters, hikers and wildlife lovers. Perfect for Father's Day.",
     "Strength in stillness.",
     ["cougar wall art", "mountain lion art", "wildlife art", "big cat painting", "lodge decor", "cabin wall art",
      "western decor", "rustic wall art", "nature lover gift", "outdoorsman gift", "oil painting print", "canvas wall art", "rustic decor"]),
    ("black-bear-cubs-spring-forest", "canvas",
     "Black Bear Cubs in Spring Forest Canvas Wall Art, Wildlife Oil Painting, Rustic Lodge Decor, Gift for Nature Lovers",
     "Two playful black bear cubs explore a mossy log in a sunlit spring forest with ferns, wildflowers and tall pines.",
     ("🐻", "LITTLE EXPLORERS", "Velvet black, fern green and soft sunlight. Sweet, wild and cozy."),
     [("Bear Cubs", "playful and curious"), ("Spring Forest", "ferns and wildflowers"), ("Tall Pines", "dappled sunlight"), OIL],
     "Lovely above a sofa, bed, fireplace or in a kids room.",
     ["Living rooms", "Dens", "Kids rooms", "Cabins", "Lake houses", "Lodges"],
     "A charming gift for wildlife lovers, campers and cabin owners. Lovely for a nursery too.",
     "Adventure awaits.",
     ["bear cub art", "black bear art", "wildlife art", "bear painting", "forest wall art", "lodge decor",
      "cabin wall art", "nursery wall art", "nature lover gift", "woodland art", "oil painting print", "canvas wall art", "rustic decor"]),
    ("cardinal-daffodils", "pillow",
     "Cardinal Throw Pillow with Daffodils, Painted Red Bird Cushion, Yellow Spring Farmhouse Sofa Decor, Memorial Gift",
     "A bright red cardinal perches among cheerful yellow daffodils, painted on a soft cream cushion.",
     ("❤️", "SUNNY AND HOPEFUL", "Cardinal red, daffodil yellow and soft cream. Cheerful, hopeful and warm."),
     [("Red Cardinal", "a cherished symbol of love"), ("Daffodils", "sunny spring trumpets"), ("Cream Background", "light and fresh"), BOTH],
     "Perfect on a sofa, armchair, bed or porch swing.",
     ["Living rooms", "Bedrooms", "Reading nooks", "Sunrooms", "Farmhouse homes", "Spring decor"],
     "A comforting sympathy, Mother's Day or birthday gift. Matches our cardinal birdhouse canvas and cardinal blanket.",
     "Love never leaves us.",
     ["cardinal pillow", "cardinal gift", "memorial gift", "sympathy gift", "red bird pillow", "spring pillow",
      "farmhouse pillow", "yellow pillow", "cushion cover", "sofa pillow", "bird lover gift", "gift for mom", "throw pillow"]),
    ("bay-foal-buttercups", "pillow",
     "Bay Foal Throw Pillow with Buttercups, Painted Baby Horse Cushion, Spring Farmhouse Sofa Decor, Equestrian Gift",
     "A sweet bay foal with long legs stands among yellow buttercups and green grass, painted on a soft cream cushion.",
     ("🐴", "LITTLE FOAL", "Bay brown, buttercup yellow and soft cream. Sweet, gentle and cozy."),
     [("Bay Foal", "long legs, sweet face"), ("Buttercups", "bright little blooms"), ("Cream Background", "light and fresh"), BOTH],
     "Perfect on a sofa, bed, reading chair or in a nursery.",
     ["Living rooms", "Bedrooms", "Nurseries", "Kids rooms", "Farmhouses", "Spring decor"],
     "A sweet gift for horse lovers, horse girls and new moms. Matches our mare and foal canvas and bay foal blanket.",
     "Happiness is a horse in bloom.",
     ["horse pillow", "foal pillow", "horse lover gift", "equestrian gift", "horse girl gift", "buttercup pillow",
      "farmhouse pillow", "cushion cover", "sofa pillow", "nursery decor", "spring pillow", "country decor", "throw pillow"]),
    ("sheltie-bluebells", "pillow",
     "Sheltie Throw Pillow with Bluebells, Painted Shetland Sheepdog Cushion, Blue Cottage Sofa Decor, Gift for Dog Moms",
     "A fluffy sable and white Shetland sheepdog sits among blue bluebell flowers, painted on a soft cream cushion.",
     ("🐶", "SHELTIE IN BLOOM", "Sable gold, bluebell blue and soft cream. Sweet, loyal and cozy."),
     [("Shetland Sheepdog", "fluffy sable coat"), ("Bluebells", "nodding blue blooms"), ("Cream Background", "light and fresh"), BOTH],
     "Perfect on a sofa, bed, reading chair or dog nook.",
     ["Living rooms", "Bedrooms", "Reading nooks", "Farmhouses", "Cottages", "Spring decor"],
     "A heartwarming gift for Sheltie owners, dog moms and dog lovers. Matches our Shelties and bluebells blanket.",
     "Home is where my Sheltie is.",
     ["sheltie pillow", "sheltie gift", "dog mom gift", "dog pillow", "shetland sheepdog", "dog lover gift",
      "bluebell pillow", "blue pillow", "cushion cover", "sofa pillow", "cottage decor", "pet lover gift", "throw pillow"]),
    ("persian-cat-pink-roses", "pillow",
     "Persian Cat Throw Pillow with Pink Roses, Painted White Kitty Cushion, Romantic Cottage Sofa Decor, Gift for Feline Lovers",
     "A fluffy white Persian cat with soft blue eyes sits among blush pink roses, painted on a soft cream cushion.",
     ("🐱", "ROSE GARDEN PURRS", "Snow white, blush pink and soft cream. Sweet, elegant and cozy."),
     [("Persian Cat", "fluffy white coat"), ("Pink Roses", "romantic garden blooms"), ("Cream Background", "light and fresh"), BOTH],
     "Perfect on a sofa, bed, window seat or reading chair.",
     ["Living rooms", "Bedrooms", "Window seats", "Reading nooks", "Cottages", "Spring decor"],
     "A lovely gift for cat moms, cat lovers and Persian owners. Matches our Persian cats and roses blanket.",
     "Purrfectly in bloom.",
     ["cat pillow", "persian cat pillow", "cat mom gift", "cat lover gift", "kitty pillow", "rose pillow",
      "pink pillow", "white cat gift", "cushion cover", "sofa pillow", "cottage decor", "pet lover gift", "throw pillow"]),
    ("baby-skunk-violets", "pillow",
     "Baby Skunk Throw Pillow with Violets, Painted Woodland Animal Cushion, Purple Cottagecore Sofa Decor, Cute Nature Gift",
     "A sweet baby skunk with a fluffy tail sits among little purple violets, painted on a soft cream cushion.",
     ("💜", "VIOLET PATCH", "Velvet black, violet purple and soft cream. Cute, sweet and cozy."),
     [("Baby Skunk", "fluffy tail, sweet face"), ("Wild Violets", "tiny purple blooms"), ("Cream Background", "light and fresh"), BOTH],
     "Perfect on a sofa, bed, kids room or reading nook.",
     ["Living rooms", "Bedrooms", "Kids rooms", "Nurseries", "Cottages", "Spring decor"],
     "A charming gift for nature lovers, gardeners and cottagecore fans. Matches our baby skunks and violets blanket.",
     "Small things bring big joy.",
     ["skunk pillow", "woodland pillow", "violet pillow", "cottagecore decor", "nature lover gift", "animal pillow",
      "purple pillow", "spring pillow", "cushion cover", "sofa pillow", "cottage decor", "nursery decor", "throw pillow"]),
    ("blue-jay-apple-blossoms", "pillow",
     "Blue Jay Throw Pillow with Apple Blossoms, Painted Songbird Cushion, Spring Farmhouse Garden Sofa Decor, Bird Lover Gift",
     "A bright blue jay perches on a branch of pink and white apple blossoms, painted on a soft cream cushion.",
     ("🐦", "BLOSSOM SONG", "Jay blue, blossom pink and soft cream. Fresh, bright and cozy."),
     [("Blue Jay", "bold blue feathers"), ("Apple Blossoms", "soft pink and white"), ("Cream Background", "light and fresh"), BOTH],
     "Perfect on a sofa, bed, porch swing or sunroom chair.",
     ["Living rooms", "Bedrooms", "Sunrooms", "Porches", "Farmhouses", "Spring decor"],
     "A sweet gift for bird watchers, gardeners and nature lovers. Matches our blue jays and apple blossoms blanket.",
     "Every morning is a fresh start.",
     ["blue jay pillow", "bird pillow", "bird lover gift", "songbird decor", "apple blossom", "garden pillow",
      "nature lover gift", "blue pillow", "cushion cover", "sofa pillow", "farmhouse pillow", "spring pillow", "throw pillow"]),
]

BLANKETS = {
    "cardinals-daffodils": dict(
        title="Cardinal Blanket with Daffodils, Velveteen Plush Throw, Yellow Spring Farmhouse Sofa Decor, Memorial Gift",
        opener="Red cardinals perch and fly among cheerful yellow daffodil sprigs on a soft cream velveteen throw.",
        mood=("❤️", "WRAPPED IN SUNSHINE", "Cardinal red, daffodil yellow and soft cream. Cozy, hopeful and bright."),
        love=[("Red Cardinals", "a cherished symbol of love"), ("Daffodils", "sunny spring trumpets"), ("Cream Background", "light and fresh"), PLUSH],
        where="Perfect for the sofa, bed, a reading chair or porch evenings.",
        ideal=["Living rooms", "Bedrooms", "Reading nooks", "Sunrooms", "Farmhouse homes", "Spring decor"],
        gift="A comforting sympathy, Mother's Day or birthday gift. Matches our cardinal daffodil pillow and birdhouse canvas.",
        closer="Love that stays close.",
        tags=["cardinal blanket", "cardinal gift", "memorial gift", "sympathy gift", "velveteen blanket", "red bird throw", "cozy throw", "plush blanket", "sofa blanket", "spring blanket", "yellow blanket", "gift for mom", "bird lover gift"]),
    "bay-foals-buttercups": dict(
        title="Bay Foal Blanket with Buttercups, Velveteen Plush Throw, Baby Horse Farmhouse Nursery Decor, Gift for Equestrians",
        opener="Sweet bay foals stand, trot and rest among yellow buttercup sprigs on a soft cream velveteen throw.",
        mood=("🐴", "LITTLE FOALS", "Bay brown, buttercup yellow and soft cream. Sweet, gentle and cozy."),
        love=[("Bay Foals", "long legs, sweet faces"), ("Buttercups", "bright little blooms"), ("Cream Background", "light and warm"), PLUSH],
        where="Perfect for the bed, sofa, a nursery or a horse girl's room.",
        ideal=["Bedrooms", "Living rooms", "Nurseries", "Kids rooms", "Farmhouses", "Spring decor"],
        gift="A sweet gift for horse lovers, horse girls and new moms. Matches our bay foal pillow and mare and foal canvas.",
        closer="Run wild, rest cozy.",
        tags=["horse blanket", "foal blanket", "horse lover gift", "equestrian gift", "horse girl gift", "velveteen blanket", "cozy throw", "plush blanket", "sofa blanket", "nursery blanket", "buttercup blanket", "country decor", "spring blanket"]),
    "shelties-bluebells": dict(
        title="Sheltie Blanket with Bluebells, Velveteen Plush Throw, Shetland Sheepdog Cottage Decor, Gift for Dog Moms",
        opener="Fluffy sable and white Shelties sit, nap and play among blue bluebell sprigs on a soft cream velveteen throw.",
        mood=("🐶", "SHELTIES IN BLOOM", "Sable gold, bluebell blue and soft cream. Sweet, loyal and cozy."),
        love=[("Shetland Sheepdogs", "fluffy sable coats"), ("Bluebells", "nodding blue blooms"), ("Cream Background", "light and bright"), PLUSH],
        where="Perfect for the sofa, the bed, a reading chair or snuggles with your pup.",
        ideal=["Living rooms", "Bedrooms", "Reading nooks", "Farmhouses", "Cottages", "Spring decor"],
        gift="A heartwarming gift for Sheltie owners, dog moms and dog lovers. Matches our Sheltie pillow.",
        closer="Snuggles and wagging tails.",
        tags=["sheltie blanket", "sheltie gift", "dog blanket", "dog mom gift", "velveteen blanket", "dog lover gift", "cozy throw", "plush blanket", "sofa blanket", "bluebell blanket", "shetland sheepdog", "blue blanket", "pet lover gift"]),
    "persian-cats-pink-roses": dict(
        title="Persian Cat Blanket with Pink Roses, Velveteen Plush Throw, Romantic Cottage Sofa Decor, Gift for Feline Lovers",
        opener="Fluffy white Persian cats sit, nap and stretch among blush pink roses on a soft cream velveteen throw.",
        mood=("🐱", "ROSE GARDEN CAT NAP", "Snow white, blush pink and soft cream. Sweet, elegant and cozy."),
        love=[("Persian Cats", "fluffy white coats"), ("Pink Roses", "romantic garden blooms"), ("Cream Background", "light and soft"), PLUSH],
        where="Perfect for the sofa, bed, window seat or a cat nap of your own.",
        ideal=["Living rooms", "Bedrooms", "Window seats", "Reading nooks", "Cottages", "Spring decor"],
        gift="A lovely gift for cat moms, cat lovers and Persian owners. Matches our Persian cat pillow.",
        closer="Curl up like a cat.",
        tags=["cat blanket", "persian cat gift", "cat mom gift", "cat lover gift", "velveteen blanket", "rose blanket", "cozy throw", "plush blanket", "sofa blanket", "pink blanket", "spring blanket", "kitty decor", "pet lover gift"]),
    "baby-skunks-violets": dict(
        title="Baby Skunk Blanket with Violets, Velveteen Plush Throw, Purple Cottagecore Woodland Decor, Cute Nature Gift",
        opener="Sweet baby skunks sit, sniff and play among little purple violets on a soft cream velveteen throw.",
        mood=("💜", "VIOLET PATCH", "Velvet black, violet purple and soft cream. Cute, sweet and cozy."),
        love=[("Baby Skunks", "fluffy tails, sweet faces"), ("Wild Violets", "tiny purple blooms"), ("Cream Background", "light and bright"), PLUSH],
        where="Perfect for the sofa, bed, kids room or a nursery.",
        ideal=["Living rooms", "Bedrooms", "Kids rooms", "Nurseries", "Cottages", "Spring decor"],
        gift="A charming gift for nature lovers, gardeners and cottagecore fans. Matches our baby skunk pillow.",
        closer="Sweet as spring.",
        tags=["skunk blanket", "woodland blanket", "violet blanket", "cottagecore decor", "velveteen blanket", "nature lover gift", "cozy throw", "plush blanket", "sofa blanket", "purple blanket", "spring blanket", "nursery blanket", "kids room decor"]),
    "blue-jays-apple-blossoms": dict(
        title="Blue Jay Blanket with Apple Blossoms, Velveteen Plush Throw, Songbird Farmhouse Sofa Decor, Bird Lover Gift",
        opener="Bright blue jays perch and flutter among pink and white apple blossom sprigs on a soft cream velveteen throw.",
        mood=("🐦", "BLOSSOM SONG", "Jay blue, blossom pink and soft cream. Fresh, bright and cozy."),
        love=[("Blue Jays", "bold blue feathers"), ("Apple Blossoms", "soft pink and white"), ("Cream Background", "light and bright"), PLUSH],
        where="Perfect for the sofa, bed, porch swing or a sunroom chair.",
        ideal=["Living rooms", "Bedrooms", "Sunrooms", "Porches", "Farmhouses", "Spring decor"],
        gift="A sweet gift for bird watchers, gardeners and nature lovers. Matches our blue jay pillow.",
        closer="Wrapped in song.",
        tags=["blue jay blanket", "bird blanket", "bird lover gift", "songbird decor", "velveteen blanket", "apple blossom", "cozy throw", "plush blanket", "sofa blanket", "blue blanket", "spring blanket", "nature lover gift", "gardener gift"]),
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
    json.dump(out, open(f"{REPO}/listings/batch20.json", "w"), ensure_ascii=False, indent=1)
    print(len(out), "items", [len(v["title"]) for v in out.values()])
    for p in problems:
        print("PROBLEM", p)

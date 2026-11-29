"""Listing copy v3: section layout inspired by a friend's shop, written fresh for ours.

Builds listings/copy-v3.json  {printify_id: {title, desc}} and checks title rules:
<=140 chars, no colon, no repeated words.
"""
import json
import os
import re

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

CANVAS_SIZES = """📏 AVAILABLE SIZES
• 8 × 10 inches (20 × 25 cm)
• 12 × 16 inches (30 × 41 cm)
• 16 × 20 inches (41 × 51 cm)
• 18 × 24 inches (46 × 61 cm)
• 24 × 36 inches (61 × 91 cm)
Pick your size from the menu before adding to cart. The size guide photo shows how each one looks on a real wall."""

CANVAS_GOOD = """🖼️ GOOD TO KNOW
• Matte canvas stretched over a solid wood frame, 1.25 in (3.2 cm) deep
• Clean white wrapped edges, hanging hardware included, ready to hang
• Fade resistant inks for rich, lasting color
• Made to order just for you, ready to ship in 3 to 5 business days
• FREE shipping worldwide
• Arrived damaged? Send us a photo within 14 days and we will replace it free of charge
• Not sure about the size? Send us a message before ordering and we're happy to help
• Colors can look slightly different from screen to screen
• Frame and room decor in the photos are not included"""

PILLOW_SIZES = """📏 AVAILABLE SIZES
• 16 × 16 inches (41 × 41 cm)
• 18 × 18 inches (46 × 46 cm)
Pick your size from the menu before adding to cart. The size guide photo shows both side by side."""

PILLOW_GOOD = """🛋️ GOOD TO KNOW
• Soft spun polyester cover with a smooth, canvas-like feel
• Printed on both sides, concealed zipper, insert included
• Spot clean or hand wash cold
• Made to order just for you, ready to ship in 2 to 5 business days
• FREE shipping worldwide
• Arrived damaged? Send us a photo within 14 days and we will replace it free of charge
• Not sure about the size? Send us a message before ordering and we're happy to help
• Colors can look slightly different from screen to screen
• Room decor in the photos is not included"""

THANKS = "Thank you for supporting our small shop 🤍 MireliaArtShop"

# id, kind, title, opener, (emoji, heading, mood), love bullets, where, ideal, gift, closer, matching
ITEMS = [
    ("6b0ba05c3c85bf6ee201966f", "canvas",
     "Deer in a Snowy Birch Forest Canvas Wall Art, Minimalist Winter Landscape Painting, Calm Neutral Living Room Decor",
     "A quiet stag stands among pale birch trees as soft snow falls, a calm winter scene ready to hang on your wall.",
     ("🦌", "STILLNESS IN THE SNOW", "Muted whites, warm greys and a lone deer bring the hush of a snowy morning indoors. It feels peaceful all season, not only at Christmas."),
     [("The Stag", "a gentle, graceful focal point"), ("Birch Trees", "slim trunks that add height and calm"), ("Soft Palette", "neutral tones that suit almost any room"), ("Painterly Texture", "brushwork you notice up close")],
     "Hang it above the sofa, over the bed, in a hallway or a cabin style reading corner.",
     ["Living rooms", "Bedrooms", "Cabins and lodges", "Scandinavian homes", "Neutral and minimalist decor", "Entryways"],
     "A thoughtful gift for nature lovers, hunters, hikers and anyone who loves winter. Lovely for housewarmings, birthdays and the holidays.",
     "A little bit of forest calm to come home to every day.", None),
    ("6b0ba0586ce4b9745e01dabc", "canvas",
     "Cozy Cabin in a Snowy Forest at Dusk Canvas Wall Art, Winter Landscape Oil Painting, Rustic Lodge Living Room Decor",
     "Warm windows glow from a little cabin tucked into snowy pines at dusk, the coziest winter view for your home.",
     ("🏡", "COMING HOME ON A WINTER EVENING", "Blue twilight, falling snow and golden light in the windows. It captures that feeling of stepping inside from the cold."),
     [("Glowing Windows", "warm light that draws the eye"), ("Snowy Pines", "deep greens dusted in white"), ("Twilight Sky", "soft blues that feel calm and cozy"), ("Oil Painting Style", "rich, textured brushwork")],
     "Perfect above a fireplace or sofa, in a cabin, a den or a cozy bedroom.",
     ["Living rooms", "Cabins and lake houses", "Rustic farmhouse homes", "Dens and reading nooks", "Holiday decor", "Bedrooms"],
     "A heartwarming gift for anyone who dreams of a cabin in the woods. Great for Christmas, housewarmings and winter birthdays.",
     "Bring the warmth of a snowy evening into your home all year.", None),
    ("6b0ba05517a1077c7c0270a8", "canvas",
     "Vintage Winter Botanical Bouquet Canvas Wall Art, Pine and Berry Painting, Rustic Farmhouse Holiday Kitchen Decor",
     "A frosty bouquet of pine, berries and winter greens painted in a soft vintage style, ready to hang.",
     ("🌿", "A FROSTED WINTER BOUQUET", "Evergreen sprigs, red berries and pale blooms with a gentle frost, like a page from an old botanical book."),
     [("Evergreen Sprigs", "fresh pine and cedar greens"), ("Red Berries", "little pops of festive color"), ("Vintage Feel", "soft, aged tones with charm"), ("Easy to Style", "festive yet calm enough to keep up all winter")],
     "Lovely in a kitchen, dining room, entryway or above a console table.",
     ["Kitchens", "Dining rooms", "Farmhouse homes", "Cottagecore decor", "Holiday mantels", "Entryways"],
     "A charming gift for gardeners, plant lovers and anyone who decorates for the season. Ideal for Christmas and hostess gifts.",
     "A touch of winter greenery that never needs watering.", None),
    ("6b0ba05168c0159c040aa928", "canvas",
     "Two Chickadees on a Snowy Pine Branch Canvas Wall Art, Cozy Winter Bird Painting, Living Room Decor Gift",
     "Two little chickadees huddle together on a snowy pine branch, a sweet and cozy winter scene for your wall.",
     ("🐦", "TWO LITTLE FRIENDS IN THE SNOW", "Fluffy feathers, frosted needles and bright red berries. A tender winter moment that feels like a warm hug."),
     [("The Chickadees", "two tiny birds side by side"), ("Snowy Pine", "soft greens under fresh snow"), ("Red Berries", "a cheerful splash of color"), ("Gentle Palette", "light and calm for any room")],
     "Hang it in a living room, kitchen, bedroom or cozy reading corner.",
     ["Living rooms", "Kitchens", "Bedrooms", "Cabins", "Farmhouse homes", "Bird watcher corners"],
     "A sweet gift for bird lovers, grandparents and couples. Wonderful for Christmas, birthdays and anniversaries.",
     "Two little birds to remind you that winter is better together.", "pillow"),
    ("6b0ba04e323500850c048139", "canvas",
     "Couple Dancing in Warm Sunset Tones Canvas Wall Art, Abstract Romantic Impasto Painting, Anniversary Gift for Her",
     "A couple sways together in glowing sunset colors, a romantic textured painting full of warmth and movement.",
     ("💃", "A DANCE IN THE GOLDEN HOUR", "Thick, expressive brushstrokes in amber, rose and gold capture a moment where nothing else matters."),
     [("The Couple", "an embrace full of love and motion"), ("Sunset Colors", "warm amber, coral and gold"), ("Impasto Style", "bold, textured brushwork"), ("Abstract Feel", "modern yet romantic")],
     "Beautiful above the bed, in a living room, dining room or entryway.",
     ["Bedrooms", "Living rooms", "Modern homes", "Romantic decor", "Dining rooms", "Apartments"],
     "A heartfelt gift for your wife, husband or partner. Perfect for anniversaries, weddings, Valentine's Day and engagements.",
     "Keep your favorite dance on the wall forever.", None),
    ("6b0ba04ae8363f9cf502f97a", "canvas",
     "Heart Shaped Book Pages with a Teacup Canvas Wall Art, Cozy Still Life Painting, Reading Nook Decor Gift for Readers",
     "Open book pages fold into a soft heart beside a steaming teacup, a cozy painting for every book lover.",
     ("📚", "A LOVE STORY FOR READERS", "Old pages, warm tea and soft light. It feels like a quiet afternoon with a favorite novel."),
     [("Heart of Pages", "book pages folded into a heart"), ("The Teacup", "a cozy, steaming companion"), ("Warm Tones", "creamy, golden and soft"), ("Still Life Style", "classic and timeless")],
     "Lovely in a reading nook, library, home office, bedroom or classroom.",
     ["Reading nooks", "Home libraries", "Home offices", "Bedrooms", "Classrooms", "Cozy cottages"],
     "A perfect gift for book club friends, teachers, librarians and writers. Great for birthdays, Mother's Day and holidays.",
     "For everyone who has ever fallen in love with a book.", None),
    ("6b0ba0476ce4b9745e01daaa", "canvas",
     "Two Glasses of Red Wine with Cherries Canvas Wall Art, Moody Still Life Painting, Dining Room Romantic Valentines Gift",
     "Two glasses of red wine and a handful of ripe cherries in deep, moody tones, an elegant still life for your wall.",
     ("🍷", "A TOAST FOR TWO", "Rich reds, candlelit shadows and glossy cherries. It brings the feeling of a slow, romantic dinner into your home."),
     [("Two Glasses", "a romantic cheers for two"), ("Ripe Cherries", "glossy, deep red fruit"), ("Moody Palette", "dark, rich and elegant"), ("Classic Still Life", "timeless gallery style")],
     "Perfect in a dining room, kitchen, home bar or entertaining space.",
     ["Dining rooms", "Kitchens", "Home bars", "Wine cellars", "Moody decor", "Restaurants and cafes"],
     "A stylish gift for wine lovers and couples. Lovely for Valentine's Day, anniversaries and housewarmings.",
     "Raise a glass to every evening together.", None),
    ("6b0ba0436ce4b9745e01daa5", "canvas",
     "Lovebirds on a Blossom Branch Canvas Wall Art, Romantic Watercolor Painting, Bedroom Decor Anniversary Gift",
     "Two lovebirds cuddle on a branch of pink blossoms, a soft and romantic watercolor style painting.",
     ("🌸", "LOVE IN FULL BLOOM", "Peachy feathers, cherry blossoms and a gentle cream background. A sweet reminder of the person you love."),
     [("The Lovebirds", "two birds snuggled close"), ("Pink Blossoms", "delicate spring flowers"), ("Watercolor Style", "soft, airy and romantic"), ("Light Palette", "fresh and bright for any room")],
     "Lovely above the bed, in a nursery, living room or entryway.",
     ["Bedrooms", "Nurseries", "Living rooms", "Spring decor", "Shabby chic homes", "Guest rooms"],
     "A romantic gift for your partner, newlyweds or parents. Perfect for anniversaries, weddings, Valentine's Day and Mother's Day.",
     "A little love story to keep on your wall.", "pillow"),
    ("6b0ba0406ce4b9745e01daa1", "canvas",
     "Textured Beige Heart with Gold Accents Canvas Wall Art, Neutral Plaster Painting, Farmhouse Bedroom Valentines Gift",
     "A sculpted, plaster style heart in creamy beige with soft gold accents, a calm and elegant piece for your wall.",
     ("🤍", "A SOFT, TEXTURED HEART", "Layers of cream and beige with touches of gold create depth and quiet luxury. Simple, warm and full of meaning."),
     [("The Heart", "a timeless symbol of love"), ("Plaster Texture", "rich, sculpted look"), ("Gold Accents", "subtle shimmer and warmth"), ("Neutral Tones", "fits almost any interior")],
     "Beautiful above the bed, in a living room, hallway or entryway.",
     ["Bedrooms", "Living rooms", "Farmhouse homes", "Neutral and minimalist decor", "Boho interiors", "Entryways"],
     "A meaningful gift for your partner, mom or best friend. Lovely for Valentine's Day, anniversaries, weddings and Mother's Day.",
     "A quiet reminder of love in every room.", "pillow"),
    ("6b0ba036aa1fdc863f0477e5", "canvas",
     "Two Coffee Mugs with Heart Shaped Steam Canvas Wall Art, Cozy Kitchen Painting, Cafe Bar Decor Gift for Couples",
     "Two warm mugs side by side with steam curling into a little heart, a cozy painting for coffee lovers.",
     ("☕", "COFFEE FOR TWO", "Morning light, warm drinks and a tiny heart of steam. It celebrates the simple joy of slow mornings together."),
     [("Two Mugs", "a sweet pair side by side"), ("Heart of Steam", "a charming little detail"), ("Warm Light", "cozy, golden tones"), ("Kitchen Friendly", "a perfect fit for coffee corners")],
     "Perfect in a kitchen, coffee bar, breakfast nook or cafe.",
     ["Kitchens", "Coffee bars", "Breakfast nooks", "Cafes", "Farmhouse homes", "Apartments"],
     "A lovely gift for coffee loving couples and friends. Great for Valentine's Day, housewarmings and anniversaries.",
     "Every good morning starts with coffee and you.", None),
    ("6b0b98ac2656757ac5099d3f", "canvas",
     "Black and Ginger Cats Napping on a Velvet Sofa Canvas Wall Art, Whimsical Mid Century Painting, Cat Lover Gift",
     "A black cat and a ginger cat nap side by side on a plush velvet sofa, a playful painting full of personality.",
     ("🐈", "NAP TIME FOR TWO", "Curled up tails, sleepy faces and a retro sofa. Any cat owner will recognize this cozy, lazy afternoon."),
     [("Two Cats", "a black and a ginger best friend"), ("Velvet Sofa", "rich retro color"), ("Mid Century Style", "fun, modern charm"), ("Whimsical Mood", "brings a smile every day")],
     "Great in a living room, bedroom, hallway or home office.",
     ["Living rooms", "Bedrooms", "Home offices", "Mid century homes", "Eclectic decor", "Pet corners"],
     "A purrfect gift for cat moms, cat dads and animal lovers. Wonderful for birthdays, housewarmings and holidays.",
     "For the cats who run the house.", None),
    ("6b0b958bd44cf2819b097f4a", "canvas",
     "Two Dogs Cuddling Under Painted Hearts Canvas Wall Art, Sweet Puppy Love Painting, Valentines Gift for Pet Owners",
     "Two dogs snuggle close under a sky of painted hearts, a sweet and joyful painting for dog lovers.",
     ("🐶", "PUPPY LOVE", "Soft fur, happy faces and floating hearts. It captures the loyal love only dogs can give."),
     [("Two Dogs", "best friends cuddled together"), ("Painted Hearts", "playful and romantic"), ("Warm Colors", "cheerful and inviting"), ("Sweet Style", "lovely in family spaces")],
     "Lovely in a living room, kids room, entryway or home office.",
     ["Living rooms", "Kids rooms", "Entryways", "Home offices", "Family homes", "Pet corners"],
     "A heartfelt gift for dog moms, dog dads and couples. Perfect for Valentine's Day, birthdays and new puppy celebrations.",
     "Home is wherever your dogs are.", None),
    ("6b0badd768c0159c040abf56", "canvas",
     "Red Tulips in a Vintage Pitcher Canvas Wall Art, Floral Still Life Oil Painting, Kitchen and Dining Room Decor",
     "Bright red tulips spill from a vintage pitcher in this classic floral still life, ready to hang.",
     ("🌷", "A BOUQUET THAT LASTS", "Fresh red blooms, a creamy pitcher and soft daylight. It brings the joy of spring flowers into your home all year."),
     [("Red Tulips", "bold, cheerful blooms"), ("Vintage Pitcher", "charming farmhouse detail"), ("Still Life Style", "classic and elegant"), ("Fresh Palette", "reds and greens on cream")],
     "Beautiful in a kitchen, dining room, breakfast nook or entryway.",
     ["Kitchens", "Dining rooms", "Farmhouse homes", "Cottage decor", "Breakfast nooks", "Entryways"],
     "A cheerful gift for flower lovers, moms and gardeners. Great for Mother's Day, birthdays and housewarmings.",
     "Fresh flowers on your wall, every single day.", None),
    ("6b0badc4aa1fdc863f048ef8", "canvas",
     "Penguin Couple Snuggling in Falling Snow Canvas Wall Art, Cute Watercolor Painting, Nursery Winter Valentines Gift",
     "Two fluffy penguins snuggle in gently falling snow, a sweet and cozy painting full of love.",
     ("🐧", "SNUGGLES IN THE SNOW", "Soft blues, fluffy chicks and a tiny heart. It is the cutest reminder that the best place is next to the one you love."),
     [("Penguin Couple", "two fluffy friends together"), ("Falling Snow", "soft and dreamy"), ("Watercolor Style", "gentle and light"), ("Little Heart", "a sweet romantic touch")],
     "Lovely in a nursery, kids room, bedroom or living room.",
     ["Nurseries", "Kids rooms", "Bedrooms", "Living rooms", "Winter decor", "Playrooms"],
     "A sweet gift for couples, new parents and penguin lovers. Perfect for Valentine's Day, baby showers and Christmas.",
     "Love keeps us warm, even in the snow.", "pillow"),
    ("6b0badc12808f4b79f09b3d3", "canvas",
     "Two White Swans Forming a Heart on a Misty Lake Canvas Wall Art, Blush Romantic Painting, Bedroom Gift for Wife",
     "Two white swans meet on a misty lake, their necks forming a heart, a dreamy and romantic painting.",
     ("🦢", "A HEART ON THE WATER", "Blush pink light, soft mist and graceful swans. It feels calm, elegant and full of love."),
     [("The Swans", "graceful and devoted"), ("Heart Shape", "a natural symbol of love"), ("Misty Lake", "soft and dreamy light"), ("Blush Palette", "pink, cream and gold")],
     "Beautiful above the bed, in a living room, bathroom or entryway.",
     ["Bedrooms", "Living rooms", "Bathrooms", "Romantic decor", "Shabby chic homes", "Guest rooms"],
     "A romantic gift for your wife, girlfriend or newlyweds. Perfect for anniversaries, weddings and Valentine's Day.",
     "A love that glides through every season.", "pillow"),
    # pillows
    ("6b0c396aad1e506762083a75", "pillow",
     "Eucalyptus and Lavender Botanical Throw Pillow, Hand Painted Sage Green Cushion, Farmhouse Living Room Decor",
     "A soft bouquet of eucalyptus and lavender painted on a cozy throw pillow, fresh and calming for any sofa.",
     ("🌿", "A BREATH OF FRESH GREENERY", "Sage leaves, purple lavender and a creamy background bring a calm, garden fresh feel to your home."),
     [("Eucalyptus", "silvery sage green leaves"), ("Lavender", "soft purple sprigs"), ("Painted Look", "gentle brushwork details"), ("Calm Colors", "easy to pair with neutrals")],
     "Lovely on a sofa, bed, reading chair or window seat.",
     ["Living rooms", "Bedrooms", "Farmhouse homes", "Cottage decor", "Reading nooks", "Sunrooms"],
     "A calming gift for plant lovers, gardeners and new homeowners. Lovely for housewarmings, birthdays and Mother's Day.",
     "Bring the garden inside, one cushion at a time.", None),
    ("6b0c395fd2b01fde9f058971", "pillow",
     "Sleeping Fox in Autumn Leaves Throw Pillow, Painted Woodland Animal Cushion, Cozy Cabin and Nursery Decor",
     "A little fox curls up asleep in a nest of autumn leaves, painted on a soft throw pillow.",
     ("🦊", "A COZY WOODLAND NAP", "Rusty orange fur, ferns and fallen leaves. It brings the warmth of an autumn forest to your sofa."),
     [("Sleeping Fox", "curled up and peaceful"), ("Autumn Leaves", "warm reds, golds and greens"), ("Painted Style", "soft, storybook brushwork"), ("Warm Colors", "perfect for fall and winter")],
     "Lovely on a sofa, armchair, bed or in a nursery.",
     ["Living rooms", "Cabins", "Nurseries", "Kids rooms", "Fall decor", "Reading corners"],
     "A sweet gift for fox lovers, new parents and nature fans. Great for birthdays, baby showers and the holidays.",
     "Curl up and get cozy, just like the fox.", None),
    ("6b0c393bd2b01fde9f05894f", "pillow",
     "Hand Painted Rose and Peony Bouquet Throw Pillow, Blush Floral Cushion, Romantic Bedroom Valentines Gift",
     "A lush bouquet of blush roses and peonies painted on a soft throw pillow, romantic and elegant.",
     ("🌹", "FLOWERS THAT NEVER FADE", "Soft pinks, creamy whites and sage leaves bring a romantic, garden fresh feel to your bed or sofa."),
     [("Roses and Peonies", "full, romantic blooms"), ("Blush Palette", "pink, cream and sage"), ("Painted Look", "delicate brushwork details"), ("Elegant Style", "classic and feminine")],
     "Beautiful on a bed, sofa, accent chair or window seat.",
     ["Bedrooms", "Living rooms", "Shabby chic homes", "Cottage decor", "Guest rooms", "Spring decor"],
     "A lovely gift for your wife, mom or best friend. Perfect for Valentine's Day, Mother's Day and birthdays.",
     "A bouquet you can hug.", None),
    ("6b0bef6385d2e3acac0d6001", "pillow",
     "Two Chickadees on a Snowy Pine Branch Throw Pillow, Cozy Winter Bird Cushion, Living Room and Cabin Decor",
     "Two little chickadees huddle on a snowy pine branch, painted on a soft and cozy throw pillow.",
     ("🐦", "WINTER FRIENDS", "Fluffy birds, frosted pine and red berries bring a sweet winter mood to your sofa."),
     [("The Chickadees", "two tiny friends together"), ("Snowy Pine", "soft greens and white"), ("Red Berries", "a cheerful festive touch"), ("Cozy Style", "lovely all winter long")],
     "Perfect on a sofa, armchair, bed or cabin bench.",
     ["Living rooms", "Cabins", "Bedrooms", "Farmhouse homes", "Winter decor", "Reading nooks"],
     "A sweet gift for bird lovers, grandparents and couples. Great for Christmas, birthdays and housewarmings.",
     "Winter is better when we huddle together.", "canvas"),
    ("6b0bef59e7164cc4b908c84f", "pillow",
     "Two White Swans Forming a Heart Throw Pillow, Blush Pink Romantic Bedroom Cushion, Matching Gift for Wife",
     "Two white swans form a heart on a misty blush lake, painted on a soft throw pillow.",
     ("🦢", "A HEART ON THE WATER", "Blush pink light and graceful swans add a calm, romantic touch to your bed or sofa."),
     [("The Swans", "graceful and devoted"), ("Heart Shape", "a sweet symbol of love"), ("Blush Palette", "pink, cream and gold"), ("Soft Mood", "dreamy and elegant")],
     "Beautiful on a bed, sofa, accent chair or window seat.",
     ["Bedrooms", "Living rooms", "Romantic decor", "Shabby chic homes", "Guest rooms", "Bridal suites"],
     "A romantic gift for your wife, girlfriend or newlyweds. Perfect for anniversaries, weddings and Valentine's Day.",
     "A soft little love story for your home.", "canvas"),
    ("6b0bef4c7082a8aacc0809e6", "pillow",
     "Penguin Couple Throw Pillow, Cute Penguins in Falling Snow Cushion, Nursery Kids Room Winter Valentines Gift",
     "Two fluffy penguins snuggle in falling snow, painted on a soft and cuddly throw pillow.",
     ("🐧", "SNUGGLES IN THE SNOW", "Soft blues, fluffy penguins and a tiny heart. Cute, cozy and full of love."),
     [("Penguin Couple", "two fluffy friends together"), ("Falling Snow", "soft and dreamy"), ("Little Heart", "a sweet romantic touch"), ("Gentle Colors", "lovely for kids and adults")],
     "Lovely on a bed, sofa, in a nursery or playroom.",
     ["Nurseries", "Kids rooms", "Bedrooms", "Living rooms", "Winter decor", "Playrooms"],
     "A sweet gift for couples, kids and penguin lovers. Perfect for Valentine's Day, Christmas and baby showers.",
     "Love keeps us warm, even in the snow.", "canvas"),
    ("6b0bee4db00701639a084708", "pillow",
     "Lovebirds on a Blossom Branch Throw Pillow, Romantic Watercolor Bird Cushion, Bedroom Matching Anniversary Gift",
     "Two lovebirds cuddle on a branch of pink blossoms, painted on a soft throw pillow.",
     ("🌸", "LOVE IN FULL BLOOM", "Peachy feathers and cherry blossoms bring a soft, romantic spring feel to any room."),
     [("The Lovebirds", "two birds snuggled close"), ("Pink Blossoms", "delicate spring flowers"), ("Watercolor Look", "soft and airy"), ("Light Colors", "fresh and bright")],
     "Lovely on a bed, sofa, in a nursery or reading chair.",
     ["Bedrooms", "Living rooms", "Nurseries", "Spring decor", "Shabby chic homes", "Guest rooms"],
     "A romantic gift for your partner, newlyweds or parents. Perfect for anniversaries, weddings and Valentine's Day.",
     "A little love story to cuddle.", "canvas"),
    ("6b0be9c1c0edf73f59088415", "pillow",
     "Textured Beige Heart Throw Pillow with Gold Accents, Neutral Farmhouse Bedroom Cushion, Matching Valentines Gift",
     "A sculpted, plaster style heart in creamy beige with soft gold accents, printed on a cozy throw pillow.",
     ("🤍", "A SOFT, TEXTURED HEART", "Layers of cream and beige with touches of gold add quiet warmth to your bed or sofa."),
     [("The Heart", "a timeless symbol of love"), ("Plaster Texture Look", "rich and sculpted"), ("Gold Accents", "subtle shimmer"), ("Neutral Tones", "pairs with any decor")],
     "Beautiful on a bed, sofa, accent chair or window seat.",
     ["Bedrooms", "Living rooms", "Farmhouse homes", "Neutral decor", "Boho interiors", "Guest rooms"],
     "A meaningful gift for your partner, mom or best friend. Lovely for Valentine's Day, anniversaries and Mother's Day.",
     "A quiet reminder of love on your sofa.", "canvas"),
]


def words(t):
    return [w.lower() for w in re.findall(r"[A-Za-z]+", t)]


def build():
    out, problems = {}, []
    for (pid, kind, title, opener, (emo, head, mood), love, where, ideal, gift, closer, match) in ITEMS:
        ws = words(title)
        dup = sorted({w for w in ws if ws.count(w) > 1 and w not in {"and", "a", "in", "on", "with", "of", "the", "for", "to"}})
        if len(title) > 140 or ":" in title or dup:
            problems.append((title, len(title), dup))
        parts = [opener, "", f"{emo} {head}", mood, ""]
        parts.append("✨ WHY YOU'LL LOVE IT")
        parts += [f"• {a}: {b}" for a, b in love]
        parts += ["", f"{emo} PERFECT FOR YOUR SPACE", where, "Ideal for:"]
        parts += [f"• {x}" for x in ideal]
        parts += ["", "🎁 A THOUGHTFUL GIFT IDEA", gift, ""]
        if match:
            other = "throw pillow" if match == "pillow" else "canvas wall art"
            parts += ["🛋️ MATCHING SET" if match == "pillow" else "🖼️ MATCHING SET",
                      f"Look for the matching {other} with the same design in our shop to complete the look.", ""]
        parts += [CANVAS_SIZES if kind == "canvas" else PILLOW_SIZES, ""]
        parts += ["💖 MAKE IT YOURS", closer, ""]
        parts += [CANVAS_GOOD if kind == "canvas" else PILLOW_GOOD, "", THANKS]
        out[pid] = {"kind": kind, "title": title, "desc": "\n".join(parts)}
    return out, problems


if __name__ == "__main__":
    out, problems = build()
    json.dump(out, open(f"{REPO}/listings/copy-v3.json", "w"), ensure_ascii=False, indent=1)
    print(len(out), "items")
    for p in problems:
        print("PROBLEM", p)

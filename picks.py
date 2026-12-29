"""Specific product picks per post. Each entry: id -> (product name, ASIN).
Links become https://www.amazon.com/dp/ASIN?tag=... at build time.
links.json (Link Swap page) still overrides any of these."""
TAG = "halfdecentman-20"

def dp(asin):
    return f"https://www.amazon.com/dp/{asin}?tag={TAG}"

PICKS = {
 'home-gym-small-apartment': {'item-1': ('BowFlex Results Series 552 SelectTech Dumbbells (Pair)', 'B0G6Z84TQM'),
 'item-2': ('FLYBIRD WB3 Adjustable Weight Bench', 'B09VXQWWDY'),
 'item-3': ('Iron Gym Total Upper Body Workout Bar for Doorway', 'B0B8P9MJPW'),
 'item-4': ('WHATAFIT Resistance Bands Set with Door Anchor, Handles and Ankle Straps', 'B07V7B2VJB'),
 'item-5': ('Amazon Basics Cast Iron Kettlebell, 35 Pounds', 'B0731FCS7T'),
 'item-6': ('ProsourceFit Extra Thick Exercise Puzzle Mat, 3/4 Inch, 24 Sq Ft', 'B01N5UTRZW'),
 'item-7': ('WOD Nation Adjustable Speed Jump Rope', 'B00ZWFYR98'),
 'item-8': ('TriggerPoint GRID Foam Roller, Original 13 Inch', 'B0040EGNIU')},
 "winter-skincare-for-men": {
  "item-1": ("CeraVe Hydrating Facial Cleanser, 16 oz", "B01MSSDEPK"),
  "item-2": ("The Ordinary Hyaluronic Acid 2% + B5 Serum, 1 oz", "B01MYEZPC8"),
  "item-3": ("CeraVe Moisturizing Cream, 16 oz", "B01N4LF19G"),
  "item-4": ("EltaMD UV Clear Face Sunscreen SPF 46, 1.7 oz", "B002MSN3QQ"),
  "item-5": ("Paula's Choice Skin Perfecting 2% BHA Liquid Exfoliant, 4 oz", "B00949CTQQ"),
  "item-6": ("Aquaphor Lip Repair Ointment, 2 Pack", "B06XDCPYYL"),
  "item-7": ("O'Keeffe's Working Hands Hand Cream, 3.4 oz Jar", "B00121UVU0"),
  "item-8": ("Eucerin Advanced Repair Body Lotion, Fragrance Free, 16.9 oz", "B0185LWOZE"),
  "item-9": ("LEVOIT Classic300S Smart Ultrasonic Humidifier, 6L", "B09C24TYGQ"),
 },
    'best-beats-headphones-for-men': {'item-1': ('Beats 360 Wireless Over-Ear Headphones, Black with Black Knit Cushions', 'B0HBZPBVQJ'), 'item-2': ('Beats Studio Pro Wireless Noise Cancelling Headphones, Black', 'B0C8PR4W22'), 'item-3': ('Beats Powerbeats Pro 2 Wireless Earbuds', 'B0DT2LTRL7'), 'item-4': ('Beats Studio Buds+ Noise Cancelling Earbuds, Black/Gold', 'B0C2W1KLSS'), 'item-5': ('Beats Pill Portable Bluetooth Speaker, Matte Black', 'B0D4SX9RC6')},
 "home-bar-cart-new-years-eve": {
  "item-1": ("Silverwood Collier 3-Tier Square Bar Cart, Gold", "B074G9NRTN"),
  "item-2": ("Barillio 10-Piece Bartender Kit with Bamboo Stand", "B09B9LQWHV"),
  "item-3": ("OXO SteeL Double Jigger", "B0036X4YOG"),
  "item-4": ("Cork & Mill Cocktail Mixing Glass Set, 24 oz", "B07Q5BHS5D"),
  "item-5": ("JoyJolt Sidney Double Old Fashioned Glasses, Set of 4", "B0FSNGQNHN"),
  "item-6": ("Godinger Champagne Coupe Glasses", "B07JVJ3R4P"),
  "item-7": ("Tovolo King Cube 2 Inch Ice Tray with Lid", "B0846LZ59M"),
  "item-8": ("OXO Good Grips Double Wall Ice Bucket with Tongs and Garnish Tray", "B016BA0A3Y"),
  "item-9": ("Chef'n FreshForce Handheld Citrus Juicer", "B002XOB0P0"),
 },
 "holiday-party-outfits-for-men": {
  "item-1": ("WEEN CHARM Velvet Blazer, Slim Fit, Green", "B07WG5ST32"),
  "item-2": ("Amazon Essentials Soft Touch Cotton Blend Turtleneck", "B08617NZ3Q"),
  "item-3": ("Van Heusen Slim Fit Flex Collar Stretch Dress Shirt", "B074QV4BFK"),
  "item-4": ("WANDM Knit Tie, Square End, Navy", "B07N7DQZRB"),
  "item-5": ("SAOL Aran Cable Shawl-Collar Cardigan", "B07K8XMWW1"),
  "item-6": ("Weatherproof Vintage Fair Isle Crew Neck Sweater", "B08QRLYMTM"),
  "item-7": ("Dockers Slim Fit Signature Khaki Lux Cotton Stretch, Black", "B077PQVR4K"),
  "item-8": ("G.H. Bass Larson Weejuns Penny Loafer", "B07T89XSJG"),
  "item-9": ("Timex Weekender 38mm Watch, Leather Strap", "B071KWGY4P"),
 },
 "last-minute-gifts-for-men-under-50": {
  "item-1": ("YETI Rambler 20 oz Tumbler, Graphite", "B086SM9DRW"),
  "item-2": ("Carhartt Knit Cuffed Beanie (A18)", "B0CPTDQPL1"),
  "item-3": ("Gerber Suspension NXT 15-in-1 Multi-Tool", "B07DD69QN3"),
  "item-4": ("Mixology Whiskey Glass and Stones Gift Set", "B08F5HHJ4G"),
  "item-5": ("Anker Nano Power Bank, 10,000mAh 30W", "B0C9CPK4GL"),
  "item-6": ("Lodge 12\" Cast Iron Skillet", "B00006JSUB"),
  "item-7": ("Chess Armory 15\" Wooden Chess Set", "B01256V578"),
  "item-8": ("Nautica Voyage Eau de Toilette", "B000P22TIY"),
  "item-9": ("HLC Leather Toiletry Bag", "B0CCZR6KBW"),
  "item-10": ("Carhartt K87 Heavyweight Pocket Tee", "B01BXGKIJM"),
 },
 "five-minute-grooming-routine": {
  "item-1": ("CeraVe Foaming Facial Cleanser", "B01N1LL62W"),
  "item-2": ("CeraVe AM Facial Moisturizing Lotion SPF 30", "B00F97FHAW"),
  "item-3": ("Philips Norelco Multigroom 7000", "B0BQN7TMFS"),
  "item-4": ("American Crew Fiber (matte hold)", "B0BQCTF5BW"),
  "item-5": ("Nautica Voyage Eau de Toilette", "B000P22TIY"),
  "extra":  ("HLC Leather Toiletry Bag", "B0CCZR6KBW"),
 },
 "game-night-setup": {
  "item-1": ("Govee Warm White LED Strip Lights, 16.4 ft", "B07XGKX327"),
  "item-2": ("COSCO 34\" Folding Card Table", "B00SOWJS9K"),
  "item-3": ("True Galvanized Beverage Tub, 6.3 gal", "B09GW71HLR"),
  "item-4": ("Royal Craft Wood Bamboo Serving Board", "B0723B35QQ"),
  "item-5": ("300-Chip Poker Set in Aluminum Case", "B003GY7W3K"),
  "item-6": ("JBL Flip 6 Bluetooth Speaker", "B09GJZKQ3K"),
 },
 "offline-hobbies-for-men": {
  "item-1": ("Kodak Ektar H35 Half Frame Film Camera", "B0B1J582SJ"),
  "item-2": ("Lodge 12\" Cast Iron Skillet", "B00006JSUB"),
  "item-3": ("Black Diamond Mojo Chalk Bag", "B09XWQLH3M"),
  "item-4": ("Victrola Eastwood Record Player with Speakers", "B09C1ZK5V6"),
  "item-5": ("KAKURI Japanese Woodworking Starter Kit", "B0CN8MK9DF"),
  "item-6": ("Chess Armory 15\" Wooden Chess Set", "B01256V578"),
  "item-7": ("Thousand Heritage Bike Helmet", "B01MZ616DK"),
 },
 "winter-capsule-wardrobe-men": {
  "item-1": ("Amazon Essentials Wool Blend Topcoat", "B0FF6B2XFF"),
  "item-2": ("Dickies Tradebuilt Canvas Chore Coat", "B0C5BDY3V4"),
  "item-3": ("Kallspin Chunky Cable Knit Crewneck", "B0FHWJ6P26"),
  "item-4": ("Kallspin 100% Merino Quarter-Zip", "B0HF3WRS1P"),
  "item-5": ("Amazon Essentials Stretch Oxford Shirt", "B09QX18QCC"),
  "item-6": ("Carhartt K87 Heavyweight Pocket Tee", "B01BXGKIJM"),
  "item-7": ("Levi's 505 Regular Fit Jeans, Rinse", "B0018OFIT0"),
  "item-8": ("label.m Charcoal Wool Dress Trousers", "B07TDK9BHJ"),
  "item-9": ("Clarks Desert Chelsea Boot, Dark Brown Suede", "B0DS6MTGCJ"),
  "item-10": ("adidas Originals Stan Smith, Triple White", "B01DEDTZ28"),
 },
}

def pick(slug, pid):
    return (PICKS.get(slug) or {}).get(pid)

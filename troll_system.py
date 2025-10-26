"""
Food Wars: The Chaotic Kitchen - Troll & Absurd Game System
Where food classification meets chaos and memes
"""

import random
from datetime import datetime

class TrollSystem:
    """Absurd, chaotic, and hilarious game mechanics"""

    # Absurd Achievements (Meme Edition)
    TROLL_ACHIEVEMENTS = {
        # Cursed Discoveries
        'what_is_this': {
            'name': '...What Even Is This? 🤨',
            'description': 'Scan something with less than 30% confidence',
            'xp': 69,
            'emoji': '🤨',
            'rarity': 'cursed'
        },
        'ai_confused': {
            'name': 'AI.exe Has Stopped Working',
            'description': 'AI gave you 5 completely different results',
            'xp': 420,
            'emoji': '🤖💀',
            'rarity': 'legendary'
        },
        'not_food': {
            'name': 'That\'s Not Food, Bro',
            'description': 'Scan your pet, phone, or literally anything but food',
            'xp': 100,
            'emoji': '🐕📱',
            'rarity': 'epic'
        },

        # Time-Based Chaos
        'midnight_snacker': {
            'name': '3 AM Who Dis? 🌙',
            'description': 'Scan food at 3 AM (the cursed hour)',
            'xp': 333,
            'emoji': '🕒👻',
            'rarity': 'epic'
        },
        'breakfast_criminal': {
            'name': 'Breakfast for Dinner Criminal',
            'description': 'Scan breakfast food after 8 PM',
            'xp': 150,
            'emoji': '🥞🚔',
            'rarity': 'rare'
        },
        'speed_demon': {
            'name': 'Speed Running Life',
            'description': 'Scan 10 foods in 2 minutes. Why tho?',
            'xp': 250,
            'emoji': '⚡😤',
            'rarity': 'epic'
        },

        # Food Crimes
        'pizza_criminal': {
            'name': 'Pineapple Pizza Detected 🍕🍍',
            'description': 'You monster. You absolute monster.',
            'xp': 666,
            'emoji': '😈',
            'rarity': 'cursed'
        },
        'cereal_killer': {
            'name': 'Cereal Killer',
            'description': 'Milk first? Jail. Straight to jail.',
            'xp': 200,
            'emoji': '🥛💀',
            'rarity': 'rare'
        },
        'soggy_fries': {
            'name': 'Cold Fries Enjoyer',
            'description': 'Found cold/soggy fries. Questionable life choices.',
            'xp': 50,
            'emoji': '🍟😔',
            'rarity': 'common'
        },

        # Obsession Levels
        'touch_grass': {
            'name': 'Touch Grass Challenge Failed',
            'description': 'Scanned 100 foods in one day. Go outside.',
            'xp': 1000,
            'emoji': '🌱❌',
            'rarity': 'legendary'
        },
        'no_life': {
            'name': 'Professional Food Scanner',
            'description': '1000 total scans. This is your life now.',
            'xp': 9999,
            'emoji': '🎮💀',
            'rarity': 'legendary'
        },
        'addicted': {
            'name': 'Certified Food Addict',
            'description': '365 day streak. Seek help.',
            'xp': 36500,
            'emoji': '💊',
            'rarity': 'legendary'
        },

        # Meme Culture
        'ratio': {
            'name': 'Ratio + L + Bozo',
            'description': 'Your food got ratio\'d by the AI',
            'xp': 123,
            'emoji': '📊💀',
            'rarity': 'rare'
        },
        'based': {
            'name': 'Based Food Opinion',
            'description': 'Found a legendary food. Absolutely based.',
            'xp': 500,
            'emoji': '😎🔥',
            'rarity': 'legendary'
        },
        'sus': {
            'name': 'That\'s Kinda Sus Ngl',
            'description': 'Food looks suspicious. Imposter detected.',
            'xp': 69,
            'emoji': '🤨📮',
            'rarity': 'rare'
        },
        'sheesh': {
            'name': 'Sheeeesh 🥶',
            'description': 'That food hit different fr fr no cap',
            'xp': 200,
            'emoji': '🥶💯',
            'rarity': 'epic'
        },

        # Anti-Achievements (Failure Badges)
        'skill_issue': {
            'name': 'Skill Issue Detected',
            'description': 'Failed to upload image 5 times',
            'xp': -50,
            'emoji': '🤡',
            'rarity': 'cursed'
        },
        'broke_streak': {
            'name': 'Streak Breaker 💔',
            'description': 'Lost a 30+ day streak. Pain.',
            'xp': -300,
            'emoji': '💔😭',
            'rarity': 'cursed'
        },
        'gave_up': {
            'name': 'I Give Up',
            'description': 'Closed the app after seeing results',
            'xp': 0,
            'emoji': '🏳️',
            'rarity': 'common'
        },

        # Easter Eggs
        'developer': {
            'name': 'Hello Developer 👋',
            'description': 'Found the secret developer easter egg',
            'xp': 1337,
            'emoji': '💻',
            'rarity': 'legendary'
        },
        'matrix': {
            'name': 'I Know Kung Food',
            'description': 'Follow the white rabbit... or white rice?',
            'xp': 999,
            'emoji': '🥋🍚',
            'rarity': 'legendary'
        },
        'stonks': {
            'name': 'Stonks 📈',
            'description': 'Earned 10000+ XP in one scan (HOW?)',
            'xp': 42069,
            'emoji': '📈',
            'rarity': 'legendary'
        }
    }

    # AI Roasts & Compliments
    ROASTS = [
        "That's food? I was convinced it was a crime scene. 💀",
        "Gordon Ramsay would have a heart attack looking at this.",
        "I've seen better food in a gas station bathroom.",
        "Congratulations, you've discovered a new form of punishment.",
        "This looks like it was cooked by someone who hates you.",
        "I'm calling the food police. This is illegal in 47 countries.",
        "Your microwave called. It wants a divorce.",
        "This is what happens when you let intrusive thoughts win.",
        "I need therapy after analyzing this image.",
        "Delete this. Delete your account. Delete yourself.",
        "This food is a cry for help.",
        "I'm going to pretend I didn't see this.",
        "Your cooking skills are a paid actor.",
        "This violates the Geneva Convention.",
        "I'm reporting this to the FBI.",
    ]

    COMPLIMENTS = [
        "Okay, this actually looks bussin fr fr. 😤",
        "Gordon Ramsay would probably only insult you twice.",
        "Finally, some good f***ing food. ⭐",
        "This is giving main character energy. 🔥",
        "I'm not crying, you're crying. This looks amazing. 😭",
        "Marry me and cook this every day.",
        "This food is so good it needs its own Instagram account.",
        "Michelin star when??? 🌟",
        "I would risk it all for a bite of this.",
        "This is what angels eat in heaven.",
        "Your ancestors are smiling down on this meal.",
        "Food Wars main character arc right here.",
        "This could end world hunger (by making everyone jealous).",
        "I'm changing my major to whatever makes this.",
        "This food just cured my depression temporarily.",
    ]

    MEDIUM_REACTIONS = [
        "It's giving... something. I'm not sure what. 🤨",
        "This is food, I guess. Technically.",
        "Your food is mid, just like your playlist.",
        "I've seen worse. I've seen better. It exists.",
        "This is the Switzerland of food - neutral.",
        "Your food said 'I'm just here so I don't get fined.'",
        "This food is like a Marvel movie - mid but popular.",
        "It's not bad, it's just... disappointing.",
        "This food has the energy of a Monday morning.",
        "I'm confused, concerned, and slightly curious.",
    ]

    # Random Chaos Events (10% chance each scan)
    CHAOS_EVENTS = [
        {
            'name': '🎲 Chaos Multiplier!',
            'description': 'XP x5 for this scan! The RNG gods smiled upon you!',
            'effect': 'xp_multiply',
            'value': 5.0
        },
        {
            'name': '💀 Cursed Scan',
            'description': 'You scanned cursed food. Lose 50 XP but gain a special badge.',
            'effect': 'xp_penalty',
            'value': -50
        },
        {
            'name': '✨ Shiny Food Appeared!',
            'description': 'This food is SHINY! Automatic legendary rarity!',
            'effect': 'force_legendary',
            'value': None
        },
        {
            'name': '🎰 Slot Machine Time!',
            'description': 'Random XP between -100 and +500!',
            'effect': 'random_xp',
            'value': None
        },
        {
            'name': '🔄 Uno Reverse Card',
            'description': 'Your rarity got reversed! Common becomes Legendary!',
            'effect': 'reverse_rarity',
            'value': None
        },
        {
            'name': '⚡ Lightning Round!',
            'description': 'Next 3 scans give double XP!',
            'effect': 'buff',
            'value': 'double_xp_3'
        },
        {
            'name': '🎪 Clown Mode Activated',
            'description': 'Everything is now a joke. Confidence means nothing.',
            'effect': 'troll_mode',
            'value': None
        },
        {
            'name': '🍀 Lucky Break!',
            'description': 'Instant level up! No questions asked!',
            'effect': 'instant_level',
            'value': 1
        },
        {
            'name': '👻 Ghost Kitchen',
            'description': 'Your food disappeared. Scan again for free!',
            'effect': 'free_scan',
            'value': None
        },
        {
            'name': '🎁 Mystery Box!',
            'description': 'You found a mystery box! Get 3 random achievements!',
            'effect': 'achievement_bomb',
            'value': 3
        }
    ]

    # Food Name Trolls (AI renames your food)
    FOOD_RENAMES = {
        'pizza': [
            'Round Italian Bread With Toppings',
            'Tomato Cheese Disc',
            'Italian Hot Pocket',
            'Regret Circle (if pineapple)',
        ],
        'burger': [
            'Meat Between Two Breads',
            'Deconstructed Sandwich',
            'Heart Attack Speedrun Any%',
            'American Health Crisis',
        ],
        'sushi': [
            'Raw Fish Anxiety',
            'Rice With Extra Steps',
            'Japanese Trust Exercise',
            'Wasabi Regret Delivery System',
        ],
        'salad': [
            'Rabbit Food',
            'Sad Leaves',
            'Food\'s Food',
            'Depression Bowl',
        ],
        'coffee': [
            'Bean Juice',
            'Adult Energy Potion',
            'Liquid Anxiety',
            'Hot Brown Morning Potion',
        ]
    }

    # Streak Milestones (Troll Edition)
    STREAK_MILESTONES = {
        1: "Day 1: The journey begins... you fool.",
        3: "Day 3: Still going? Impressive... or concerning.",
        7: "Week 1: You survived a week. Congrats, I guess.",
        14: "Day 14: Two weeks. This is getting serious.",
        30: "MONTH 1: Touch grass. Please. We're worried.",
        69: "Day 69: Nice. 😏",
        100: "Day 100: You need an intervention.",
        365: "YEAR 1: This is your life now. No turning back.",
        420: "Day 420: Blaze it? More like scan it. 🌿",
        666: "Day 666: The devil called. Even he's concerned.",
        1000: "Day 1000: You're a legend. A concerning legend.",
    }

    @staticmethod
    def get_ai_reaction(confidence: float) -> str:
        """Get a troll AI reaction based on confidence"""
        if confidence >= 0.90:
            return random.choice(TrollSystem.COMPLIMENTS)
        elif confidence >= 0.70:
            return random.choice(TrollSystem.MEDIUM_REACTIONS)
        else:
            return random.choice(TrollSystem.ROASTS)

    @staticmethod
    def trigger_chaos_event() -> dict:
        """10% chance to trigger a random chaos event"""
        if random.random() < 0.10:  # 10% chance
            return random.choice(TrollSystem.CHAOS_EVENTS)
        return None

    @staticmethod
    def check_time_based_achievement(hour: int) -> str:
        """Check for time-based troll achievements"""
        if hour == 3:
            return 'midnight_snacker'
        elif hour >= 20 and hour <= 23:
            # Check if it's breakfast food (would need food name)
            return 'breakfast_criminal'
        return None

    @staticmethod
    def troll_food_name(food_name: str) -> str:
        """Rename food with troll names"""
        food_lower = food_name.lower()

        for key, renames in TrollSystem.FOOD_RENAMES.items():
            if key in food_lower:
                return random.choice(renames)

        # Random generic trolls
        generic_trolls = [
            f"{food_name} (Probably)",
            f"What You Call '{food_name}'",
            f"Alleged {food_name}",
            f"{food_name} (Citation Needed)",
            f"'{food_name}' - Press X to Doubt",
        ]

        if random.random() < 0.20:  # 20% chance
            return random.choice(generic_trolls)

        return food_name

    @staticmethod
    def get_streak_milestone_message(streak: int) -> str:
        """Get troll message for streak milestones"""
        if streak in TrollSystem.STREAK_MILESTONES:
            return TrollSystem.STREAK_MILESTONES[streak]
        return None

    @staticmethod
    def check_troll_achievements(scan_data: dict, user_stats: dict) -> list:
        """Check for troll achievement unlocks"""
        unlocked = []

        confidence = scan_data.get('confidence', 1.0)
        food_name = scan_data.get('food_name', '').lower()

        # Low confidence
        if confidence < 0.30:
            unlocked.append('what_is_this')

        # Time-based
        hour = datetime.now().hour
        if hour == 3:
            unlocked.append('midnight_snacker')

        # Pizza crimes
        if 'pineapple' in food_name and 'pizza' in food_name:
            unlocked.append('pizza_criminal')

        # Scan count based
        total_scans = user_stats.get('total_scans', 0)
        if total_scans == 1000:
            unlocked.append('no_life')

        # Streak based
        streak = user_stats.get('streak_days', 0)
        if streak == 365:
            unlocked.append('addicted')

        return unlocked

    @staticmethod
    def generate_meme_caption(food_name: str, confidence: float, reaction: str) -> str:
        """Generate shareable meme caption"""
        templates = [
            f"POV: You asked me what I'm eating\nMe: {food_name}\nAI: {reaction}",
            f"Nobody:\nAbsolutely nobody:\nFood AI: '{reaction}'\nMe with my {food_name}: 😐",
            f"When you scan your {food_name}:\nExpectation: 'Looks delicious!'\nReality: {reaction}",
            f"My {food_name}: exists\nAI: {reaction}\nMe: 💀",
            f"Food AI roasting my {food_name} ({confidence*100:.0f}% confidence):\n\n'{reaction}'\n\nI can't even—",
        ]

        return random.choice(templates)

    @staticmethod
    def calculate_chaos_xp(base_xp: int, chaos_event: dict) -> int:
        """Calculate XP with chaos modifiers"""
        if not chaos_event:
            return base_xp

        effect = chaos_event.get('effect')

        if effect == 'xp_multiply':
            return int(base_xp * chaos_event['value'])
        elif effect == 'xp_penalty':
            return max(0, base_xp + chaos_event['value'])
        elif effect == 'random_xp':
            return base_xp + random.randint(-100, 500)
        else:
            return base_xp

    @staticmethod
    def get_viral_share_text(food_name: str, confidence: float, xp: int, rarity: str) -> str:
        """Generate viral-worthy share text"""
        emojis = {
            'common': '⚪',
            'rare': '🔵',
            'epic': '🟣',
            'legendary': '🟡',
            'cursed': '💀'
        }

        rarity_emoji = emojis.get(rarity, '⚪')

        texts = [
            f"🎮 FOOD WARS UPDATE 🎮\n\nJust scanned: {food_name}\nRarity: {rarity_emoji} {rarity.upper()}\nConfidence: {confidence*100:.1f}%\nXP Earned: +{xp}\n\nGet rekt noobs 😎",

            f"YO I JUST FOUND A {rarity.upper()} {food_name}! {rarity_emoji}\n\n{confidence*100:.0f}% confidence\n+{xp} XP\n\nTouch grass? Nah, I'm grinding 💯",

            f"No one:\nAbsolutely no one:\nMe: *scans {food_name}*\nGame: {rarity_emoji} {rarity.upper()} RARITY\nAlso me: SHEEEESH 🥶💯",

            f"Breaking News: Local person discovers {rarity} {food_name}\nXP gained: {xp}\nTouching grass status: Not planned\n\nThis is fine. 🔥",
        ]

        return random.choice(texts)

    @staticmethod
    def get_failure_message() -> str:
        """Get funny failure message"""
        messages = [
            "Task failed successfully. 💀",
            "Error 404: Skill not found.",
            "You tried. That's what matters. (Not really)",
            "L + Ratio + Skill Issue",
            "Achievement Unlocked: You Played Yourself 🤡",
            "Congratulations, you failed upwards.",
            "This is why we can't have nice things.",
            "Your cooking and gaming skills match - both questionable.",
            "The app didn't crash, your dreams did.",
            "Even the AI is disappointed.",
        ]

        return random.choice(messages)


# Integration function
def process_troll_scan(scan_result: dict, user_stats: dict) -> dict:
    """Process scan with troll system additions"""

    # Get AI reaction
    reaction = TrollSystem.get_ai_reaction(scan_result['confidence'])

    # Trigger chaos?
    chaos_event = TrollSystem.trigger_chaos_event()

    # Troll the food name (20% chance)
    original_name = scan_result['food_name']
    trolled_name = TrollSystem.troll_food_name(original_name)

    # Check troll achievements
    troll_achievements = TrollSystem.check_troll_achievements(scan_result, user_stats)

    # Calculate chaos XP
    base_xp = scan_result.get('xp_earned', 0)
    chaos_xp = TrollSystem.calculate_chaos_xp(base_xp, chaos_event)

    # Generate meme caption
    meme_caption = TrollSystem.generate_meme_caption(original_name, scan_result['confidence'], reaction)

    # Get streak message
    streak_message = TrollSystem.get_streak_milestone_message(user_stats.get('streak_days', 0))

    # Generate viral share text
    viral_text = TrollSystem.get_viral_share_text(
        original_name,
        scan_result['confidence'],
        chaos_xp,
        scan_result.get('rarity', 'common')
    )

    return {
        'ai_reaction': reaction,
        'chaos_event': chaos_event,
        'trolled_name': trolled_name,
        'original_name': original_name,
        'troll_achievements': troll_achievements,
        'chaos_xp': chaos_xp,
        'base_xp': base_xp,
        'meme_caption': meme_caption,
        'streak_message': streak_message,
        'viral_share_text': viral_text
    }

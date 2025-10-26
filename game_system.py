"""
Food Quest: Global Cuisine Adventure - Game System
Gamification engine for food classifier application
"""

import sqlite3
import json
import time
from datetime import datetime, timedelta
from typing import Dict, List, Tuple, Optional
import random

class FoodQuestGame:
    """Main game system managing all gamification features"""

    # World Map - 8 Cuisine Regions
    REGIONS = {
        'italy': {'name': 'Italy', 'emoji': '🇮🇹', 'unlock_level': 1},
        'japan': {'name': 'Japan', 'emoji': '🇯🇵', 'unlock_level': 5},
        'mexico': {'name': 'Mexico', 'emoji': '🇲🇽', 'unlock_level': 10},
        'india': {'name': 'India', 'emoji': '🇮🇳', 'unlock_level': 15},
        'france': {'name': 'France', 'emoji': '🇫🇷', 'unlock_level': 20},
        'china': {'name': 'China', 'emoji': '🇨🇳', 'unlock_level': 25},
        'middle_east': {'name': 'Middle East', 'emoji': '🕌', 'unlock_level': 30},
        'usa': {'name': 'USA', 'emoji': '🇺🇸', 'unlock_level': 35}
    }

    # Food Rarity System (based on confidence and frequency)
    RARITY_TIERS = {
        'common': {'name': 'Common', 'emoji': '⚪', 'xp_multiplier': 1.0, 'color': '#B0BEC5'},
        'rare': {'name': 'Rare', 'emoji': '🔵', 'xp_multiplier': 1.5, 'color': '#42A5F5'},
        'epic': {'name': 'Epic', 'emoji': '🟣', 'xp_multiplier': 2.0, 'color': '#AB47BC'},
        'legendary': {'name': 'Legendary', 'emoji': '🟡', 'xp_multiplier': 3.0, 'color': '#FFD700'}
    }

    # Achievement Definitions
    ACHIEVEMENTS = {
        # Discovery Achievements
        'first_scan': {'name': 'First Bite', 'description': 'Scan your first food', 'xp': 50, 'emoji': '🍽️'},
        'scan_10': {'name': 'Food Explorer', 'description': 'Scan 10 foods', 'xp': 100, 'emoji': '🔍'},
        'scan_50': {'name': 'Culinary Tourist', 'description': 'Scan 50 foods', 'xp': 500, 'emoji': '✈️'},
        'scan_100': {'name': 'Food Hunter', 'description': 'Scan 100 foods', 'xp': 1000, 'emoji': '🎯'},
        'scan_500': {'name': 'Master Chef', 'description': 'Scan 500 foods', 'xp': 5000, 'emoji': '👨‍🍳'},

        # Region Achievements
        'italy_master': {'name': 'Pizza Perfectionist', 'description': 'Discover 20 Italian dishes', 'xp': 300, 'emoji': '🍕'},
        'japan_master': {'name': 'Sushi Sensei', 'description': 'Discover 20 Japanese dishes', 'xp': 300, 'emoji': '🍣'},
        'mexico_master': {'name': 'Taco Legend', 'description': 'Discover 20 Mexican dishes', 'xp': 300, 'emoji': '🌮'},
        'india_master': {'name': 'Curry Champion', 'description': 'Discover 20 Indian dishes', 'xp': 300, 'emoji': '🍛'},
        'france_master': {'name': 'Croissant Connoisseur', 'description': 'Discover 20 French dishes', 'xp': 300, 'emoji': '🥐'},
        'china_master': {'name': 'Dim Sum Dragon', 'description': 'Discover 20 Chinese dishes', 'xp': 300, 'emoji': '🥟'},
        'middle_east_master': {'name': 'Kebab King', 'description': 'Discover 20 Middle Eastern dishes', 'xp': 300, 'emoji': '🥙'},
        'usa_master': {'name': 'Burger Baron', 'description': 'Discover 20 American dishes', 'xp': 300, 'emoji': '🍔'},

        # Rarity Achievements
        'rare_hunter': {'name': 'Rare Hunter', 'description': 'Find 10 rare foods', 'xp': 200, 'emoji': '🔵'},
        'epic_collector': {'name': 'Epic Collector', 'description': 'Find 5 epic foods', 'xp': 500, 'emoji': '🟣'},
        'legendary_master': {'name': 'Legendary Master', 'description': 'Find 1 legendary food', 'xp': 1000, 'emoji': '🟡'},

        # Streak Achievements
        'streak_3': {'name': 'Committed Foodie', 'description': '3 day streak', 'xp': 100, 'emoji': '🔥'},
        'streak_7': {'name': 'Weekly Warrior', 'description': '7 day streak', 'xp': 300, 'emoji': '⚡'},
        'streak_30': {'name': 'Food Addict', 'description': '30 day streak', 'xp': 1000, 'emoji': '💎'},

        # Confidence Achievements
        'perfect_10': {'name': 'Perfect Detection', 'description': 'Get 10 scans with >95% confidence', 'xp': 250, 'emoji': '💯'},
        'accuracy_expert': {'name': 'Accuracy Expert', 'description': 'Get 50 scans with >90% confidence', 'xp': 500, 'emoji': '🎯'},

        # Speed Achievements
        'speed_demon': {'name': 'Speed Demon', 'description': 'Scan 10 foods in 5 minutes', 'xp': 400, 'emoji': '⚡'},

        # Collection Achievements
        'collector_novice': {'name': 'Novice Collector', 'description': 'Collect 50 unique foods', 'xp': 300, 'emoji': '📦'},
        'collector_expert': {'name': 'Expert Collector', 'description': 'Collect 100 unique foods', 'xp': 700, 'emoji': '📚'},
        'collector_master': {'name': 'Master Collector', 'description': 'Collect 200 unique foods', 'xp': 1500, 'emoji': '🏆'},
        'gotta_catch_em_all': {'name': 'Gotta Eat \'Em All!', 'description': 'Collect 500 unique foods', 'xp': 5000, 'emoji': '🌟'},

        # Fun Achievements
        'night_owl': {'name': 'Night Owl', 'description': 'Scan food between 12 AM - 5 AM', 'xp': 100, 'emoji': '🦉'},
        'early_bird': {'name': 'Early Bird', 'description': 'Scan food between 5 AM - 7 AM', 'xp': 100, 'emoji': '🐦'},
        'weekend_warrior': {'name': 'Weekend Warrior', 'description': 'Scan 20 foods on weekend', 'xp': 200, 'emoji': '🎊'},
    }

    def __init__(self, db_path='game_data.db'):
        """Initialize game system and database"""
        self.db_path = db_path
        self.init_database()

    def init_database(self):
        """Create database tables for game system"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        # Users table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS users (
                user_id TEXT PRIMARY KEY,
                username TEXT UNIQUE NOT NULL,
                level INTEGER DEFAULT 1,
                xp INTEGER DEFAULT 0,
                total_scans INTEGER DEFAULT 0,
                streak_days INTEGER DEFAULT 0,
                last_scan_date TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')

        # Food collection table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS food_collection (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id TEXT,
                food_name TEXT,
                food_id INTEGER,
                rarity TEXT,
                confidence REAL,
                region TEXT,
                first_found_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                times_found INTEGER DEFAULT 1,
                FOREIGN KEY (user_id) REFERENCES users(user_id)
            )
        ''')

        # Achievements table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS user_achievements (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id TEXT,
                achievement_key TEXT,
                unlocked_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(user_id),
                UNIQUE(user_id, achievement_key)
            )
        ''')

        # Scan history table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS scan_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id TEXT,
                food_name TEXT,
                confidence REAL,
                xp_earned INTEGER,
                rarity TEXT,
                region TEXT,
                scanned_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(user_id)
            )
        ''')

        # Daily challenges table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS daily_challenges (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id TEXT,
                challenge_type TEXT,
                challenge_data TEXT,
                progress INTEGER DEFAULT 0,
                target INTEGER,
                completed INTEGER DEFAULT 0,
                reward_xp INTEGER,
                date TEXT,
                FOREIGN KEY (user_id) REFERENCES users(user_id)
            )
        ''')

        # Leaderboard table (for battle mode)
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS battle_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                player1_id TEXT,
                player2_id TEXT,
                winner_id TEXT,
                battle_type TEXT,
                score_p1 INTEGER,
                score_p2 INTEGER,
                played_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (player1_id) REFERENCES users(user_id),
                FOREIGN KEY (player2_id) REFERENCES users(user_id)
            )
        ''')

        conn.commit()
        conn.close()

    def create_user(self, username: str) -> str:
        """Create a new user and return user_id"""
        import uuid
        user_id = str(uuid.uuid4())

        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        try:
            cursor.execute(
                'INSERT INTO users (user_id, username) VALUES (?, ?)',
                (user_id, username)
            )
            conn.commit()

            # Create initial daily challenges
            self._generate_daily_challenges(user_id)

            return user_id
        except sqlite3.IntegrityError:
            return None
        finally:
            conn.close()

    def get_user_stats(self, user_id: str) -> Dict:
        """Get complete user statistics"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        # Basic stats
        cursor.execute('SELECT * FROM users WHERE user_id = ?', (user_id,))
        user = cursor.fetchone()

        if not user:
            conn.close()
            return None

        # Achievement count
        cursor.execute('SELECT COUNT(*) FROM user_achievements WHERE user_id = ?', (user_id,))
        achievement_count = cursor.fetchone()[0]

        # Unique foods collected
        cursor.execute('SELECT COUNT(DISTINCT food_id) FROM food_collection WHERE user_id = ?', (user_id,))
        unique_foods = cursor.fetchone()[0]

        # Region progress
        cursor.execute('''
            SELECT region, COUNT(DISTINCT food_id)
            FROM food_collection
            WHERE user_id = ?
            GROUP BY region
        ''', (user_id,))
        region_progress = dict(cursor.fetchall())

        conn.close()

        return {
            'user_id': user[0],
            'username': user[1],
            'level': user[2],
            'xp': user[3],
            'total_scans': user[4],
            'streak_days': user[5],
            'achievements_unlocked': achievement_count,
            'unique_foods_collected': unique_foods,
            'region_progress': region_progress,
            'xp_to_next_level': self._calculate_xp_for_next_level(user[2]),
            'current_rank': self._get_user_rank(user_id)
        }

    def process_food_scan(self, user_id: str, food_name: str, food_id: int, confidence: float) -> Dict:
        """Process a food scan and return game rewards"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        # Determine rarity based on confidence and randomness
        rarity = self._calculate_rarity(confidence)

        # Determine region (simplified - in production use ML model)
        region = self._determine_region(food_name)

        # Calculate XP
        base_xp = 10
        confidence_bonus = int(confidence * 10)
        rarity_multiplier = self.RARITY_TIERS[rarity]['xp_multiplier']
        xp_earned = int((base_xp + confidence_bonus) * rarity_multiplier)

        # Check if this is a new food for the user
        cursor.execute(
            'SELECT times_found FROM food_collection WHERE user_id = ? AND food_id = ?',
            (user_id, food_id)
        )
        existing = cursor.fetchone()

        is_new = existing is None
        new_food_bonus = 50 if is_new else 0
        xp_earned += new_food_bonus

        # Update or insert food collection
        if existing:
            cursor.execute(
                'UPDATE food_collection SET times_found = times_found + 1 WHERE user_id = ? AND food_id = ?',
                (user_id, food_id)
            )
        else:
            cursor.execute(
                'INSERT INTO food_collection (user_id, food_name, food_id, rarity, confidence, region) VALUES (?, ?, ?, ?, ?, ?)',
                (user_id, food_name, food_id, rarity, confidence, region)
            )

        # Update user stats
        cursor.execute(
            'UPDATE users SET xp = xp + ?, total_scans = total_scans + 1, last_scan_date = ? WHERE user_id = ?',
            (xp_earned, datetime.now().isoformat(), user_id)
        )

        # Check for level up
        cursor.execute('SELECT level, xp FROM users WHERE user_id = ?', (user_id,))
        current_level, current_xp = cursor.fetchone()
        new_level, leveled_up = self._check_level_up(current_level, current_xp)

        if leveled_up:
            cursor.execute('UPDATE users SET level = ? WHERE user_id = ?', (new_level, user_id))

        # Add to scan history
        cursor.execute(
            'INSERT INTO scan_history (user_id, food_name, confidence, xp_earned, rarity, region) VALUES (?, ?, ?, ?, ?, ?)',
            (user_id, food_name, confidence, xp_earned, rarity, region)
        )

        # Update streak
        streak_updated = self._update_streak(user_id, cursor)

        # Check achievements
        new_achievements = self._check_achievements(user_id, cursor)

        # Update daily challenges
        challenge_progress = self._update_challenges(user_id, cursor)

        conn.commit()
        conn.close()

        return {
            'xp_earned': xp_earned,
            'rarity': rarity,
            'region': region,
            'is_new_food': is_new,
            'leveled_up': leveled_up,
            'new_level': new_level if leveled_up else current_level,
            'new_achievements': new_achievements,
            'challenge_progress': challenge_progress,
            'streak_bonus': streak_updated
        }

    def _calculate_rarity(self, confidence: float) -> str:
        """Calculate food rarity based on confidence and randomness"""
        # High confidence = higher chance of rarity
        rand = random.random()

        if confidence >= 0.95:
            if rand < 0.05:  # 5% chance
                return 'legendary'
            elif rand < 0.20:  # 15% chance
                return 'epic'
            elif rand < 0.50:  # 30% chance
                return 'rare'
            else:
                return 'common'
        elif confidence >= 0.85:
            if rand < 0.02:  # 2% chance
                return 'legendary'
            elif rand < 0.10:  # 8% chance
                return 'epic'
            elif rand < 0.35:  # 25% chance
                return 'rare'
            else:
                return 'common'
        elif confidence >= 0.70:
            if rand < 0.15:  # 15% chance
                return 'rare'
            else:
                return 'common'
        else:
            return 'common'

    def _determine_region(self, food_name: str) -> str:
        """Determine region based on food name (simplified)"""
        food_lower = food_name.lower()

        # Italian
        if any(word in food_lower for word in ['pizza', 'pasta', 'risotto', 'lasagna', 'tiramisu', 'gelato', 'bruschetta']):
            return 'italy'

        # Japanese
        elif any(word in food_lower for word in ['sushi', 'ramen', 'tempura', 'sashimi', 'udon', 'miso', 'teriyaki', 'sake']):
            return 'japan'

        # Mexican
        elif any(word in food_lower for word in ['taco', 'burrito', 'enchilada', 'guacamole', 'salsa', 'quesadilla', 'nachos']):
            return 'mexico'

        # Indian
        elif any(word in food_lower for word in ['curry', 'biryani', 'naan', 'tandoori', 'samosa', 'chai', 'masala']):
            return 'india'

        # French
        elif any(word in food_lower for word in ['croissant', 'baguette', 'crepe', 'souffle', 'macaron', 'quiche', 'ratatouille']):
            return 'france'

        # Chinese
        elif any(word in food_lower for word in ['dumpling', 'dim sum', 'fried rice', 'chow mein', 'spring roll', 'wonton', 'bao']):
            return 'china'

        # Middle Eastern
        elif any(word in food_lower for word in ['kebab', 'falafel', 'hummus', 'shawarma', 'baklava', 'pita']):
            return 'middle_east'

        # American
        elif any(word in food_lower for word in ['burger', 'hot dog', 'bbq', 'steak', 'wings', 'fries', 'donut']):
            return 'usa'

        else:
            return 'international'

    def _calculate_xp_for_next_level(self, current_level: int) -> int:
        """Calculate XP needed for next level"""
        return int(100 * (1.5 ** (current_level - 1)))

    def _check_level_up(self, current_level: int, current_xp: int) -> Tuple[int, bool]:
        """Check if user leveled up and return new level"""
        xp_needed = self._calculate_xp_for_next_level(current_level)

        if current_xp >= xp_needed:
            return current_level + 1, True
        return current_level, False

    def _update_streak(self, user_id: str, cursor) -> bool:
        """Update user's streak and return if bonus was applied"""
        cursor.execute('SELECT last_scan_date, streak_days FROM users WHERE user_id = ?', (user_id,))
        result = cursor.fetchone()

        if not result or not result[0]:
            cursor.execute('UPDATE users SET streak_days = 1 WHERE user_id = ?', (user_id,))
            return False

        last_scan = datetime.fromisoformat(result[0])
        streak_days = result[1]
        today = datetime.now()

        # Check if last scan was yesterday
        if (today.date() - last_scan.date()).days == 1:
            new_streak = streak_days + 1
            cursor.execute('UPDATE users SET streak_days = ? WHERE user_id = ?', (new_streak, user_id))
            return True
        elif (today.date() - last_scan.date()).days > 1:
            # Streak broken
            cursor.execute('UPDATE users SET streak_days = 1 WHERE user_id = ?', (user_id,))
            return False

        return False

    def _check_achievements(self, user_id: str, cursor) -> List[Dict]:
        """Check and unlock new achievements"""
        new_achievements = []

        # Get user stats
        cursor.execute('SELECT total_scans, streak_days FROM users WHERE user_id = ?', (user_id,))
        total_scans, streak_days = cursor.fetchone()

        # Get unique foods count
        cursor.execute('SELECT COUNT(DISTINCT food_id) FROM food_collection WHERE user_id = ?', (user_id,))
        unique_foods = cursor.fetchone()[0]

        # Check scan count achievements
        scan_achievements = {
            1: 'first_scan',
            10: 'scan_10',
            50: 'scan_50',
            100: 'scan_100',
            500: 'scan_500'
        }

        if total_scans in scan_achievements:
            achievement_key = scan_achievements[total_scans]
            if self._unlock_achievement(user_id, achievement_key, cursor):
                new_achievements.append(self.ACHIEVEMENTS[achievement_key])

        # Check streak achievements
        streak_achievements = {
            3: 'streak_3',
            7: 'streak_7',
            30: 'streak_30'
        }

        if streak_days in streak_achievements:
            achievement_key = streak_achievements[streak_days]
            if self._unlock_achievement(user_id, achievement_key, cursor):
                new_achievements.append(self.ACHIEVEMENTS[achievement_key])

        # Check collection achievements
        collection_achievements = {
            50: 'collector_novice',
            100: 'collector_expert',
            200: 'collector_master',
            500: 'gotta_catch_em_all'
        }

        if unique_foods in collection_achievements:
            achievement_key = collection_achievements[unique_foods]
            if self._unlock_achievement(user_id, achievement_key, cursor):
                new_achievements.append(self.ACHIEVEMENTS[achievement_key])

        return new_achievements

    def _unlock_achievement(self, user_id: str, achievement_key: str, cursor) -> bool:
        """Unlock an achievement for user"""
        try:
            achievement = self.ACHIEVEMENTS[achievement_key]
            cursor.execute(
                'INSERT INTO user_achievements (user_id, achievement_key) VALUES (?, ?)',
                (user_id, achievement_key)
            )
            # Award XP bonus
            cursor.execute('UPDATE users SET xp = xp + ? WHERE user_id = ?', (achievement['xp'], user_id))
            return True
        except sqlite3.IntegrityError:
            # Already unlocked
            return False

    def _generate_daily_challenges(self, user_id: str):
        """Generate 3 daily challenges for user"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        today = datetime.now().date().isoformat()

        # Check if challenges already exist for today
        cursor.execute(
            'SELECT COUNT(*) FROM daily_challenges WHERE user_id = ? AND date = ?',
            (user_id, today)
        )

        if cursor.fetchone()[0] > 0:
            conn.close()
            return

        challenges = [
            {'type': 'scan_count', 'data': '{}', 'target': 5, 'reward': 100},
            {'type': 'region_specific', 'data': json.dumps({'region': random.choice(list(self.REGIONS.keys()))}), 'target': 3, 'reward': 150},
            {'type': 'high_confidence', 'data': '{}', 'target': 3, 'reward': 200}
        ]

        for challenge in challenges:
            cursor.execute(
                'INSERT INTO daily_challenges (user_id, challenge_type, challenge_data, target, reward_xp, date) VALUES (?, ?, ?, ?, ?, ?)',
                (user_id, challenge['type'], challenge['data'], challenge['target'], challenge['reward'], today)
            )

        conn.commit()
        conn.close()

    def _update_challenges(self, user_id: str, cursor) -> List[Dict]:
        """Update daily challenge progress"""
        today = datetime.now().date().isoformat()

        cursor.execute(
            'SELECT id, challenge_type, challenge_data, progress, target, completed FROM daily_challenges WHERE user_id = ? AND date = ?',
            (user_id, today)
        )

        challenges = cursor.fetchall()
        updated_challenges = []

        for challenge in challenges:
            challenge_id, ch_type, ch_data, progress, target, completed = challenge

            if completed:
                continue

            new_progress = progress + 1

            if new_progress >= target:
                cursor.execute(
                    'UPDATE daily_challenges SET progress = ?, completed = 1 WHERE id = ?',
                    (new_progress, challenge_id)
                )
                updated_challenges.append({'type': ch_type, 'completed': True})
            else:
                cursor.execute(
                    'UPDATE daily_challenges SET progress = ? WHERE id = ?',
                    (new_progress, challenge_id)
                )
                updated_challenges.append({'type': ch_type, 'progress': new_progress, 'target': target})

        return updated_challenges

    def _get_user_rank(self, user_id: str) -> int:
        """Get user's global rank"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute('''
            SELECT COUNT(*) + 1 FROM users
            WHERE (level > (SELECT level FROM users WHERE user_id = ?))
            OR (level = (SELECT level FROM users WHERE user_id = ?) AND xp > (SELECT xp FROM users WHERE user_id = ?))
        ''', (user_id, user_id, user_id))

        rank = cursor.fetchone()[0]
        conn.close()
        return rank

    def get_leaderboard(self, limit: int = 50) -> List[Dict]:
        """Get global leaderboard"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute('''
            SELECT username, level, xp, total_scans, streak_days
            FROM users
            ORDER BY level DESC, xp DESC
            LIMIT ?
        ''', (limit,))

        leaderboard = []
        for idx, row in enumerate(cursor.fetchall(), 1):
            leaderboard.append({
                'rank': idx,
                'username': row[0],
                'level': row[1],
                'xp': row[2],
                'total_scans': row[3],
                'streak_days': row[4]
            })

        conn.close()
        return leaderboard

    def get_user_achievements(self, user_id: str) -> Dict:
        """Get all achievements for user"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute(
            'SELECT achievement_key, unlocked_at FROM user_achievements WHERE user_id = ?',
            (user_id,)
        )

        unlocked = {row[0]: row[1] for row in cursor.fetchall()}
        conn.close()

        all_achievements = []
        for key, achievement in self.ACHIEVEMENTS.items():
            all_achievements.append({
                'key': key,
                'name': achievement['name'],
                'description': achievement['description'],
                'xp': achievement['xp'],
                'emoji': achievement['emoji'],
                'unlocked': key in unlocked,
                'unlocked_at': unlocked.get(key)
            })

        return {
            'total': len(self.ACHIEVEMENTS),
            'unlocked': len(unlocked),
            'achievements': all_achievements
        }

    def get_food_collection(self, user_id: str) -> Dict:
        """Get user's food collection"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        cursor.execute('''
            SELECT food_name, food_id, rarity, region, times_found, first_found_at
            FROM food_collection
            WHERE user_id = ?
            ORDER BY first_found_at DESC
        ''', (user_id,))

        collection = []
        for row in cursor.fetchall():
            collection.append({
                'name': row[0],
                'id': row[1],
                'rarity': row[2],
                'region': row[3],
                'times_found': row[4],
                'first_found': row[5]
            })

        conn.close()
        return {'total_unique': len(collection), 'collection': collection}

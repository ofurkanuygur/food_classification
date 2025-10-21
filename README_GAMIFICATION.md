# 🎮 Food Finder - Gamification Strateji Belgesi

## 📌 Mevcut Durum Analizi

### Var Olan Özellikler
- **AI Yemek Tanıma:** TensorFlow Lite modeli ile 2024 farklı yemek kategorisi tanıma
- **Güven Seviyeleri:** Tahminler için güven yüzdeleri (%90+, %70-90, %50-70, <%50)
- **Basit Puan Sistemi:** Her tahmin için puan verme (+50, +25, +10 pts)
- **Badge Sistemi:** Top Match, Possible Match etiketleri
- **Paylaşım Özelliği:** Sonuçları sosyal medyada paylaşabilme
- **Docker Desteği:** Kolay deployment ve ölçeklendirme

### Eksik Olan Temel Yapılar
- Kullanıcı kimlik doğrulama sistemi
- Veritabanı altyapısı
- İlerleme takibi
- Sosyal özellikler
- Gerçek oyun mekanikleri

---

## 🚀 Gamification Yol Haritası

### Faz 1: Temel Altyapı (1-2 Hafta)

#### 1.1 Veritabanı Kurulumu
```python
# Önerilen teknolojiler
- PostgreSQL veya MongoDB
- SQLAlchemy ORM
- Redis (cache ve liderlik tablosu için)
```

#### 1.2 Kullanıcı Sistemi
- Kayıt/Giriş (Flask-Login)
- Profil sayfası
- Avatar sistemi
- Kullanıcı ayarları

#### 1.3 Temel İlerleme Sistemi
```python
user_profile = {
    "level": 1,
    "xp": 0,
    "total_scans": 0,
    "unique_foods": [],
    "achievements": [],
    "coins": 100,
    "streak_days": 0
}
```

---

### Faz 2: Oyun Mekanikleri (2-3 Hafta)

#### 2.1 XP ve Seviye Sistemi

| Seviye | Gereken XP | Ödül |
|--------|------------|------|
| 1-10 | 100 XP/seviye | 50 FoodCoin |
| 11-25 | 250 XP/seviye | 100 FoodCoin + Badge |
| 26-50 | 500 XP/seviye | 200 FoodCoin + Özel Avatar |
| 51-100 | 1000 XP/seviye | 500 FoodCoin + Nadir Kart |

#### 2.2 Puan Kazanma Mekanikleri
```python
xp_rewards = {
    "first_scan_daily": 50,      # Günün ilk taraması
    "accurate_prediction": 30,    # %90+ güvenle doğru tahmin
    "new_food_discovered": 100,   # Yeni yemek keşfi
    "streak_bonus": 20,           # Her streak günü için
    "share_result": 10,           # Sonuç paylaşımı
    "complete_challenge": 200,    # Challenge tamamlama
}
```

#### 2.3 Günlük Görevler
```python
daily_quests = [
    {
        "id": "scan_3_foods",
        "title": "Gurme Keşifçi",
        "description": "3 farklı yemek tara",
        "reward_xp": 100,
        "reward_coins": 20,
        "progress": 0,
        "target": 3
    },
    {
        "id": "high_accuracy",
        "title": "Keskin Göz",
        "description": "%85+ doğrulukla 2 tahmin yap",
        "reward_xp": 150,
        "reward_coins": 30,
        "progress": 0,
        "target": 2
    }
]
```

#### 2.4 Haftalık Challengelar
```python
weekly_challenges = [
    {
        "week": "2024-W43",
        "theme": "İtalyan Haftası",
        "tasks": [
            "5 İtalyan yemeği tanımla",
            "Pizza çeşitlerinden 3 tanesini bul",
            "Pasta türlerinden 2 tanesini keşfet"
        ],
        "grand_prize": {
            "xp": 1000,
            "coins": 500,
            "badge": "italian_master",
            "title": "İtalyan Mutfağı Uzmanı"
        }
    }
]
```

---

### Faz 3: Başarım Sistemi (1-2 Hafta)

#### 3.1 Başarım Kategorileri

##### 🏆 Keşif Başarımları
| Başarım | Açıklama | Ödül |
|---------|----------|------|
| İlk Adım | İlk yemek taraması | 50 XP + Welcome Badge |
| Gurme | 50 farklı yemek tanı | 500 XP + Gurme Badge |
| Dünya Vatandaşı | 10 farklı mutfaktan yemek | 1000 XP + World Badge |
| Koleksiyoncu | 100 benzersiz yemek | 2000 XP + Collector Badge |
| Uzman | 500 benzersiz yemek | 5000 XP + Expert Badge |

##### 🔥 Streak Başarımları
| Başarım | Açıklama | Ödül |
|---------|----------|------|
| Hafta Sonu Savaşçısı | 7 günlük streak | 300 XP + Fire Badge |
| Ay Yıldızı | 30 günlük streak | 1500 XP + Star Badge |
| Efsane | 100 günlük streak | 10000 XP + Legend Badge |

##### 🎯 Doğruluk Başarımları
| Başarım | Açıklama | Ödül |
|---------|----------|------|
| Keskin Göz | %95+ güvenle 10 tahmin | 400 XP + Eagle Badge |
| Usta Tahminçi | %90+ güvenle 50 tahmin | 2000 XP + Master Badge |

#### 3.2 Gizli Başarımlar
```python
secret_achievements = [
    {
        "id": "midnight_scanner",
        "trigger": "Gece 00:00-03:00 arası 5 tarama",
        "reward": "Night Owl Badge + 500 XP"
    },
    {
        "id": "breakfast_champion",
        "trigger": "Sabah 06:00-09:00 arası 20 kahvaltı yemeği",
        "reward": "Early Bird Badge + 750 XP"
    },
    {
        "id": "rare_finder",
        "trigger": "Veri setindeki en nadir 10 yemekten birini bul",
        "reward": "Treasure Hunter Badge + 2000 XP"
    }
]
```

---

### Faz 4: Koleksiyon Sistemi (2-3 Hafta)

#### 4.1 Yemek Kartları
```python
card_rarity = {
    "common": {
        "drop_rate": 0.60,
        "color": "gray",
        "xp_bonus": 10,
        "coin_value": 5
    },
    "rare": {
        "drop_rate": 0.25,
        "color": "blue",
        "xp_bonus": 25,
        "coin_value": 20
    },
    "epic": {
        "drop_rate": 0.12,
        "color": "purple",
        "xp_bonus": 50,
        "coin_value": 50
    },
    "legendary": {
        "drop_rate": 0.03,
        "color": "gold",
        "xp_bonus": 100,
        "coin_value": 200
    }
}
```

#### 4.2 Koleksiyon Setleri
```python
collection_sets = {
    "italian_classics": {
        "cards": ["pizza", "pasta", "risotto", "tiramisu", "gelato"],
        "bonus": "İtalyan Mutfağı Ustası Title + 1000 XP"
    },
    "street_food": {
        "cards": ["taco", "hot_dog", "kebab", "falafel", "samosa"],
        "bonus": "Sokak Gurmesi Title + 750 XP"
    },
    "dessert_paradise": {
        "cards": ["cake", "ice_cream", "donut", "cookie", "brownie"],
        "bonus": "Tatlı Uzmanı Title + 800 XP"
    }
}
```

#### 4.3 Kart Ticareti
- Kullanıcılar arası kart takası
- Kart pazarı (FoodCoin ile alım/satım)
- Günlük ücretsiz kart paketi
- Premium kart paketleri

---

### Faz 5: Sosyal Özellikler (2-3 Hafta)

#### 5.1 Arkadaş Sistemi
- Arkadaş ekleme/çıkarma
- Arkadaş aktivite akışı
- Karşılaştırmalı istatistikler
- Arkadaşlara hediye gönderme (günlük FoodCoin)

#### 5.2 Liderlik Tabloları
```python
leaderboards = {
    "daily": {
        "reset": "00:00 UTC",
        "prizes": {
            1: {"coins": 100, "xp": 200},
            2: {"coins": 75, "xp": 150},
            3: {"coins": 50, "xp": 100},
            "4-10": {"coins": 25, "xp": 50}
        }
    },
    "weekly": {
        "reset": "Monday 00:00 UTC",
        "prizes": {
            1: {"coins": 500, "xp": 1000, "badge": "weekly_champion"},
            2: {"coins": 300, "xp": 750},
            3: {"coins": 200, "xp": 500},
            "4-10": {"coins": 100, "xp": 250}
        }
    },
    "all_time": {
        "categories": ["total_xp", "unique_foods", "accuracy", "streak"]
    }
}
```

#### 5.3 Takım/Guild Sistemi
- Takım kurma ve yönetme
- Takım challengeları
- Takım sohbet odası
- Haftalık takım etkinlikleri

#### 5.4 PvP Düello Modu
```python
duel_modes = {
    "speed_challenge": {
        "description": "60 saniyede en çok doğru tahmin",
        "entry_fee": 50,  # FoodCoin
        "winner_takes": 90,  # %90 of pool
        "max_players": 2
    },
    "accuracy_battle": {
        "description": "10 taramada en yüksek ortalama güven skoru",
        "entry_fee": 100,
        "winner_takes": 180,
        "max_players": 2
    },
    "category_master": {
        "description": "Belirli kategoriden (örn: tatlılar) en çok yemek bul",
        "entry_fee": 75,
        "winner_takes": 135,
        "max_players": 2
    }
}
```

---

### Faz 6: Oyun Modları (1-2 Hafta)

#### 6.1 Hız Modu
- 60 saniyede maksimum doğru tahmin
- Combo sistemi (ardışık doğru tahminler için bonus)
- Günlük 3 ücretsiz deneme hakkı

#### 6.2 Gizem Kutusu
- Bulanık/kısmi görünen yemek fotoğrafları
- İpucu satın alma (FoodCoin ile)
- Yüksek risk/ödül oranı

#### 6.3 Bilgi Yarışması
- Yemek tarihi ve kültürü soruları
- Malzeme tahmin oyunu
- Kalori tahmin challengeı

#### 6.4 Tema Avı
- Günlük/haftalık temalar (örn: "Kırmızı yemekler", "Kahvaltılıklar")
- Tema tamamlama bonusları
- Özel tema badgeleri

---

### Faz 7: Sanal Ekonomi (2-3 Hafta)

#### 7.1 FoodCoin Sistemi
```python
coin_earnings = {
    "daily_login": 10,
    "watch_ad": 5,
    "complete_daily": 20,
    "level_up": 50,
    "achievement": 25-500,
    "duel_win": 50-200,
    "sell_card": 5-200
}

coin_spending = {
    "skip_daily_quest": 50,
    "buy_hint": 25,
    "extra_scan": 10,
    "premium_card_pack": 200,
    "avatar_item": 50-500,
    "theme_unlock": 300
}
```

#### 7.2 Market Sistemi
##### Avatar Öğeleri
- Şapkalar, gözlükler, kıyafetler
- Arkaplan temaları
- Profil çerçeveleri
- Animasyonlu efektler

##### Boost'lar
```python
boosts = {
    "xp_doubler": {
        "duration": "1 hour",
        "cost": 100,
        "effect": "2x XP kazanımı"
    },
    "lucky_charm": {
        "duration": "24 hours",
        "cost": 200,
        "effect": "Nadir kart düşme şansı +50%"
    },
    "streak_protector": {
        "duration": "1 use",
        "cost": 150,
        "effect": "Streak'i kaybetmeden 1 gün atlama hakkı"
    }
}
```

#### 7.3 VIP/Premium Üyelik
```python
premium_benefits = {
    "monthly_price": "$4.99",
    "benefits": [
        "Günlük 100 bonus FoodCoin",
        "Reklamsız deneyim",
        "Özel VIP badge",
        "2x hızlı XP kazanımı",
        "Sınırsız tarama hakkı",
        "Özel VIP challengelar",
        "Erken erişim (yeni özellikler)",
        "Premium avatar öğeleri"
    ]
}
```

---

### Faz 8: İlerleme Görselleştirme (1 Hafta)

#### 8.1 Profil İstatistikleri
- Toplam tarama sayısı
- Benzersiz yemek sayısı
- Ortalama güven skoru
- En çok taranan kategori
- Favori mutfak

#### 8.2 Grafikler ve Göstergeler
- XP ilerleme çubuğu
- Seviye yüzdelik göstergesi
- Haftalık aktivite ısı haritası
- Kategori dağılım pasta grafiği
- Zaman bazlı performans grafiği

#### 8.3 Paylaşılabilir Kartlar
- Haftalık/aylık özet kartları
- Başarım kartları
- Rekor kartları
- Karşılaştırma kartları

---

## 🛠️ Teknik Implementasyon

### Veritabanı Şeması (PostgreSQL)

```sql
-- Kullanıcılar
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    username VARCHAR(50) UNIQUE NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    last_login TIMESTAMP,
    is_premium BOOLEAN DEFAULT FALSE
);

-- Kullanıcı Profilleri
CREATE TABLE user_profiles (
    user_id INTEGER PRIMARY KEY REFERENCES users(id),
    level INTEGER DEFAULT 1,
    xp INTEGER DEFAULT 0,
    total_coins INTEGER DEFAULT 100,
    total_scans INTEGER DEFAULT 0,
    streak_days INTEGER DEFAULT 0,
    last_scan_date DATE,
    avatar_items JSONB DEFAULT '[]',
    settings JSONB DEFAULT '{}'
);

-- Taramalar
CREATE TABLE scans (
    id SERIAL PRIMARY KEY,
    user_id INTEGER REFERENCES users(id),
    food_name VARCHAR(255) NOT NULL,
    confidence DECIMAL(5,2),
    xp_earned INTEGER,
    coins_earned INTEGER,
    scan_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    image_path VARCHAR(255)
);

-- Başarımlar
CREATE TABLE achievements (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) UNIQUE NOT NULL,
    description TEXT,
    icon VARCHAR(100),
    xp_reward INTEGER,
    coin_reward INTEGER,
    rarity VARCHAR(20)
);

-- Kullanıcı Başarımları
CREATE TABLE user_achievements (
    user_id INTEGER REFERENCES users(id),
    achievement_id INTEGER REFERENCES achievements(id),
    unlocked_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (user_id, achievement_id)
);

-- Koleksiyon Kartları
CREATE TABLE cards (
    id SERIAL PRIMARY KEY,
    food_name VARCHAR(255) UNIQUE NOT NULL,
    rarity VARCHAR(20),
    category VARCHAR(50),
    cuisine VARCHAR(50),
    base_value INTEGER
);

-- Kullanıcı Kartları
CREATE TABLE user_cards (
    user_id INTEGER REFERENCES users(id),
    card_id INTEGER REFERENCES cards(id),
    quantity INTEGER DEFAULT 1,
    first_obtained TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (user_id, card_id)
);

-- Günlük Görevler
CREATE TABLE daily_quests (
    id SERIAL PRIMARY KEY,
    quest_type VARCHAR(50),
    description TEXT,
    target_value INTEGER,
    xp_reward INTEGER,
    coin_reward INTEGER,
    reset_time TIME DEFAULT '00:00:00'
);

-- Kullanıcı Görev İlerlemesi
CREATE TABLE user_quest_progress (
    user_id INTEGER REFERENCES users(id),
    quest_id INTEGER REFERENCES daily_quests(id),
    current_progress INTEGER DEFAULT 0,
    completed BOOLEAN DEFAULT FALSE,
    date DATE DEFAULT CURRENT_DATE,
    PRIMARY KEY (user_id, quest_id, date)
);

-- Liderlik Tablosu
CREATE TABLE leaderboard_weekly (
    user_id INTEGER REFERENCES users(id),
    week_start DATE,
    xp_earned INTEGER DEFAULT 0,
    rank INTEGER,
    PRIMARY KEY (user_id, week_start)
);

-- Arkadaşlar
CREATE TABLE friendships (
    user_id INTEGER REFERENCES users(id),
    friend_id INTEGER REFERENCES users(id),
    status VARCHAR(20) DEFAULT 'pending',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (user_id, friend_id)
);
```

### API Endpoint'leri

```python
# Kullanıcı İşlemleri
POST   /api/auth/register
POST   /api/auth/login
GET    /api/auth/logout
GET    /api/user/profile
PUT    /api/user/profile

# Oyun Mekanikleri
POST   /api/scan/food          # Yemek tarama ve XP/coin kazanma
GET    /api/quests/daily        # Günlük görevler
POST   /api/quests/complete     # Görev tamamlama
GET    /api/achievements        # Başarımlar listesi
GET    /api/leaderboard/{type}  # Liderlik tabloları

# Koleksiyon
GET    /api/cards/collection    # Kullanıcı koleksiyonu
POST   /api/cards/open-pack     # Kart paketi aç
POST   /api/cards/trade         # Kart takası

# Sosyal
GET    /api/friends             # Arkadaş listesi
POST   /api/friends/add         # Arkadaş ekle
POST   /api/duel/create         # Düello başlat
POST   /api/duel/join           # Düelloya katıl

# Market
GET    /api/shop/items          # Market öğeleri
POST   /api/shop/purchase       # Satın alma
POST   /api/boost/activate      # Boost aktifleştir
```

---

## 📊 Metrikler ve KPI'lar

### Kullanıcı Etkileşim Metrikleri
- **DAU (Daily Active Users):** Günlük aktif kullanıcı
- **Retention Rate:** 1, 7, 30 günlük tutma oranları
- **Session Duration:** Ortalama oturum süresi
- **Scans per User:** Kullanıcı başına günlük tarama

### Gamification Metrikleri
- **Quest Completion Rate:** Görev tamamlama oranı
- **Achievement Unlock Rate:** Başarım açma oranı
- **Average User Level:** Ortalama kullanıcı seviyesi
- **Streak Maintenance:** Streak devam ettirme oranı

### Monetizasyon Metrikleri
- **Conversion Rate:** Free to Premium dönüşüm
- **ARPU:** Kullanıcı başına ortalama gelir
- **Coin Spend Rate:** FoodCoin harcama oranı
- **IAP Revenue:** Uygulama içi satın alma geliri

---

## 🎯 Öncelikli Hedefler

### Kısa Vade (1 Ay)
1. ✅ Temel kullanıcı sistemi
2. ✅ XP ve seviye mekanikleri
3. ✅ İlk 10 başarım
4. ✅ Günlük görevler
5. ✅ Basit liderlik tablosu

### Orta Vade (3 Ay)
1. 📋 Koleksiyon sistemi
2. 📋 Sosyal özellikler
3. 📋 PvP düellolar
4. 📋 Haftalık challengelar
5. 📋 Market ve ekonomi

### Uzun Vade (6 Ay)
1. 🎯 Guild sistemi
2. 🎯 Sezonluk etkinlikler
3. 🎯 Turnuvalar
4. 🎯 Premium üyelik
5. 🎯 Mobil uygulama

---

## 💡 Başarı İpuçları

### Kullanıcı Motivasyonu
- **Anında Ödüllendirme:** Her aksiyonda görünür feedback
- **İlerleme Hissi:** Sürekli bir sonraki hedefe yaklaşma
- **Sosyal Doğrulama:** Arkadaşlarla karşılaştırma
- **FOMO (Fear of Missing Out):** Günlük ödüller ve limitli etkinlikler

### Dengeleme
- Yeni başlayanlar için kolay başlangıç
- Orta seviye için ilginç challengelar
- İleri seviye için prestij sistemleri
- F2P ve Premium arası denge

### Teknik Optimizasyon
- Cache kullanımı (Redis)
- Async işlemler
- CDN entegrasyonu
- Real-time notifications (WebSocket)

---

## 🔗 Faydalı Kaynaklar

### Gamification Frameworks
- [Octalysis Framework](https://octalysisgroup.com/)
- [Game Thinking](https://gamethinking.io/)
- [Gamification Design Framework](https://www.gamified.uk/gamification-framework/)

### Teknik Araçlar
- **Backend:** Flask + SQLAlchemy + Redis
- **Frontend:** React/Vue.js + Socket.io
- **Database:** PostgreSQL + Redis
- **Analytics:** Mixpanel / Google Analytics
- **Push Notifications:** OneSignal / Firebase

### Referans Uygulamalar
- **Duolingo:** Streak ve XP sistemi
- **Pokemon GO:** Koleksiyon mekanikleri
- **Strava:** Sosyal challengelar ve liderlik tabloları
- **Untappd:** Check-in ve badge sistemi

---

## 📝 Notlar

Bu belge, Food Finder uygulamasını tam teşekküllü bir gamified deneyime dönüştürmek için kapsamlı bir yol haritası sunmaktadır. İmplementasyon sırası, teknik altyapı ve kullanıcı deneyimi dengesi gözetilerek planlanmıştır.

**Son Güncelleme:** Ekim 2024

**Hazırlayan:** Claude AI Assistant

**Proje Durumu:** Planlama Aşamasında
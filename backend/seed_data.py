"""
Data seeding script to populate the database with initial S.T.A.L.K.E.R. server data
"""
import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
from models import ServerRules, LoreChapter, SurvivalTip, ForumPost, CommunityStats, RuleSection
from datetime import datetime
import os
from dotenv import load_dotenv

load_dotenv()

async def seed_database():
    """Seed the database with initial data"""
    
    # Connect to MongoDB
    mongo_url = os.environ['MONGO_URL']
    client = AsyncIOMotorClient(mongo_url)
    db = client[os.environ['DB_NAME']]
    
    print("🌱 Starting database seeding...")
    
    # Seed Server Rules
    await seed_server_rules(db)
    
    # Seed Lore Chapters
    await seed_lore_chapters(db)
    
    # Seed Survival Tips
    await seed_survival_tips(db)
    
    # Seed Forum Posts
    await seed_forum_posts(db)
    
    # Seed Community Stats
    await seed_community_stats(db)
    
    client.close()
    print("✅ Database seeding completed!")

async def seed_server_rules(db):
    """Seed server rules"""
    existing = await db.server_rules.find_one({})
    if existing:
        print("📋 Server rules already exist, skipping...")
        return
    
    rules_data = {
        "title": "Official Rules - Chernobyl Survivors Server",
        "subtitle": "Theme: S.T.A.L.K.E.R. | Organic Roleplay | Exclusion Zone",
        "sections": [
            {
                "id": 1,
                "title": "Community Guidelines",
                "description": "Applies to all server spaces (DayZ, Discord, Steam, etc.). The goal is to maintain a mature, respectful, and immersive environment.",
                "rules": [
                    "1.1 Minimum age 15.",
                    "1.2 Each player may only have one Steam/Discord account.",
                    "1.3 Mutual respect is mandatory. Prohibited: Flames, provocations, harassment, discrimination, leaking of personal information, trolling, toxic or political discussions.",
                    "1.4 Guidelines: Use common sense, no spam, flooding, or NSFW content. Avoid drama; resolve issues privately or through staff.",
                    "1.5 Content from private factions (Discord channels) may not be leaked.",
                    "1.6 Excessive self-promotion, malicious links, or bug exploitation are not permitted.",
                    "1.7 Impersonating staff is prohibited.",
                    "1.8 Reports of violations or lost items require video proof (your own clips).",
                    "1.9 The use of AI in applications or submissions (whitelist, staff, etc.) is prohibited."
                ]
            },
            {
                "id": 2,
                "title": "Organic RP Rules",
                "description": "The server follows the Organic Roleplay model. You can choose to play 100% in RP or not, but everyone must respect each other's RP.",
                "rules": [
                    "2.1 If someone acts as if they don't know OOC terms (e.g., \"WM,\" \"log out\"), RP or stay away.",
                    "2.2 KOS (Kill on Sight) is allowed, but will always have IC (roleplay) consequences.",
                    "2.3 Don't trust strangers. The Zone is dangerous.",
                    "2.4 In hostile areas (Pripyat, bunkers, military), the rules are flexible.",
                    "2.5 Factions will have the power to punish or favor players based on their IC choices.",
                    "2.6 Trading Centers: Avoid KOS within trading centers (places of trade and neutrality). PvP is allowed, but must have a solid IC motive and be conducted in a manner consistent with RP."
                ]
            },
            {
                "id": 3,
                "title": "RP Terms",
                "description": "To maintain consistency, follow these fundamental concepts:",
                "rules": [
                    "Metagame: Using out-of-the-box knowledge to benefit the IC (e.g., using Discord to find an enemy's position).",
                    "Powergame: Forcing an action or outcome on another player without consent (e.g., shooting someone in RP without allowing a reaction).",
                    "Mechanical Abuse (AOGM): Unintentionally exploiting glitches or systems (e.g., loot duplication, map glitch, storage bug).",
                    "Penalties: Punishments for Metagame, Powergame, and AOGM range from warnings to permanent bans."
                ]
            },
            {
                "id": 4,
                "title": "Lore Factions",
                "description": "Factions exist to keep the narrative alive and are managed by players, but orchestrated by staff.",
                "rules": []
            },
            {
                "id": 5,
                "title": "Fair Play",
                "description": "Exploiting bugs (loot cycling, dupes, map glitches) is prohibited. If you disconnect during RP/combat, you must try to rejoin. Separate IC from out-of-the-box.",
                "rules": []
            }
        ]
    }
    
    rules_obj = ServerRules(**rules_data)
    await db.server_rules.insert_one(rules_obj.dict())
    print("📋 Server rules seeded successfully")

async def seed_lore_chapters(db):
    """Seed lore chapters"""
    existing = await db.lore_chapters.find_one({})
    if existing:
        print("📖 Lore chapters already exist, skipping...")
        return
    
    lore_chapters = [
        {
            "chapter_id": 1,
            "title": "INTRODUCTION",
            "text": "After the original 1986 explosion, a second disaster occurred in 2006, causing mutations, physical anomalies, and the emergence of artifacts with extraordinary properties.",
            "image_description": "Image suggestion: Chernobyl power plant with green radioactive glow and electrical anomalies",
            "order": 1
        },
        {
            "chapter_id": 2,
            "title": "SEALING THE EXCLUSION ZONE",
            "text": "Two years later, the Zone began to gain more attention from outsiders, with rumors of strange phenomena. Tourists disappeared, and the Ukrainian government completely sealed off the Zone.",
            "image_description": "Image suggestion: Military checkpoint with barbed wire and warning signs around the Zone",
            "order": 2
        },
        {
            "chapter_id": 3,
            "title": "THE DEADLY SPECIAL OPERATION",
            "text": "In 2011, a pulsating ball of electricity exploded over the Chernobyl Nuclear Power Plant. The State Security Service sent battalions to investigate, but they were decimated by electrical disturbances and lethal anomalies. The operation was a failure.",
            "image_description": "Image suggestion: Military vehicles abandoned in a field with electrical anomalies in the sky",
            "order": 3
        },
        {
            "chapter_id": 4,
            "title": "THE FATE OF THE SURVIVORS AND THE ECOLOGISTS' ESTABLISHMENT",
            "text": "A few soldiers survived and were lost in the Zone. The government, however, decided to explore further, sending scientists who formed the \"Ecologists\" group, determined to decipher the Zone's secrets, even at the cost of their lives.",
            "image_description": "Image suggestion: Scientists in protective suits studying anomalies in abandoned buildings",
            "order": 4
        },
        {
            "chapter_id": 5,
            "title": "THE RISE OF FACTIONS",
            "text": "As time passed, interest in the Zone grew. Those who ventured illegally became known as \"STALKERS.\" Small groups formed, giving rise to factions such as \"Free Stalkers,\" who advocated neutrality, and \"Freedom,\" who believed the Zone belonged to humanity. The conflict with \"Duty,\" a militaristic faction, intensified.",
            "image_description": "Image suggestion: Different faction members in combat gear facing off in the Zone",
            "order": 5
        },
        {
            "chapter_id": 6,
            "title": "TODAY",
            "text": "The Zone is a silent war zone, where alliances are fragile and death lurks around every corner. Factions fight for resources and secrets. Amidst this chaos, you are yet another to enter the Zone. The Zone does not forgive. The Zone does not forget.",
            "image_description": "Image suggestion: Stalker silhouette walking through fog-covered ruins with anomalies visible",
            "order": 6
        }
    ]
    
    for chapter_data in lore_chapters:
        chapter_obj = LoreChapter(**chapter_data)
        await db.lore_chapters.insert_one(chapter_obj.dict())
    
    print("📖 Lore chapters seeded successfully")

async def seed_survival_tips(db):
    """Seed survival tips"""
    existing = await db.survival_tips.find_one({})
    if existing:
        print("💡 Survival tips already exist, skipping...")
        return
    
    tips_data = [
        {
            "title": "Surviving Your First Night in the Zone",
            "excerpt": "The Zone becomes exponentially more dangerous after dark. Learn the essential techniques for nighttime survival.",
            "content": "When night falls in the Zone, the rules change completely. Anomalies become more active, mutants hunt more aggressively, and visibility drops to near zero. Always carry a reliable light source, but use it sparingly - it can attract unwanted attention. Find shelter before sunset and barricade entrances. Listen for audio cues that indicate danger approaching.",
            "thumbnail": "https://images.unsplash.com/photo-1576258405325-6ae2a1e8dbcd",
            "author": "Veteran Stalker",
            "date": datetime(2025, 1, 15),
            "category": "Survival",
            "featured": True
        },
        {
            "title": "Understanding Anomaly Fields",
            "excerpt": "Anomalies can kill instantly or reward you with rare artifacts. Learn to read the signs and navigate safely.",
            "content": "Anomaly fields are the Zone's most distinctive and dangerous feature. Each type has unique characteristics: Electrical anomalies crackle with energy, gravitational anomalies bend light and pull objects, fire anomalies leave scorched earth. Always throw bolts or other objects to test unknown areas. Watch for shimmer effects, unusual sounds, or dead animals. The reward can be great - rare artifacts fetch high prices - but one wrong step means death.",
            "thumbnail": "https://images.unsplash.com/photo-1700927450791-2b1c71f7a75b",
            "author": "Zone Researcher",
            "date": datetime(2025, 1, 12),
            "category": "Exploration"
        },
        {
            "title": "Building a Secure Base",
            "excerpt": "Your base is your lifeline in the Zone. Location, fortification, and concealment are key to survival.",
            "content": "A well-built base means the difference between life and death in the Zone. Choose locations away from main roads but accessible to resources. Underground areas offer protection from emissions but may flood. Always have multiple escape routes and hidden supply caches. Reinforce entrances with metal sheets and create noise traps to alert you to intruders. Remember: the best base is one nobody knows about.",
            "thumbnail": "https://images.unsplash.com/photo-1640657104953-21641703475e",
            "author": "Builder Stalker",
            "date": datetime(2025, 1, 10),
            "category": "Base Building"
        },
        {
            "title": "Faction Diplomacy and Relationships",
            "excerpt": "Navigate the complex web of faction politics to ensure your survival and profit in the Zone.",
            "content": "The Zone's factions each have their own agenda, and your relationships with them will determine your opportunities and enemies. Duty seeks to destroy the Zone, Freedom wants to open it to everyone, Ecologists study its mysteries, and Bandits prey on everyone. Choose your allies carefully - helping one faction often means making enemies of another. Neutral stalkers have the most trading opportunities but also the least protection.",
            "thumbnail": "https://images.pexels.com/photos/4888482/pexels-photo-4888482.jpeg",
            "author": "Diplomat Stalker",
            "date": datetime(2025, 1, 8),
            "category": "Factions"
        }
    ]
    
    for tip_data in tips_data:
        tip_obj = SurvivalTip(**tip_data)
        await db.survival_tips.insert_one(tip_obj.dict())
    
    print("💡 Survival tips seeded successfully")

async def seed_forum_posts(db):
    """Seed forum posts"""
    existing = await db.forum_posts.find_one({})
    if existing:
        print("💬 Forum posts already exist, skipping...")
        return
    
    posts_data = [
        {
            "title": "Best artifact hunting routes?",
            "author": "GhostStalker",
            "replies": 23,
            "last_activity": datetime(2025, 1, 15, 10, 0),
            "content": "Looking for safe routes to artifact fields. Anyone know good spots near the railway bridge?"
        },
        {
            "title": "Looking for faction members [DUTY]",
            "author": "CommanderVoronin",
            "replies": 15,
            "last_activity": datetime(2025, 1, 15, 6, 0),
            "content": "DUTY is recruiting experienced stalkers. Must be willing to fight the Zone's corruption."
        },
        {
            "title": "Anomaly behavior changes after last emission",
            "author": "ScienceGuy",
            "replies": 31,
            "last_activity": datetime(2025, 1, 15, 4, 0),
            "content": "Has anyone else noticed anomalies acting differently since the last blowout? Need data for research."
        }
    ]
    
    for post_data in posts_data:
        post_obj = ForumPost(**post_data)
        await db.forum_posts.insert_one(post_obj.dict())
    
    print("💬 Forum posts seeded successfully")

async def seed_community_stats(db):
    """Seed community stats"""
    existing = await db.community_stats.find_one({})
    if existing:
        print("📊 Community stats already exist, skipping...")
        return
    
    stats_data = {
        "member_count": "1,247",
        "online_count": "89",
        "discord_link": "https://discord.gg/chernobyl-survivors"
    }
    
    stats_obj = CommunityStats(**stats_data)
    await db.community_stats.insert_one(stats_obj.dict())
    print("📊 Community stats seeded successfully")

if __name__ == "__main__":
    asyncio.run(seed_database())
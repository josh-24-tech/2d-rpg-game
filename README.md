# Gate Adventurer - 2D RPG Game

**Gate Adventurer** is a top-down tile-based RPG where you play as **Leon Gae**, a beginner adventurer who grows stronger by exploring towns, accepting quests, clearing dungeon gates, and defeating monsters.

## 🎮 Game Features

- **Main Character**: Leon Gae - starts weak, becomes powerful through leveling and progression
- **Turn-Based Combat**: Strategic combat system with stats, skills, and items
- **8-Stat System**: HP, MP, ATK, DEF, MATK, MDEF, AGI, LUCK
- **Gate Dungeons**: Multiple difficulty levels (Easy, Medium, Hard) with bosses
- **Town Hub**: Guild, Shop, Skill Trainer, Spirit Trader, Transporter
- **Quest System**: Missions from the Guild with rewards
- **Inventory & Items**: Weapons, armor, accessories, potions, and rare items
- **Skill System**: Physical, Magic, Passive, and Ultimate skills
- **Special Ability - BREAK**: Leon's unique ability that ignores defense and deals bonus damage
- **Progression**: Level up, unlock skills, find rare items, defeat strong bosses
- **Save System**: Local save files for progress

## 📁 Project Structure

```
2d-rpg-game/
├── main.py
├── config.py
├── player.py
├── stats.py
├── combat.py
├── skills.py
├── monsters.py
├── items.py
├── gates.py
├── town.py
├── quests.py
├── game.py
├── save_system.py
├── ui.py
└── README.md
```

## 🚀 Getting Started

### Prerequisites
- Python 3.8 or higher
- Pygame

### Installation

```bash
git clone https://github.com/josh-24-tech/2d-rpg-game.git
cd 2d-rpg-game
pip install pygame
python main.py
```

## 🎯 Core Game Loop

1. Start in Town
2. Accept Quest from Guild
3. Buy items and upgrades
4. Enter Gate (dungeon)
5. Fight monsters in turn-based combat
6. Defeat boss
7. Return to town
8. Gain EXP, Gold, and Rewards
9. Repeat to become stronger

## 📊 Player Stats

- HP (Health Points)
- MP (Mana Points)
- ATK (Physical Attack)
- DEF (Physical Defense)
- MATK (Magic Attack)
- MDEF (Magic Defense)
- AGI (Speed - determines turn order)
- LUCK (Critical chance & drop rate)

## ⚔️ Combat System

Turn-based combat with Actions: Attack, Skill, Item, Defend
Damage based on stats (ATK vs DEF, MATK vs MDEF)
Speed order determined by AGI
Critical hits based on LUCK

## 🔥 Special Ability: BREAK

Leon's unique signature ability:
- Chance to ignore enemy defense
- Deals bonus damage
- Can trigger special break effects
- Upgrades as you progress

## 🏰 Town Locations

- Guild (quests and missions)
- Shop (weapons, armor, items)
- Skill Trainer (learn abilities)
- Spirit Trader (rare items and blessings)
- Transporter (fast travel)

## 🌀 Gate Dungeons

- Separate maps with unique layouts
- Difficulty: Easy, Medium, Hard
- Monsters: Normal, Elite, Boss types
- Boss fight at the end
- Rewards: EXP, Gold, Items

## 🎓 Skill System

- Physical Skills (sword attacks, combos)
- Magic Skills (fire, ice, lightning)
- Passive Skills (stat boosts)
- Ultimate Skills (high damage, high cost)
- Special Skills (unique abilities)

Skills require MP to use.

## 📜 Quest System

Quests from Guild:
- Clear specific gates
- Defeat bosses
- Collect items
- Rewards: EXP, Gold, Equipment

## 💰 Economy

Currency: Gold
Earned from: Battles, quests, bosses
Spent on: Equipment, items, skills

## 💾 Save System

Local save files (no accounts)
Saves: Level, Stats, Items, Gold, Quest Progress

## 🎨 Game Style

2D top-down tile-based RPG
Anime-inspired fantasy world
Simple intuitive UI
Focus on progression and exploration

## 🎯 End Goals

- Become a legendary adventurer
- Clear all high-level gates
- Unlock secret abilities
- Defeat strongest bosses
- Discover the story behind the gates

## 📧 Contact

Feel free to contribute and suggest improvements!

## 📄 License

MIT License - Free to use, modify, and distribute
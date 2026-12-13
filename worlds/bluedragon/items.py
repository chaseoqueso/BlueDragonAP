from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Item, ItemClassification

if TYPE_CHECKING:
    from .world import BlueDragonWorld

ITEM_NAME_TO_ID = {
    "Acorn Shoes" : 0,
    "Alacrity Elixir" : 0,
    "All-Heart" : 0,
    "Amethyst" : 0,
    "Amethyst Dragon's Fang" : 0,
    "Ancient Emblem - Moon" : 0,
    "Ancient Emblem - Sun" : 0,
    "Ancient Emblem - Void" : 0,
    "Ancient Feather" : 0,
    "Ancient Fossil" : 0,
    "Ancient King's Bracelet" : 0,
    "Ancient King's Earring" : 0,
    "Ancient King's Necklace" : 0,
    "Ancient King's Ring" : 0,
    "Ancient Phonograph" : 0,
    "Ancient Sorcerer's Necklace" : 0,
    "Ancient Warrior's Bracelet" : 0,
    "Ancient Warrior's Earring" : 0,
    "Ancient Warrior's Necklace" : 0,
    "Ancient Warrior's Ring" : 0,
    "Antidote" : 0,
    "Assassin Heart" : 0,
    "Aurora Droplet" : 0,
    "Autograph Paper" : 0,
    "Autographed Manuscript" : 0,
    "Ballet Shoes" : 0,
    "Banana" : 0,
    "Barrier Magic Heart" : 0,
    "Bellybutton Ring of Earth" : 0,
    "Bellybutton Ring of Fire" : 0,
    "Bellybutton Ring of Water" : 0,
    "Bellybutton Ring of Wind" : 0,
    "Belt of Hermes" : 0,
    "Black Belt" : 0,
    "Black Magic Heart" : 0,
    "Blizzard Dragon's Fang" : 0,
    "Body Builder's Elixir" : 0,
    "Bow Tie" : 0,
    "Brawler Elixir" : 0,
    "Broken Eternal Engine" : 0,
    "Chain" : 0,
    "Champion's Belt" : 0,
    "Class Assassin - Control" : 0,
    "Class Assassin - Double Strike" : 0,
    "Class Assassin - Jiro - Control" : 0,
    "Class Assassin - Jiro - Double Strike" : 0,
    "Class Assassin - Jiro - Long-Range Attack" : 0,
    "Class Assassin - Jiro - Loot" : 0,
    "Class Assassin - Jiro - Negotiate" : 0,
    "Class Assassin - Jiro - Ninja Swiftness" : 0,
    "Class Assassin - Jiro - Security" : 0,
    "Class Assassin - Jiro - Steal" : 0,
    "Class Assassin - Jiro - Stealth" : 0,
    "Class Assassin - Jiro - Stun Bomb" : 0,
    "Class Assassin - Jiro - Surprise" : 0,
    "Class Assassin - Jiro - Treasure Hunt" : 0,
    "Class Assassin - Kluke - Control" : 0,
    "Class Assassin - Kluke - Double Strike" : 0,
    "Class Assassin - Kluke - Long-Range Attack" : 0,
    "Class Assassin - Kluke - Loot" : 0,
    "Class Assassin - Kluke - Negotiate" : 0,
    "Class Assassin - Kluke - Ninja Swiftness" : 0,
    "Class Assassin - Kluke - Security" : 0,
    "Class Assassin - Kluke - Steal" : 0,
    "Class Assassin - Kluke - Stealth" : 0,
    "Class Assassin - Kluke - Stun Bomb" : 0,
    "Class Assassin - Kluke - Surprise" : 0,
    "Class Assassin - Kluke - Treasure Hunt" : 0,
    "Class Assassin - Long-Range Attack" : 0,
    "Class Assassin - Loot" : 0,
    "Class Assassin - Marumaro - Control" : 0,
    "Class Assassin - Marumaro - Double Strike" : 0,
    "Class Assassin - Marumaro - Long-Range Attack" : 0,
    "Class Assassin - Marumaro - Loot" : 0,
    "Class Assassin - Marumaro - Negotiate" : 0,
    "Class Assassin - Marumaro - Ninja Swiftness" : 0,
    "Class Assassin - Marumaro - Security" : 0,
    "Class Assassin - Marumaro - Steal" : 0,
    "Class Assassin - Marumaro - Stealth" : 0,
    "Class Assassin - Marumaro - Stun Bomb" : 0,
    "Class Assassin - Marumaro - Surprise" : 0,
    "Class Assassin - Marumaro - Treasure Hunt" : 0,
    "Class Assassin - Negotiate" : 0,
    "Class Assassin - Ninja Swiftness" : 0,
    "Class Assassin - Security" : 0,
    "Class Assassin - Shu - Control" : 0,
    "Class Assassin - Shu - Double Strike" : 0,
    "Class Assassin - Shu - Long-Range Attack" : 0,
    "Class Assassin - Shu - Loot" : 0,
    "Class Assassin - Shu - Negotiate" : 0,
    "Class Assassin - Shu - Ninja Swiftness" : 0,
    "Class Assassin - Shu - Security" : 0,
    "Class Assassin - Shu - Steal" : 0,
    "Class Assassin - Shu - Stealth" : 0,
    "Class Assassin - Shu - Stun Bomb" : 0,
    "Class Assassin - Shu - Surprise" : 0,
    "Class Assassin - Shu - Treasure Hunt" : 0,
    "Class Assassin - Steal" : 0,
    "Class Assassin - Stealth" : 0,
    "Class Assassin - Stun Bomb" : 0,
    "Class Assassin - Surprise" : 0,
    "Class Assassin - Treasure Hunt" : 0,
    "Class Assassin - Zola - Control" : 0,
    "Class Assassin - Zola - Double Strike" : 0,
    "Class Assassin - Zola - Long-Range Attack" : 0,
    "Class Assassin - Zola - Loot" : 0,
    "Class Assassin - Zola - Negotiate" : 0,
    "Class Assassin - Zola - Ninja Swiftness" : 0,
    "Class Assassin - Zola - Security" : 0,
    "Class Assassin - Zola - Steal" : 0,
    "Class Assassin - Zola - Stealth" : 0,
    "Class Assassin - Zola - Stun Bomb" : 0,
    "Class Assassin - Zola - Surprise" : 0,
    "Class Assassin - Zola - Treasure Hunt" : 0,
    "Class Barrier Magic - Barrier Magic LV 1" : 0,
    "Class Barrier Magic - Barrier Magic LV 2" : 0,
    "Class Barrier Magic - Barrier Magic LV 3" : 0,
    "Class Barrier Magic - Barrier Magic LV 4" : 0,
    "Class Barrier Magic - Barrier Magic LV 5" : 0,
    "Class Barrier Magic - Barrier Magic LV 6" : 0,
    "Class Barrier Magic - Distress Barrier" : 0,
    "Class Barrier Magic - Field Barrier 1" : 0,
    "Class Barrier Magic - Field Barrier 2" : 0,
    "Class Barrier Magic - Field Barrier 3" : 0,
    "Class Barrier Magic - Jiro - Barrier Magic LV 1" : 0,
    "Class Barrier Magic - Jiro - Barrier Magic LV 2" : 0,
    "Class Barrier Magic - Jiro - Barrier Magic LV 3" : 0,
    "Class Barrier Magic - Jiro - Barrier Magic LV 4" : 0,
    "Class Barrier Magic - Jiro - Barrier Magic LV 5" : 0,
    "Class Barrier Magic - Jiro - Barrier Magic LV 6" : 0,
    "Class Barrier Magic - Jiro - Distress Barrier" : 0,
    "Class Barrier Magic - Jiro - Field Barrier 1" : 0,
    "Class Barrier Magic - Jiro - Field Barrier 2" : 0,
    "Class Barrier Magic - Jiro - Field Barrier 3" : 0,
    "Class Barrier Magic - Jiro - Magic Fence" : 0,
    "Class Barrier Magic - Kluke - Barrier Magic LV 1" : 0,
    "Class Barrier Magic - Kluke - Barrier Magic LV 2" : 0,
    "Class Barrier Magic - Kluke - Barrier Magic LV 3" : 0,
    "Class Barrier Magic - Kluke - Barrier Magic LV 4" : 0,
    "Class Barrier Magic - Kluke - Barrier Magic LV 5" : 0,
    "Class Barrier Magic - Kluke - Barrier Magic LV 6" : 0,
    "Class Barrier Magic - Kluke - Distress Barrier" : 0,
    "Class Barrier Magic - Kluke - Field Barrier 1" : 0,
    "Class Barrier Magic - Kluke - Field Barrier 2" : 0,
    "Class Barrier Magic - Kluke - Field Barrier 3" : 0,
    "Class Barrier Magic - Kluke - Magic Fence" : 0,
    "Class Barrier Magic - Magic Fence" : 0,
    "Class Barrier Magic - Marumaro - Barrier Magic LV 1" : 0,
    "Class Barrier Magic - Marumaro - Barrier Magic LV 2" : 0,
    "Class Barrier Magic - Marumaro - Barrier Magic LV 3" : 0,
    "Class Barrier Magic - Marumaro - Barrier Magic LV 4" : 0,
    "Class Barrier Magic - Marumaro - Barrier Magic LV 5" : 0,
    "Class Barrier Magic - Marumaro - Barrier Magic LV 6" : 0,
    "Class Barrier Magic - Marumaro - Distress Barrier" : 0,
    "Class Barrier Magic - Marumaro - Field Barrier 1" : 0,
    "Class Barrier Magic - Marumaro - Field Barrier 2" : 0,
    "Class Barrier Magic - Marumaro - Field Barrier 3" : 0,
    "Class Barrier Magic - Marumaro - Magic Fence" : 0,
    "Class Barrier Magic - Shu - Barrier Magic LV 1" : 0,
    "Class Barrier Magic - Shu - Barrier Magic LV 2" : 0,
    "Class Barrier Magic - Shu - Barrier Magic LV 3" : 0,
    "Class Barrier Magic - Shu - Barrier Magic LV 4" : 0,
    "Class Barrier Magic - Shu - Barrier Magic LV 5" : 0,
    "Class Barrier Magic - Shu - Barrier Magic LV 6" : 0,
    "Class Barrier Magic - Shu - Distress Barrier" : 0,
    "Class Barrier Magic - Shu - Field Barrier 1" : 0,
    "Class Barrier Magic - Shu - Field Barrier 2" : 0,
    "Class Barrier Magic - Shu - Field Barrier 3" : 0,
    "Class Barrier Magic - Shu - Magic Fence" : 0,
    "Class Barrier Magic - Zola - Barrier Magic LV 1" : 0,
    "Class Barrier Magic - Zola - Barrier Magic LV 2" : 0,
    "Class Barrier Magic - Zola - Barrier Magic LV 3" : 0,
    "Class Barrier Magic - Zola - Barrier Magic LV 4" : 0,
    "Class Barrier Magic - Zola - Barrier Magic LV 5" : 0,
    "Class Barrier Magic - Zola - Barrier Magic LV 6" : 0,
    "Class Barrier Magic - Zola - Distress Barrier" : 0,
    "Class Barrier Magic - Zola - Field Barrier 1" : 0,
    "Class Barrier Magic - Zola - Field Barrier 2" : 0,
    "Class Barrier Magic - Zola - Field Barrier 3" : 0,
    "Class Barrier Magic - Zola - Magic Fence" : 0,
    "Class Black Magic - Black Magic LV 1" : 0,
    "Class Black Magic - Black Magic LV 2" : 0,
    "Class Black Magic - Black Magic LV 3" : 0,
    "Class Black Magic - Black Magic LV 4" : 0,
    "Class Black Magic - Black Magic LV 5" : 0,
    "Class Black Magic - Black Magic LV 6" : 0,
    "Class Black Magic - Boost Max MP +25%" : 0,
    "Class Black Magic - Boost Max MP +50%" : 0,
    "Class Black Magic - Jiro - Black Magic LV 1" : 0,
    "Class Black Magic - Jiro - Black Magic LV 2" : 0,
    "Class Black Magic - Jiro - Black Magic LV 3" : 0,
    "Class Black Magic - Jiro - Black Magic LV 4" : 0,
    "Class Black Magic - Jiro - Black Magic LV 5" : 0,
    "Class Black Magic - Jiro - Black Magic LV 6" : 0,
    "Class Black Magic - Jiro - Boost Max MP +25%" : 0,
    "Class Black Magic - Jiro - Boost Max MP +50%" : 0,
    "Class Black Magic - Jiro - Regenerate MP" : 0,
    "Class Black Magic - Kluke - Black Magic LV 1" : 0,
    "Class Black Magic - Kluke - Black Magic LV 2" : 0,
    "Class Black Magic - Kluke - Black Magic LV 3" : 0,
    "Class Black Magic - Kluke - Black Magic LV 4" : 0,
    "Class Black Magic - Kluke - Black Magic LV 5" : 0,
    "Class Black Magic - Kluke - Black Magic LV 6" : 0,
    "Class Black Magic - Kluke - Boost Max MP +25%" : 0,
    "Class Black Magic - Kluke - Boost Max MP +50%" : 0,
    "Class Black Magic - Kluke - Regenerate MP" : 0,
    "Class Black Magic - Marumaro - Black Magic LV 1" : 0,
    "Class Black Magic - Marumaro - Black Magic LV 2" : 0,
    "Class Black Magic - Marumaro - Black Magic LV 3" : 0,
    "Class Black Magic - Marumaro - Black Magic LV 4" : 0,
    "Class Black Magic - Marumaro - Black Magic LV 5" : 0,
    "Class Black Magic - Marumaro - Black Magic LV 6" : 0,
    "Class Black Magic - Marumaro - Boost Max MP +25%" : 0,
    "Class Black Magic - Marumaro - Boost Max MP +50%" : 0,
    "Class Black Magic - Marumaro - Regenerate MP" : 0,
    "Class Black Magic - Regenerate MP" : 0,
    "Class Black Magic - Shu - Black Magic LV 1" : 0,
    "Class Black Magic - Shu - Black Magic LV 2" : 0,
    "Class Black Magic - Shu - Black Magic LV 3" : 0,
    "Class Black Magic - Shu - Black Magic LV 4" : 0,
    "Class Black Magic - Shu - Black Magic LV 5" : 0,
    "Class Black Magic - Shu - Black Magic LV 6" : 0,
    "Class Black Magic - Shu - Boost Max MP +25%" : 0,
    "Class Black Magic - Shu - Boost Max MP +50%" : 0,
    "Class Black Magic - Shu - Regenerate MP" : 0,
    "Class Black Magic - Zola - Black Magic LV 1" : 0,
    "Class Black Magic - Zola - Black Magic LV 2" : 0,
    "Class Black Magic - Zola - Black Magic LV 3" : 0,
    "Class Black Magic - Zola - Black Magic LV 4" : 0,
    "Class Black Magic - Zola - Black Magic LV 5" : 0,
    "Class Black Magic - Zola - Black Magic LV 6" : 0,
    "Class Black Magic - Zola - Boost Max MP +25%" : 0,
    "Class Black Magic - Zola - Boost Max MP +50%" : 0,
    "Class Black Magic - Zola - Regenerate MP" : 0,
    "Class Generalist - Accessory +1" : 0,
    "Class Generalist - Accessory +2" : 0,
    "Class Generalist - Accessory +3" : 0,
    "Class Generalist - Jiro - Accessory +1" : 0,
    "Class Generalist - Jiro - Accessory +2" : 0,
    "Class Generalist - Jiro - Accessory +3" : 0,
    "Class Generalist - Jiro - Skill +2" : 0,
    "Class Generalist - Jiro - Skill +3" : 0,
    "Class Generalist - Jiro - Skill +4" : 0,
    "Class Generalist - Jiro - Skill +5" : 0,
    "Class Generalist - Jiro - Skill +6" : 0,
    "Class Generalist - Jiro - Skill +7" : 0,
    "Class Generalist - Jiro - Skill +8" : 0,
    "Class Generalist - Kluke - Accessory +1" : 0,
    "Class Generalist - Kluke - Accessory +2" : 0,
    "Class Generalist - Kluke - Accessory +3" : 0,
    "Class Generalist - Kluke - Skill +2" : 0,
    "Class Generalist - Kluke - Skill +3" : 0,
    "Class Generalist - Kluke - Skill +4" : 0,
    "Class Generalist - Kluke - Skill +5" : 0,
    "Class Generalist - Kluke - Skill +6" : 0,
    "Class Generalist - Kluke - Skill +7" : 0,
    "Class Generalist - Kluke - Skill +8" : 0,
    "Class Generalist - Marumaro - Accessory +1" : 0,
    "Class Generalist - Marumaro - Accessory +2" : 0,
    "Class Generalist - Marumaro - Accessory +3" : 0,
    "Class Generalist - Marumaro - Skill +2" : 0,
    "Class Generalist - Marumaro - Skill +3" : 0,
    "Class Generalist - Marumaro - Skill +4" : 0,
    "Class Generalist - Marumaro - Skill +5" : 0,
    "Class Generalist - Marumaro - Skill +6" : 0,
    "Class Generalist - Marumaro - Skill +7" : 0,
    "Class Generalist - Marumaro - Skill +8" : 0,
    "Class Generalist - Shu - Accessory +1" : 0,
    "Class Generalist - Shu - Accessory +2" : 0,
    "Class Generalist - Shu - Accessory +3" : 0,
    "Class Generalist - Shu - Skill +2" : 0,
    "Class Generalist - Shu - Skill +3" : 0,
    "Class Generalist - Shu - Skill +4" : 0,
    "Class Generalist - Shu - Skill +5" : 0,
    "Class Generalist - Shu - Skill +6" : 0,
    "Class Generalist - Shu - Skill +7" : 0,
    "Class Generalist - Shu - Skill +8" : 0,
    "Class Generalist - Skill +2" : 0,
    "Class Generalist - Skill +3" : 0,
    "Class Generalist - Skill +4" : 0,
    "Class Generalist - Skill +5" : 0,
    "Class Generalist - Skill +6" : 0,
    "Class Generalist - Skill +7" : 0,
    "Class Generalist - Skill +8" : 0,
    "Class Generalist - Zola - Accessory +1" : 0,
    "Class Generalist - Zola - Accessory +2" : 0,
    "Class Generalist - Zola - Accessory +3" : 0,
    "Class Generalist - Zola - Skill +2" : 0,
    "Class Generalist - Zola - Skill +3" : 0,
    "Class Generalist - Zola - Skill +4" : 0,
    "Class Generalist - Zola - Skill +5" : 0,
    "Class Generalist - Zola - Skill +6" : 0,
    "Class Generalist - Zola - Skill +7" : 0,
    "Class Generalist - Zola - Skill +8" : 0,
    "Class Guardian - Berserker" : 0,
    "Class Guardian - Boost Max HP +25%" : 0,
    "Class Guardian - Boost Max HP +50%" : 0,
    "Class Guardian - Caution" : 0,
    "Class Guardian - Charged Defense" : 0,
    "Class Guardian - Endure" : 0,
    "Class Guardian - Guard" : 0,
    "Class Guardian - Jiro - Berserker" : 0,
    "Class Guardian - Jiro - Boost Max HP +25%" : 0,
    "Class Guardian - Jiro - Boost Max HP +50%" : 0,
    "Class Guardian - Jiro - Caution" : 0,
    "Class Guardian - Jiro - Charged Defense" : 0,
    "Class Guardian - Jiro - Endure" : 0,
    "Class Guardian - Jiro - Guard" : 0,
    "Class Guardian - Jiro - Magic Defense Up" : 0,
    "Class Guardian - Jiro - Sentinel Shield" : 0,
    "Class Guardian - Jiro - Total Guard" : 0,
    "Class Guardian - Jiro - Vigilance" : 0,
    "Class Guardian - Kluke - Berserker" : 0,
    "Class Guardian - Kluke - Boost Max HP +25%" : 0,
    "Class Guardian - Kluke - Boost Max HP +50%" : 0,
    "Class Guardian - Kluke - Caution" : 0,
    "Class Guardian - Kluke - Charged Defense" : 0,
    "Class Guardian - Kluke - Endure" : 0,
    "Class Guardian - Kluke - Guard" : 0,
    "Class Guardian - Kluke - Magic Defense Up" : 0,
    "Class Guardian - Kluke - Sentinel Shield" : 0,
    "Class Guardian - Kluke - Total Guard" : 0,
    "Class Guardian - Kluke - Vigilance" : 0,
    "Class Guardian - Magic Defense Up" : 0,
    "Class Guardian - Marumaro - Berserker" : 0,
    "Class Guardian - Marumaro - Boost Max HP +25%" : 0,
    "Class Guardian - Marumaro - Boost Max HP +50%" : 0,
    "Class Guardian - Marumaro - Caution" : 0,
    "Class Guardian - Marumaro - Charged Defense" : 0,
    "Class Guardian - Marumaro - Endure" : 0,
    "Class Guardian - Marumaro - Guard" : 0,
    "Class Guardian - Marumaro - Magic Defense Up" : 0,
    "Class Guardian - Marumaro - Sentinel Shield" : 0,
    "Class Guardian - Marumaro - Total Guard" : 0,
    "Class Guardian - Marumaro - Vigilance" : 0,
    "Class Guardian - Sentinel Shield" : 0,
    "Class Guardian - Shu - Berserker" : 0,
    "Class Guardian - Shu - Boost Max HP +25%" : 0,
    "Class Guardian - Shu - Boost Max HP +50%" : 0,
    "Class Guardian - Shu - Caution" : 0,
    "Class Guardian - Shu - Charged Defense" : 0,
    "Class Guardian - Shu - Endure" : 0,
    "Class Guardian - Shu - Guard" : 0,
    "Class Guardian - Shu - Magic Defense Up" : 0,
    "Class Guardian - Shu - Sentinel Shield" : 0,
    "Class Guardian - Shu - Total Guard" : 0,
    "Class Guardian - Shu - Vigilance" : 0,
    "Class Guardian - Total Guard" : 0,
    "Class Guardian - Vigilance" : 0,
    "Class Guardian - Zola - Berserker" : 0,
    "Class Guardian - Zola - Boost Max HP +25%" : 0,
    "Class Guardian - Zola - Boost Max HP +50%" : 0,
    "Class Guardian - Zola - Caution" : 0,
    "Class Guardian - Zola - Charged Defense" : 0,
    "Class Guardian - Zola - Endure" : 0,
    "Class Guardian - Zola - Guard" : 0,
    "Class Guardian - Zola - Magic Defense Up" : 0,
    "Class Guardian - Zola - Sentinel Shield" : 0,
    "Class Guardian - Zola - Total Guard" : 0,
    "Class Guardian - Zola - Vigilance" : 0,
    "Class Monk - Absolute Counterattack" : 0,
    "Class Monk - Attack Amp" : 0,
    "Class Monk - Attract Aura" : 0,
    "Class Monk - Battle Essence" : 0,
    "Class Monk - Charged Attack" : 0,
    "Class Monk - Counterattack Boost" : 0,
    "Class Monk - Critical Hit Lift" : 0,
    "Class Monk - Jiro - Absolute Counterattack" : 0,
    "Class Monk - Jiro - Attack Amp" : 0,
    "Class Monk - Jiro - Attract Aura" : 0,
    "Class Monk - Jiro - Battle Essence" : 0,
    "Class Monk - Jiro - Charged Attack" : 0,
    "Class Monk - Jiro - Counterattack Boost" : 0,
    "Class Monk - Jiro - Critical Hit Lift" : 0,
    "Class Monk - Jiro - Less Is More" : 0,
    "Class Monk - Jiro - Meditation" : 0,
    "Class Monk - Jiro - Repel Aura" : 0,
    "Class Monk - Kluke - Absolute Counterattack" : 0,
    "Class Monk - Kluke - Attack Amp" : 0,
    "Class Monk - Kluke - Attract Aura" : 0,
    "Class Monk - Kluke - Battle Essence" : 0,
    "Class Monk - Kluke - Charged Attack" : 0,
    "Class Monk - Kluke - Counterattack Boost" : 0,
    "Class Monk - Kluke - Critical Hit Lift" : 0,
    "Class Monk - Kluke - Less Is More" : 0,
    "Class Monk - Kluke - Meditation" : 0,
    "Class Monk - Kluke - Repel Aura" : 0,
    "Class Monk - Less Is More" : 0,
    "Class Monk - Marumaro - Absolute Counterattack" : 0,
    "Class Monk - Marumaro - Attack Amp" : 0,
    "Class Monk - Marumaro - Attract Aura" : 0,
    "Class Monk - Marumaro - Battle Essence" : 0,
    "Class Monk - Marumaro - Charged Attack" : 0,
    "Class Monk - Marumaro - Counterattack Boost" : 0,
    "Class Monk - Marumaro - Critical Hit Lift" : 0,
    "Class Monk - Marumaro - Less Is More" : 0,
    "Class Monk - Marumaro - Meditation" : 0,
    "Class Monk - Marumaro - Repel Aura" : 0,
    "Class Monk - Meditation" : 0,
    "Class Monk - Repel Aura" : 0,
    "Class Monk - Shu - Absolute Counterattack" : 0,
    "Class Monk - Shu - Attack Amp" : 0,
    "Class Monk - Shu - Attract Aura" : 0,
    "Class Monk - Shu - Battle Essence" : 0,
    "Class Monk - Shu - Charged Attack" : 0,
    "Class Monk - Shu - Counterattack Boost" : 0,
    "Class Monk - Shu - Critical Hit Lift" : 0,
    "Class Monk - Shu - Less Is More" : 0,
    "Class Monk - Shu - Meditation" : 0,
    "Class Monk - Shu - Repel Aura" : 0,
    "Class Monk - Zola - Absolute Counterattack" : 0,
    "Class Monk - Zola - Attack Amp" : 0,
    "Class Monk - Zola - Attract Aura" : 0,
    "Class Monk - Zola - Battle Essence" : 0,
    "Class Monk - Zola - Charged Attack" : 0,
    "Class Monk - Zola - Counterattack Boost" : 0,
    "Class Monk - Zola - Critical Hit Lift" : 0,
    "Class Monk - Zola - Less Is More" : 0,
    "Class Monk - Zola - Meditation" : 0,
    "Class Monk - Zola - Repel Aura" : 0,
    "Class Support Magic - Double-Cast" : 0,
    "Class Support Magic - Jiro - Double-Cast" : 0,
    "Class Support Magic - Jiro - Magic Essence" : 0,
    "Class Support Magic - Jiro - Spell Duration +50%" : 0,
    "Class Support Magic - Jiro - Support Magic LV 1" : 0,
    "Class Support Magic - Jiro - Support Magic LV 2" : 0,
    "Class Support Magic - Jiro - Support Magic LV 3" : 0,
    "Class Support Magic - Jiro - Support Magic LV 4" : 0,
    "Class Support Magic - Jiro - Support Magic LV 5" : 0,
    "Class Support Magic - Jiro - Support Magic LV 6" : 0,
    "Class Support Magic - Kluke - Double-Cast" : 0,
    "Class Support Magic - Kluke - Magic Essence" : 0,
    "Class Support Magic - Kluke - Spell Duration +50%" : 0,
    "Class Support Magic - Kluke - Support Magic LV 1" : 0,
    "Class Support Magic - Kluke - Support Magic LV 2" : 0,
    "Class Support Magic - Kluke - Support Magic LV 3" : 0,
    "Class Support Magic - Kluke - Support Magic LV 4" : 0,
    "Class Support Magic - Kluke - Support Magic LV 5" : 0,
    "Class Support Magic - Kluke - Support Magic LV 6" : 0,
    "Class Support Magic - Magic Essence" : 0,
    "Class Support Magic - Marumaro - Double-Cast" : 0,
    "Class Support Magic - Marumaro - Magic Essence" : 0,
    "Class Support Magic - Marumaro - Spell Duration +50%" : 0,
    "Class Support Magic - Marumaro - Support Magic LV 1" : 0,
    "Class Support Magic - Marumaro - Support Magic LV 2" : 0,
    "Class Support Magic - Marumaro - Support Magic LV 3" : 0,
    "Class Support Magic - Marumaro - Support Magic LV 4" : 0,
    "Class Support Magic - Marumaro - Support Magic LV 5" : 0,
    "Class Support Magic - Marumaro - Support Magic LV 6" : 0,
    "Class Support Magic - Shu - Double-Cast" : 0,
    "Class Support Magic - Shu - Magic Essence" : 0,
    "Class Support Magic - Shu - Spell Duration +50%" : 0,
    "Class Support Magic - Shu - Support Magic LV 1" : 0,
    "Class Support Magic - Shu - Support Magic LV 2" : 0,
    "Class Support Magic - Shu - Support Magic LV 3" : 0,
    "Class Support Magic - Shu - Support Magic LV 4" : 0,
    "Class Support Magic - Shu - Support Magic LV 5" : 0,
    "Class Support Magic - Shu - Support Magic LV 6" : 0,
    "Class Support Magic - Spell Duration +50%" : 0,
    "Class Support Magic - Support Magic LV 1" : 0,
    "Class Support Magic - Support Magic LV 2" : 0,
    "Class Support Magic - Support Magic LV 3" : 0,
    "Class Support Magic - Support Magic LV 4" : 0,
    "Class Support Magic - Support Magic LV 5" : 0,
    "Class Support Magic - Support Magic LV 6" : 0,
    "Class Support Magic - Zola - Double-Cast" : 0,
    "Class Support Magic - Zola - Magic Essence" : 0,
    "Class Support Magic - Zola - Spell Duration +50%" : 0,
    "Class Support Magic - Zola - Support Magic LV 1" : 0,
    "Class Support Magic - Zola - Support Magic LV 2" : 0,
    "Class Support Magic - Zola - Support Magic LV 3" : 0,
    "Class Support Magic - Zola - Support Magic LV 4" : 0,
    "Class Support Magic - Zola - Support Magic LV 5" : 0,
    "Class Support Magic - Zola - Support Magic LV 6" : 0,
    "Class Sword Master - Absorb HP" : 0,
    "Class Sword Master - Absorb MP" : 0,
    "Class Sword Master - Boost Critical Damage" : 0,
    "Class Sword Master - Jiro - Absorb HP" : 0,
    "Class Sword Master - Jiro - Absorb MP" : 0,
    "Class Sword Master - Jiro - Boost Critical Damage" : 0,
    "Class Sword Master - Jiro - Magic Sword LV 1" : 0,
    "Class Sword Master - Jiro - Magic Sword LV 2" : 0,
    "Class Sword Master - Jiro - Magic Sword LV 3" : 0,
    "Class Sword Master - Jiro - Magic Sword LV 4" : 0,
    "Class Sword Master - Jiro - Magic Sword LV 5" : 0,
    "Class Sword Master - Jiro - Magic Sword LV 6" : 0,
    "Class Sword Master - Jiro - Mow Down 1" : 0,
    "Class Sword Master - Jiro - Mow Down 2" : 0,
    "Class Sword Master - Kluke - Absorb HP" : 0,
    "Class Sword Master - Kluke - Absorb MP" : 0,
    "Class Sword Master - Kluke - Boost Critical Damage" : 0,
    "Class Sword Master - Kluke - Magic Sword LV 1" : 0,
    "Class Sword Master - Kluke - Magic Sword LV 2" : 0,
    "Class Sword Master - Kluke - Magic Sword LV 3" : 0,
    "Class Sword Master - Kluke - Magic Sword LV 4" : 0,
    "Class Sword Master - Kluke - Magic Sword LV 5" : 0,
    "Class Sword Master - Kluke - Magic Sword LV 6" : 0,
    "Class Sword Master - Kluke - Mow Down 1" : 0,
    "Class Sword Master - Kluke - Mow Down 2" : 0,
    "Class Sword Master - Magic Sword LV 1" : 0,
    "Class Sword Master - Magic Sword LV 2" : 0,
    "Class Sword Master - Magic Sword LV 3" : 0,
    "Class Sword Master - Magic Sword LV 4" : 0,
    "Class Sword Master - Magic Sword LV 5" : 0,
    "Class Sword Master - Magic Sword LV 6" : 0,
    "Class Sword Master - Marumaro - Absorb HP" : 0,
    "Class Sword Master - Marumaro - Absorb MP" : 0,
    "Class Sword Master - Marumaro - Boost Critical Damage" : 0,
    "Class Sword Master - Marumaro - Magic Sword LV 1" : 0,
    "Class Sword Master - Marumaro - Magic Sword LV 2" : 0,
    "Class Sword Master - Marumaro - Magic Sword LV 3" : 0,
    "Class Sword Master - Marumaro - Magic Sword LV 4" : 0,
    "Class Sword Master - Marumaro - Magic Sword LV 5" : 0,
    "Class Sword Master - Marumaro - Magic Sword LV 6" : 0,
    "Class Sword Master - Marumaro - Mow Down 1" : 0,
    "Class Sword Master - Marumaro - Mow Down 2" : 0,
    "Class Sword Master - Mow Down 1" : 0,
    "Class Sword Master - Mow Down 2" : 0,
    "Class Sword Master - Shu - Absorb HP" : 0,
    "Class Sword Master - Shu - Absorb MP" : 0,
    "Class Sword Master - Shu - Boost Critical Damage" : 0,
    "Class Sword Master - Shu - Magic Sword LV 1" : 0,
    "Class Sword Master - Shu - Magic Sword LV 2" : 0,
    "Class Sword Master - Shu - Magic Sword LV 3" : 0,
    "Class Sword Master - Shu - Magic Sword LV 4" : 0,
    "Class Sword Master - Shu - Magic Sword LV 5" : 0,
    "Class Sword Master - Shu - Magic Sword LV 6" : 0,
    "Class Sword Master - Shu - Mow Down 1" : 0,
    "Class Sword Master - Shu - Mow Down 2" : 0,
    "Class Sword Master - Zola - Absorb HP" : 0,
    "Class Sword Master - Zola - Absorb MP" : 0,
    "Class Sword Master - Zola - Boost Critical Damage" : 0,
    "Class Sword Master - Zola - Magic Sword LV 1" : 0,
    "Class Sword Master - Zola - Magic Sword LV 2" : 0,
    "Class Sword Master - Zola - Magic Sword LV 3" : 0,
    "Class Sword Master - Zola - Magic Sword LV 4" : 0,
    "Class Sword Master - Zola - Magic Sword LV 5" : 0,
    "Class Sword Master - Zola - Magic Sword LV 6" : 0,
    "Class Sword Master - Zola - Mow Down 1" : 0,
    "Class Sword Master - Zola - Mow Down 2" : 0,
    "Class White Magic - Double Item" : 0,
    "Class White Magic - Enhance Item Effect" : 0,
    "Class White Magic - Jiro - Double Item" : 0,
    "Class White Magic - Jiro - Enhance Item Effect" : 0,
    "Class White Magic - Jiro - Quick Magic Charge" : 0,
    "Class White Magic - Jiro - Regenerate HP" : 0,
    "Class White Magic - Jiro - Resurrection" : 0,
    "Class White Magic - Jiro - White Magic LV 1" : 0,
    "Class White Magic - Jiro - White Magic LV 2" : 0,
    "Class White Magic - Jiro - White Magic LV 3" : 0,
    "Class White Magic - Jiro - White Magic LV 4" : 0,
    "Class White Magic - Jiro - White Magic LV 5" : 0,
    "Class White Magic - Jiro - White Magic LV 6" : 0,
    "Class White Magic - Kluke - Double Item" : 0,
    "Class White Magic - Kluke - Enhance Item Effect" : 0,
    "Class White Magic - Kluke - Quick Magic Charge" : 0,
    "Class White Magic - Kluke - Regenerate HP" : 0,
    "Class White Magic - Kluke - Resurrection" : 0,
    "Class White Magic - Kluke - White Magic LV 1" : 0,
    "Class White Magic - Kluke - White Magic LV 2" : 0,
    "Class White Magic - Kluke - White Magic LV 3" : 0,
    "Class White Magic - Kluke - White Magic LV 4" : 0,
    "Class White Magic - Kluke - White Magic LV 5" : 0,
    "Class White Magic - Kluke - White Magic LV 6" : 0,
    "Class White Magic - Marumaro - Double Item" : 0,
    "Class White Magic - Marumaro - Enhance Item Effect" : 0,
    "Class White Magic - Marumaro - Quick Magic Charge" : 0,
    "Class White Magic - Marumaro - Regenerate HP" : 0,
    "Class White Magic - Marumaro - Resurrection" : 0,
    "Class White Magic - Marumaro - White Magic LV 1" : 0,
    "Class White Magic - Marumaro - White Magic LV 2" : 0,
    "Class White Magic - Marumaro - White Magic LV 3" : 0,
    "Class White Magic - Marumaro - White Magic LV 4" : 0,
    "Class White Magic - Marumaro - White Magic LV 5" : 0,
    "Class White Magic - Marumaro - White Magic LV 6" : 0,
    "Class White Magic - Quick Magic Charge" : 0,
    "Class White Magic - Regenerate HP" : 0,
    "Class White Magic - Resurrection" : 0,
    "Class White Magic - Shu - Double Item" : 0,
    "Class White Magic - Shu - Enhance Item Effect" : 0,
    "Class White Magic - Shu - Quick Magic Charge" : 0,
    "Class White Magic - Shu - Regenerate HP" : 0,
    "Class White Magic - Shu - Resurrection" : 0,
    "Class White Magic - Shu - White Magic LV 1" : 0,
    "Class White Magic - Shu - White Magic LV 2" : 0,
    "Class White Magic - Shu - White Magic LV 3" : 0,
    "Class White Magic - Shu - White Magic LV 4" : 0,
    "Class White Magic - Shu - White Magic LV 5" : 0,
    "Class White Magic - Shu - White Magic LV 6" : 0,
    "Class White Magic - White Magic LV 1" : 0,
    "Class White Magic - White Magic LV 2" : 0,
    "Class White Magic - White Magic LV 3" : 0,
    "Class White Magic - White Magic LV 4" : 0,
    "Class White Magic - White Magic LV 5" : 0,
    "Class White Magic - White Magic LV 6" : 0,
    "Class White Magic - Zola - Double Item" : 0,
    "Class White Magic - Zola - Enhance Item Effect" : 0,
    "Class White Magic - Zola - Quick Magic Charge" : 0,
    "Class White Magic - Zola - Regenerate HP" : 0,
    "Class White Magic - Zola - Resurrection" : 0,
    "Class White Magic - Zola - White Magic LV 1" : 0,
    "Class White Magic - Zola - White Magic LV 2" : 0,
    "Class White Magic - Zola - White Magic LV 3" : 0,
    "Class White Magic - Zola - White Magic LV 4" : 0,
    "Class White Magic - Zola - White Magic LV 5" : 0,
    "Class White Magic - Zola - White Magic LV 6" : 0,
    "Coating Part A" : 0,
    "Coating Part B" : 0,
    "Cookie Recipe" : 0,
    "Copper Bracelet" : 0,
    "Copper Earring" : 0,
    "Copper Necklace" : 0,
    "Creature Compendium" : 0,
    "Cross Trainers" : 0,
    "Crystal Bracelet" : 0,
    "Crystal Earring" : 0,
    "Crystal Ring" : 0,
    "Cure-All" : 0,
    "Death Earring" : 0,
    "Deep Sea Key" : 0,
    "Deodorant" : 0,
    "Devee Elixir" : 0,
    "Devee Idol" : 0,
    "Diamond-Encrusted Ring" : 0,
    "Dog Collar" : 0,
    "Earth Bracelet" : 0,
    "Earth Earring" : 0,
    "Earth Necklace" : 0,
    "Earth Ring" : 0,
    "Elevator Key" : 0,
    "Emerald" : 0,
    "Epistle of the King Ghost" : 0,
    "Eternal Engine Bracelet" : 0,
    "Eternal Engine Necklace" : 0,
    "Eternity Bracelet" : 0,
    "Eternity Earring" : 0,
    "Eternity Necklace" : 0,
    "Eternity Ring" : 0,
    "Eyepatch" : 0,
    "Fire Earring" : 0,
    "Fire Necklace" : 0,
    "Fire Ring" : 0,
    "Fireplace Key" : 0,
    "First-Aid Urn" : 0,
    "Fish-Shaped Key" : 0,
    "Flame Bracelet" : 0,
    "Flawless Amethyst" : 0,
    "Flawless Emerald" : 0,
    "Flawless Ruby" : 0,
    "Flawless Sapphire" : 0,
    "Flip-Flops" : 0,
    "Flower Shard" : 0,
    "Forbidden Crystals" : 0,
    "Fortification Elixir" : 0,
    "Fresh Garlic" : 0,
    "Gabo Leaf" : 0,
    "Gem of Jibral" : 0,
    "Generalist Heart" : 0,
    "Ghost-Crusher Bracelet" : 0,
    "Gold x 100" : 0,
    "Gold x 1000" : 0,
    "Gold x 10000" : 0,
    "Gold x 200" : 0,
    "Gold x 2000" : 0,
    "Gold x 300" : 0,
    "Gold x 3000" : 0,
    "Gold x 500" : 0,
    "Gold x 5000" : 0,
    "Golden Eternal Engine" : 0,
    "Golden Poo" : 0,
    "Gorgo Elixir" : 0,
    "Grand Amethyst" : 0,
    "Grand Emerald" : 0,
    "Grand Light Crystal" : 0,
    "Grand Ruby" : 0,
    "Grand Sapphire" : 0,
    "Grand Shadow Crystal" : 0,
    "Grand Tribes' Bracelet" : 0,
    "Grand Tribes' Earring" : 0,
    "Grand Tribes' Necklace" : 0,
    "Grand Tribes' Ring" : 0,
    "Gravitic Bracelet" : 0,
    "Gravitic Earring" : 0,
    "Gravitic Necklace" : 0,
    "Gravitic Ring" : 0,
    "Guardian Heart" : 0,
    "HP Up Elixir" : 0,
    "Head Doctor's Office Key" : 0,
    "Heatsink Parts" : 0,
    "Hexagonal Crystal" : 0,
    "Himiko's Bracelet" : 0,
    "Himiko's Earring" : 0,
    "Himiko's Necklace" : 0,
    "Himiko's Ring" : 0,
    "Infinity Bracelet" : 0,
    "Infinity Earring" : 0,
    "Infinity Necklace" : 0,
    "Infinity Ring" : 0,
    "Invisibility Elixir" : 0,
    "Iridescent Cyclone" : 0,
    "Iridescent Wind" : 0,
    "Jibral Bracelet" : 0,
    "Jibral Earring" : 0,
    "Jibral Ring" : 0,
    "Kelolon Elixir" : 0,
    "Kelolon Necklace" : 0,
    "Kelolon Powder" : 0,
    "Kerchief" : 0,
    "Key to Layer One" : 0,
    "Key to Layer Three" : 0,
    "Key to Layer Two" : 0,
    "Kimono Sash" : 0,
    "Laser Barrier Parts" : 0,
    "Leather Belt" : 0,
    "Lei" : 0,
    "Life-Crusher Bracelet" : 0,
    "Light Crystal" : 0,
    "Lock-On Upgrade Part A" : 0,
    "Lock-On Upgrade Part B" : 0,
    "Lv 1 - Flare" : 0,
    "Lv 1 - Shine" : 0,
    "Lv 2 - Dizzy" : 0,
    "Lv 2 - Resist" : 0,
    "Lv 3 - Anchor" : 0,
    "Lv 3 - Flara" : 0,
    "Lv 3 - Heala" : 0,
    "Lv 3 - Reflect" : 0,
    "Lv 3 - Winda" : 0,
    "Lv 4 - Cure Paralysis" : 0,
    "Lv 4 - Kelolon" : 0,
    "Lv 4 - Resista" : 0,
    "Lv 4 - Shadowa" : 0,
    "Lv 4 - Shina" : 0,
    "Lv 4 - Trapfloora" : 0,
    "Lv 5 - Erase" : 0,
    "Lv 5 - Flarus" : 0,
    "Lv 5 - HP Max Up" : 0,
    "Lv 5 - Healus" : 0,
    "Lv 5 - Paralyze" : 0,
    "Lv 5 - Reflecta" : 0,
    "Lv 5 - Regenera" : 0,
    "Lv 5 - Shellus" : 0,
    "Lv 5 - Shieldus" : 0,
    "Lv 5 - Slowus" : 0,
    "Lv 5 - Waterus" : 0,
    "Lv 5 - Windus" : 0,
    "Lv 6 - Cure-All" : 0,
    "Lv 6 - Curse" : 0,
    "Lv 6 - Extractus" : 0,
    "Lv 6 - Groundus" : 0,
    "Lv 6 - Magic Atk Up" : 0,
    "Lv 6 - Previve" : 0,
    "Lv 6 - Quickus" : 0,
    "Lv 6 - Resistus" : 0,
    "Lv 6 - Shadowus" : 0,
    "Lv 6 - Trapfloorus" : 0,
    "Lv 6 - Wallus" : 0,
    "Lv 6 - Zephyrus" : 0,
    "MP Boost Elixir" : 0,
    "Magic Crystal Bracelet" : 0,
    "Magic Crystal Earring" : 0,
    "Magic Crystal Necklace" : 0,
    "Magic Crystal Ring" : 0,
    "Magic Elixir" : 0,
    "Magic Life-Crusher Bracelet" : 0,
    "Magic Shoes" : 0,
    "Magical Fortification Elixir" : 0,
    "Magical Medicine" : 0,
    "Medals" : 0,
    "Medals x 10" : 0,
    "Medals x 13" : 0,
    "Medals x 15" : 0,
    "Medals x 2" : 0,
    "Medals x 20" : 0,
    "Medals x 25" : 0,
    "Medals x 3" : 0,
    "Medals x 30" : 0,
    "Medals x 4" : 0,
    "Medals x 40" : 0,
    "Medals x 5" : 0,
    "Medals x 50" : 0,
    "Medals x 6" : 0,
    "Medals x 7" : 0,
    "Medals x 8" : 0,
    "Medals x 9" : 0,
    "Medicine" : 0,
    "Mega HP Up Elixir" : 0,
    "Mega Invisibility Elixir" : 0,
    "Mega MP Up Elixir" : 0,
    "Mega Magical Medicine" : 0,
    "Mega Medicine" : 0,
    "Mental Surge" : 0,
    "Mirror Bracelet" : 0,
    "Mirror Earring" : 0,
    "Mirror Necklace" : 0,
    "Mirror Ring" : 0,
    "Missile Upgrade Part A" : 0,
    "Missile Upgrade Part B" : 0,
    "Mobility Balm" : 0,
    "Monk Heart" : 0,
    "Moody Dragon's Fang" : 0,
    "Mystery Part Alpha" : 0,
    "Mystery Part Beta" : 0,
    "Mystery Part Deux" : 0,
    "Mystery Part Gamma" : 0,
    "Mystery Part Trois" : 0,
    "Mystery Part Un" : 0,
    "Nene's Bracelet" : 0,
    "Nene's Necklace" : 0,
    "No-Ghost Device" : 0,
    "Ordeal Bracelet" : 0,
    "Ordeal Earring" : 0,
    "Ordeal Necklace" : 0,
    "Ordeal Ring" : 0,
    "Part of Eternal Engine" : 0,
    "Phantom Dragon's Fang" : 0,
    "Phoenix Talon" : 0,
    "Phoenix Wing" : 0,
    "Poison Powder" : 0,
    "Poo Bracelet" : 0,
    "Power-Swap Dart" : 0,
    "Princess' Kiss" : 0,
    "Prismatic Crystal" : 0,
    "Prismatic Cyclone Bracelet" : 0,
    "Prismatic Wind Bracelet" : 0,
    "Renew Bracelet" : 0,
    "Renew Earring" : 0,
    "Renew Necklace" : 0,
    "Renew Ring" : 0,
    "Repeater Weed" : 0,
    "Ribbon" : 0,
    "Royal's Ring" : 0,
    "Ruby" : 0,
    "Sacred Tree Shard" : 0,
    "Safe Key" : 0,
    "Sahlia's Cookie" : 0,
    "Sapphire" : 0,
    "Scarf" : 0,
    "Shabby Book" : 0,
    "Shadow Crystal" : 0,
    "Shadowstep Shoes" : 0,
    "Shell Badge" : 0,
    "Shell Earring" : 0,
    "Shield Badge" : 0,
    "Shield Earring" : 0,
    "Shoes of Hermes" : 0,
    "Shoes of the Ancients" : 0,
    "Silver Bracelet" : 0,
    "Silver Earring" : 0,
    "Silver Necklace" : 0,
    "Silver Ring" : 0,
    "Sleep Powder" : 0,
    "Spark Dragon's Fang" : 0,
    "Special Gift Card" : 0,
    "Spirit of the Elder Tree" : 0,
    "Steadiness Salve" : 0,
    "Stomach-Band" : 0,
    "Stone Bracelet" : 0,
    "Stone Earring" : 0,
    "Stone Necklace" : 0,
    "Stone Ring" : 0,
    "Stone Shoes" : 0,
    "Stone-Be-Gone" : 0,
    "Stout Garlic" : 0,
    "Sun Necklace" : 0,
    "Supermetal Earring" : 0,
    "Supermetal Necklace" : 0,
    "Support Magic Heart" : 0,
    "Sword Master Heart" : 0,
    "Tech-Crusher Bracelet" : 0,
    "The Way of the Thief" : 0,
    "Thorn Branch" : 0,
    "Thorn Grass" : 0,
    "Thorn Vines" : 0,
    "Treasure Chest Key" : 0,
    "Ultra Magical Medicine" : 0,
    "Ultra Medicine" : 0,
    "Vitality Elixir" : 0,
    "War-Mage Elixir" : 0,
    "Warp Key" : 0,
    "Warp Point Unlock - Alumaru Village" : 0,
    "Warp Point Unlock - Ancient Factory" : 0,
    "Warp Point Unlock - Ancient Hospital Ruins" : 0,
    "Warp Point Unlock - Ancient Prison - Moat" : 0,
    "Warp Point Unlock - Baroy Town" : 0,
    "Warp Point Unlock - Devour Village" : 0,
    "Warp Point Unlock - Drill Machine" : 0,
    "Warp Point Unlock - Forest Camp" : 0,
    "Warp Point Unlock - Forest of the Dead" : 0,
    "Warp Point Unlock - Gul Mountains" : 0,
    "Warp Point Unlock - Jibral Castle Town" : 0,
    "Warp Point Unlock - Kelaso Village" : 0,
    "Warp Point Unlock - Lago Village" : 0,
    "Warp Point Unlock - Lal Mountains Camp" : 0,
    "Warp Point Unlock - Laser Field" : 0,
    "Warp Point Unlock - Mecha-Robo Cube" : 0,
    "Warp Point Unlock - Mural Town" : 0,
    "Warp Point Unlock - Noluta Village" : 0,
    "Warp Point Unlock - Pachess Town" : 0,
    "Warp Point Unlock - Primitive Cube" : 0,
    "Warp Point Unlock - Primitive Cube - Cauldron Chamber" : 0,
    "Warp Point Unlock - Sea Cube" : 0,
    "Warp Point Unlock - Talta Village" : 0,
    "Water Bracelet" : 0,
    "Water Earring" : 0,
    "Water Necklace" : 0,
    "Water Ring" : 0,
    "Weapon Parts" : 0,
    "White Magic Heart" : 0,
    "Wind Bracelet" : 0,
    "Wind Earring" : 0,
    "Wind Necklace" : 0,
    "Wind Ring" : 0,
    "Zephyr Chocolate" : 0,
}

DEFAULT_ITEM_CLASSIFICATIONS = {
    "HP Up Elixir" : ItemClassification.useful,
    "Mega Medicine" : ItemClassification.useful,
    "Ancient Warrior's Bracelet" : ItemClassification.useful,
    "Magical Medicine" : ItemClassification.useful,
    "The Way of the Thief" : ItemClassification.useful,
    "Sapphire" : ItemClassification.useful,
    "Sleep Powder" : ItemClassification.useful,
    "Medals x 7" : ItemClassification.useful,
    "Ordeal Ring" : ItemClassification.useful,
    "Medals" : ItemClassification.useful,
    "Medals x 9" : ItemClassification.useful,
    "Grand Shadow Crystal" : ItemClassification.useful,
    "Ordeal Earring" : ItemClassification.useful,
    "Medals x 3" : ItemClassification.useful,
    "Flame Bracelet" : ItemClassification.useful,
    "Devee Idol" : ItemClassification.useful,
    "Ultra Medicine" : ItemClassification.useful,
    "Invisibility Elixir" : ItemClassification.useful,
    "Grand Ruby" : ItemClassification.useful,
    "Mega Magical Medicine" : ItemClassification.useful,
    "Medals x 8" : ItemClassification.useful,
    "Lv 3 - Winda" : ItemClassification.useful,
    "Gold x 2000" : ItemClassification.useful,
    "Broken Eternal Engine" : ItemClassification.useful,
    "Acorn Shoes" : ItemClassification.useful,
    "Eternal Engine Bracelet" : ItemClassification.useful,
    "Kimono Sash" : ItemClassification.useful,
    "Thorn Branch" : ItemClassification.useful,
    "Part of Eternal Engine" : ItemClassification.useful,
    "Prismatic Crystal" : ItemClassification.useful,
    "Iridescent Wind" : ItemClassification.useful,
    "Iridescent Cyclone" : ItemClassification.useful,
    "Medicine" : ItemClassification.useful,
    "Antidote" : ItemClassification.useful,
    "Ruby" : ItemClassification.useful,
    "Stone Bracelet" : ItemClassification.useful,
    "Lv 3 - Reflect" : ItemClassification.useful,
    "Mystery Part Alpha" : ItemClassification.useful,
    "Lv 3 - Anchor" : ItemClassification.useful,
    "Gorgo Elixir" : ItemClassification.useful,
    "Ancient Feather" : ItemClassification.useful,
    "Black Belt" : ItemClassification.useful,
    "Gravitic Ring" : ItemClassification.useful,
    "Eternity Earring" : ItemClassification.useful,
    "Lv 4 - Kelolon" : ItemClassification.useful,
    "Devee Elixir" : ItemClassification.useful,
    "Grand Amethyst" : ItemClassification.useful,
    "Magic Elixir" : ItemClassification.useful,
    "Grand Light Crystal" : ItemClassification.useful,
    "Repeater Weed" : ItemClassification.useful,
    "Zephyr Chocolate" : ItemClassification.useful,
    "Bow Tie" : ItemClassification.useful,
    "Medals x 5" : ItemClassification.useful,
    "Medals x 10" : ItemClassification.useful,
    "Poo Bracelet" : ItemClassification.useful,
    "Cure-All" : ItemClassification.useful,
    "Power-Swap Dart" : ItemClassification.useful,
    "Lv 6 - Groundus" : ItemClassification.useful,
    "Lv 5 - Waterus" : ItemClassification.useful,
    "Chain" : ItemClassification.useful,
    "Medals x 25" : ItemClassification.useful,
    "Grand Tribes' Necklace" : ItemClassification.useful,
    "Alacrity Elixir" : ItemClassification.useful,
    "Mirror Earring" : ItemClassification.useful,
    "Gold x 1000" : ItemClassification.useful,
    "Flawless Sapphire" : ItemClassification.useful,
    "Scarf" : ItemClassification.useful,
    "Gem of Jibral" : ItemClassification.useful,
    "MP Boost Elixir" : ItemClassification.useful,
    "Generalist Heart" : ItemClassification.useful,
    "Mega MP Up Elixir" : ItemClassification.useful,
    "Magic Shoes" : ItemClassification.useful,
    "Flawless Amethyst" : ItemClassification.useful,
    "Lv 6 - Quickus" : ItemClassification.useful,
    "Lv 6 - Zephyrus" : ItemClassification.useful,
    "Sahlia's Cookie" : ItemClassification.useful,
    "Cookie Recipe" : ItemClassification.useful,
    "Kelolon Necklace" : ItemClassification.useful,
    "Eternal Engine Necklace" : ItemClassification.useful,
    "Coating Part B" : ItemClassification.useful,
    "Ghost-Crusher Bracelet" : ItemClassification.useful,
    "Mega HP Up Elixir" : ItemClassification.useful,
    "Ultra Magical Medicine" : ItemClassification.useful,
    "Aurora Droplet" : ItemClassification.useful,
    "Fortification Elixir" : ItemClassification.useful,
    "Medals x 2" : ItemClassification.useful,
    "Eyepatch" : ItemClassification.useful,
    "Forbidden Crystals" : ItemClassification.useful,
    "Shadow Crystal" : ItemClassification.useful,
    "Light Crystal" : ItemClassification.useful,
    "Missile Upgrade Part B" : ItemClassification.useful,
    "Mirror Bracelet" : ItemClassification.useful,
    "Special Gift Card" : ItemClassification.useful,
    "Fire Ring" : ItemClassification.useful,
    "Princess' Kiss" : ItemClassification.useful,
    "Deodorant" : ItemClassification.useful,
    "Lv 3 - Heala" : ItemClassification.useful,
    "Mobility Balm" : ItemClassification.useful,
    "Ancient Phonograph" : ItemClassification.useful,
    "Thorn Grass" : ItemClassification.useful,
    "Kelolon Powder" : ItemClassification.useful,
    "Steadiness Salve" : ItemClassification.useful,
    "Grand Tribes' Earring" : ItemClassification.useful,
    "Grand Tribes' Ring" : ItemClassification.useful,
    "Mega Invisibility Elixir" : ItemClassification.useful,
    "Medals x 20" : ItemClassification.useful,
    "Body Builder's Elixir" : ItemClassification.useful,
    "Banana" : ItemClassification.useful,
    "First-Aid Urn" : ItemClassification.useful,
    "War-Mage Elixir" : ItemClassification.useful,
    "Medals x 4" : ItemClassification.useful,
    "Vitality Elixir" : ItemClassification.useful,
    "Dog Collar" : ItemClassification.useful,
    "Royal's Ring" : ItemClassification.useful,
    "Thorn Vines" : ItemClassification.useful,
    "Stout Garlic" : ItemClassification.useful,
    "Leather Belt" : ItemClassification.useful,
    "Shield Earring" : ItemClassification.useful,
    "Water Earring" : ItemClassification.useful,
    "Grand Emerald" : ItemClassification.useful,
    "Ancient Fossil" : ItemClassification.useful,
    "Lv 4 - Resista" : ItemClassification.useful,
    "Gold x 3000" : ItemClassification.useful,
    "Grand Sapphire" : ItemClassification.useful,
    "Amethyst" : ItemClassification.useful,
    "Mental Surge" : ItemClassification.useful,
    "Shell Earring" : ItemClassification.useful,
    "Shell Badge" : ItemClassification.useful,
    "Phoenix Talon" : ItemClassification.useful,
    "Barrier Magic Heart" : ItemClassification.useful,
    "Gold x 100" : ItemClassification.useful,
    "Phoenix Wing" : ItemClassification.useful,
    "Magical Fortification Elixir" : ItemClassification.useful,
    "Kelolon Elixir" : ItemClassification.useful,
    "Fireplace Key" : ItemClassification.useful,
    "Gold x 300" : ItemClassification.useful,
    "Stone Necklace" : ItemClassification.useful,
    "Bellybutton Ring of Fire" : ItemClassification.useful,
    "Creature Compendium" : ItemClassification.useful,
    "Lv 1 - Flare" : ItemClassification.useful,
    "Stone Earring" : ItemClassification.useful,
    "Cross Trainers" : ItemClassification.useful,
    "Stone Ring" : ItemClassification.useful,
    "Emerald" : ItemClassification.useful,
    "Fresh Garlic" : ItemClassification.useful,
    "Gold x 200" : ItemClassification.useful,
    "Copper Bracelet" : ItemClassification.useful,
    "Gold x 500" : ItemClassification.useful,
    "Copper Earring" : ItemClassification.useful,
    "Bellybutton Ring of Water" : ItemClassification.useful,
    "No-Ghost Device" : ItemClassification.useful,
    "Ancient Warrior's Necklace" : ItemClassification.useful,
    "Lv 1 - Shine" : ItemClassification.useful,
    "Lv 5 - Slowus" : ItemClassification.useful,
    "Lv 6 - Trapfloorus" : ItemClassification.useful,
    "Ancient Warrior's Earring" : ItemClassification.useful,
    "Head Doctor's Office Key" : ItemClassification.useful,
    "Silver Ring" : ItemClassification.useful,
    "Silver Bracelet" : ItemClassification.useful,
    "Magic Crystal Ring" : ItemClassification.useful,
    "Safe Key" : ItemClassification.useful,
    "Black Magic Heart" : ItemClassification.useful,
    "White Magic Heart" : ItemClassification.useful,
    "Silver Necklace" : ItemClassification.useful,
    "Magic Crystal Necklace" : ItemClassification.useful,
    "Lv 5 - Shellus" : ItemClassification.useful,
    "Treasure Chest Key" : ItemClassification.useful,
    "Poison Powder" : ItemClassification.useful,
    "Silver Earring" : ItemClassification.useful,
    "Magic Crystal Bracelet" : ItemClassification.useful,
    "Medals x 6" : ItemClassification.useful,
    "Hexagonal Crystal" : ItemClassification.useful,
    "Lv 3 - Flara" : ItemClassification.useful,
    "Water Necklace" : ItemClassification.useful,
    "Fish-Shaped Key" : ItemClassification.useful,
    "Flip-Flops" : ItemClassification.useful,
    "Earth Bracelet" : ItemClassification.useful,
    "Death Earring" : ItemClassification.useful,
    "Spirit of the Elder Tree" : ItemClassification.useful,
    "Water Ring" : ItemClassification.useful,
    "Lv 4 - Shina" : ItemClassification.useful,
    "Earth Necklace" : ItemClassification.useful,
    "Wind Earring" : ItemClassification.useful,
    "Earth Ring" : ItemClassification.useful,
    "Gabo Leaf" : ItemClassification.useful,
    "Wind Bracelet" : ItemClassification.useful,
    "Lv 2 - Dizzy" : ItemClassification.useful,
    "Lv 2 - Resist" : ItemClassification.useful,
    "Lv 5 - Windus" : ItemClassification.useful,
    "Medals x 40" : ItemClassification.useful,
    "Ordeal Necklace" : ItemClassification.useful,
    "Earth Earring" : ItemClassification.useful,
    "Spark Dragon's Fang" : ItemClassification.useful,
    "Flawless Ruby" : ItemClassification.useful,
    "Flawless Emerald" : ItemClassification.useful,
    "Lv 4 - Cure Paralysis" : ItemClassification.useful,
    "Fire Earring" : ItemClassification.useful,
    "Wind Necklace" : ItemClassification.useful,
    "Water Bracelet" : ItemClassification.useful,
    "Jibral Ring" : ItemClassification.useful,
    "Shabby Book" : ItemClassification.useful,
    "Jibral Earring" : ItemClassification.useful,
    "Lv 4 - Trapfloora" : ItemClassification.useful,
    "Lv 4 - Shadowa" : ItemClassification.useful,
    "Elevator Key" : ItemClassification.useful,
    "Jibral Bracelet" : ItemClassification.useful,
    "Supermetal Necklace" : ItemClassification.useful,
    "Supermetal Earring" : ItemClassification.useful,
    "Shoes of the Ancients" : ItemClassification.useful,
    "Bellybutton Ring of Wind" : ItemClassification.useful,
    "Stone Shoes" : ItemClassification.useful,
    "Ancient Sorcerer's Necklace" : ItemClassification.useful,
    "Moody Dragon's Fang" : ItemClassification.useful,
    "Crystal Ring" : ItemClassification.useful,
    "Renew Earring" : ItemClassification.useful,
    "Shoes of Hermes" : ItemClassification.useful,
    "Ballet Shoes" : ItemClassification.useful,
    "Lv 5 - Shieldus" : ItemClassification.useful,
    "Mystery Part Beta" : ItemClassification.useful,
    "Golden Eternal Engine" : ItemClassification.useful,
    "Medals x 15" : ItemClassification.useful,
    "Kerchief" : ItemClassification.useful,
    "Crystal Bracelet" : ItemClassification.useful,
    "Belt of Hermes" : ItemClassification.useful,
    "Ancient Warrior's Ring" : ItemClassification.useful,
    "Champion's Belt" : ItemClassification.useful,
    "Lv 5 - Flarus" : ItemClassification.useful,
    "Mirror Ring" : ItemClassification.useful,
    "Lv 5 - Regenera" : ItemClassification.useful,
    "Lv 6 - Resistus" : ItemClassification.useful,
    "Lv 6 - Cure-All" : ItemClassification.useful,
    "Lv 6 - Extractus" : ItemClassification.useful,
    "Lv 5 - Erase" : ItemClassification.useful,
    "Lv 5 - Healus" : ItemClassification.useful,
    "Lv 5 - Reflecta" : ItemClassification.useful,
    "Lv 5 - Paralyze" : ItemClassification.useful,
    "Lv 5 - HP Max Up" : ItemClassification.useful,
    "Mirror Necklace" : ItemClassification.useful,
    "Ribbon" : ItemClassification.useful,
    "Crystal Earring" : ItemClassification.useful,
    "Lv 6 - Curse" : ItemClassification.useful,
    "Flower Shard" : ItemClassification.useful,
    "Sacred Tree Shard" : ItemClassification.useful,
    "Gravitic Necklace" : ItemClassification.useful,
    "Magic Life-Crusher Bracelet" : ItemClassification.useful,
    "Ancient King's Ring" : ItemClassification.useful,
    "Shadowstep Shoes" : ItemClassification.useful,
    "Medals x 50" : ItemClassification.useful,
    "Gold x 10000" : ItemClassification.useful,
    "Weapon Parts" : ItemClassification.useful,
    "Key to Layer One" : ItemClassification.useful,
    "Tech-Crusher Bracelet" : ItemClassification.useful,
    "Key to Layer Two" : ItemClassification.useful,
    "Renew Bracelet" : ItemClassification.useful,
    "Key to Layer Three" : ItemClassification.useful,
    "Mystery Part Deux" : ItemClassification.useful,
    "Infinity Earring" : ItemClassification.useful,
    "Lv 6 - Shadowus" : ItemClassification.useful,
    "Deep Sea Key" : ItemClassification.useful,
    "Lv 6 - Wallus" : ItemClassification.useful,
    "Infinity Ring" : ItemClassification.useful,
    "Laser Barrier Parts" : ItemClassification.useful,
    "Lv 6 - Magic Atk Up" : ItemClassification.useful,
    "Ancient King's Necklace" : ItemClassification.useful,
    "Ancient King's Bracelet" : ItemClassification.useful,
    "Lv 6 - Previve" : ItemClassification.useful,
    "Ancient King's Earring" : ItemClassification.useful,
    "Brawler Elixir" : ItemClassification.useful,
    "Gravitic Earring" : ItemClassification.useful,
    "Eternity Bracelet" : ItemClassification.useful,
    "Gravitic Bracelet" : ItemClassification.useful,
    "Missile Upgrade Part A" : ItemClassification.useful,
    "Prismatic Cyclone Bracelet" : ItemClassification.useful,
    "Renew Ring" : ItemClassification.useful,
    "Mystery Part Gamma" : ItemClassification.useful,
    "Eternity Ring" : ItemClassification.useful,
    "Eternity Necklace" : ItemClassification.useful,
    "Life-Crusher Bracelet" : ItemClassification.useful,
    "Shield Badge" : ItemClassification.useful,
    "Lei" : ItemClassification.useful,
    "Infinity Bracelet" : ItemClassification.useful,
    "Infinity Necklace" : ItemClassification.useful,
    "Coating Part A" : ItemClassification.useful,
    "Renew Necklace" : ItemClassification.useful,
    "Monk Heart" : ItemClassification.useful,
    "Prismatic Wind Bracelet" : ItemClassification.useful,
    "Himiko's Earring" : ItemClassification.useful,
    "Guardian Heart" : ItemClassification.useful,
    "Assassin Heart" : ItemClassification.useful,
    "Himiko's Necklace" : ItemClassification.useful,
    "Support Magic Heart" : ItemClassification.useful,
    "Ancient Emblem - Moon" : ItemClassification.useful,
    "Ancient Emblem - Sun" : ItemClassification.useful,
    "Ancient Emblem - Void" : ItemClassification.useful,
    "Sword Master Heart" : ItemClassification.useful,
    "Himiko's Bracelet" : ItemClassification.useful,
    "Nene's Bracelet" : ItemClassification.useful,
    "Nene's Necklace" : ItemClassification.useful,
    "Himiko's Ring" : ItemClassification.useful,
    "All-Heart" : ItemClassification.useful,
    "Lock-On Upgrade Part A" : ItemClassification.useful,
    "Epistle of the King Ghost" : ItemClassification.useful,
    "Lock-On Upgrade Part B" : ItemClassification.useful,
    "Stomach-Band" : ItemClassification.useful,
    "Medals x 30" : ItemClassification.useful,
    "Bellybutton Ring of Earth" : ItemClassification.useful,
    "Mystery Part Un" : ItemClassification.useful,
    "Gold x 5000" : ItemClassification.useful,
    "Diamond-Encrusted Ring" : ItemClassification.useful,
    "Grand Tribes' Bracelet" : ItemClassification.useful,
    "Golden Poo" : ItemClassification.useful,
    "Autograph Paper" : ItemClassification.useful,
    "Magic Crystal Earring" : ItemClassification.useful,
    "Stone-Be-Gone" : ItemClassification.useful,
    "Copper Necklace" : ItemClassification.useful,
    "Wind Ring" : ItemClassification.useful,
    "Ordeal Bracelet" : ItemClassification.useful,
    "Fire Necklace" : ItemClassification.useful,
    "Heatsink Parts" : ItemClassification.useful,
    "Medals x 13" : ItemClassification.useful,
    "Blizzard Dragon's Fang" : ItemClassification.useful,
    "Amethyst Dragon's Fang" : ItemClassification.useful,
    "Phantom Dragon's Fang" : ItemClassification.useful,
    "Autographed Manuscript" : ItemClassification.useful,
    "Sun Necklace" : ItemClassification.useful,
    "Mystery Part Trois" : ItemClassification.useful,
    "Warp Point Unlock - Drill Machine" : ItemClassification.progression,
    "Warp Point Unlock - Ancient Hospital Ruins" : ItemClassification.progression,
    "Warp Point Unlock - Lago Village" : ItemClassification.progression,
    "Warp Point Unlock - Forest Camp" : ItemClassification.progression,
    "Warp Point Unlock - Forest of the Dead" : ItemClassification.progression,
    "Warp Point Unlock - Gul Mountains" : ItemClassification.progression,
    "Warp Point Unlock - Talta Village" : ItemClassification.progression,
    "Warp Point Unlock - Mural Town" : ItemClassification.progression,
    "Warp Point Unlock - Jibral Castle Town" : ItemClassification.progression,
    "Warp Point Unlock - Alumaru Village" : ItemClassification.progression,
    "Warp Point Unlock - Laser Field" : ItemClassification.progression,
    "Warp Point Unlock - Baroy Town" : ItemClassification.progression,
    "Warp Point Unlock - Ancient Factory" : ItemClassification.progression,
    "Warp Point Unlock - Ancient Prison - Moat" : ItemClassification.progression,
    "Warp Point Unlock - Pachess Town" : ItemClassification.progression,
    "Warp Point Unlock - Devour Village" : ItemClassification.progression,
    "Warp Point Unlock - Noluta Village" : ItemClassification.progression,
    "Warp Point Unlock - Lal Mountains Camp" : ItemClassification.progression,
    "Warp Point Unlock - Kelaso Village" : ItemClassification.progression,
    "Warp Point Unlock - Sea Cube" : ItemClassification.progression,
    "Warp Point Unlock - Mecha-Robo Cube" : ItemClassification.progression,
    "Warp Point Unlock - Primitive Cube" : ItemClassification.progression,
    "Warp Point Unlock - Primitive Cube - Cauldron Chamber" : ItemClassification.progression,
    "Warp Key" : ItemClassification.progression,
    "Class White Magic - White Magic LV 1" : ItemClassification.progression,
    "Class White Magic - Enhance Item Effect" : ItemClassification.progression,
    "Class White Magic - White Magic LV 2" : ItemClassification.progression,
    "Class White Magic - Double Item" : ItemClassification.progression,
    "Class White Magic - White Magic LV 3" : ItemClassification.progression,
    "Class White Magic - Regenerate HP" : ItemClassification.progression,
    "Class White Magic - White Magic LV 4" : ItemClassification.progression,
    "Class White Magic - White Magic LV 5" : ItemClassification.progression,
    "Class White Magic - White Magic LV 6" : ItemClassification.progression,
    "Class White Magic - Quick Magic Charge" : ItemClassification.progression,
    "Class White Magic - Resurrection" : ItemClassification.progression,
    "Class Black Magic - Black Magic LV 1" : ItemClassification.progression,
    "Class Black Magic - Regenerate MP" : ItemClassification.progression,
    "Class Black Magic - Black Magic LV 2" : ItemClassification.progression,
    "Class Black Magic - Black Magic LV 3" : ItemClassification.progression,
    "Class Black Magic - Boost Max MP +25%" : ItemClassification.progression,
    "Class Black Magic - Black Magic LV 4" : ItemClassification.progression,
    "Class Black Magic - Black Magic LV 5" : ItemClassification.progression,
    "Class Black Magic - Boost Max MP +50%" : ItemClassification.progression,
    "Class Black Magic - Black Magic LV 6" : ItemClassification.progression,
    "Class Support Magic - Support Magic LV 1" : ItemClassification.progression,
    "Class Support Magic - Support Magic LV 2" : ItemClassification.progression,
    "Class Support Magic - Support Magic LV 3" : ItemClassification.progression,
    "Class Support Magic - Spell Duration +50%" : ItemClassification.progression,
    "Class Support Magic - Support Magic LV 4" : ItemClassification.progression,
    "Class Support Magic - Support Magic LV 5" : ItemClassification.progression,
    "Class Support Magic - Magic Essence" : ItemClassification.progression,
    "Class Support Magic - Support Magic LV 6" : ItemClassification.progression,
    "Class Support Magic - Double-Cast" : ItemClassification.progression,
    "Class Barrier Magic - Barrier Magic LV 1" : ItemClassification.progression,
    "Class Barrier Magic - Field Barrier 1" : ItemClassification.progression,
    "Class Barrier Magic - Barrier Magic LV 2" : ItemClassification.progression,
    "Class Barrier Magic - Magic Fence" : ItemClassification.progression,
    "Class Barrier Magic - Barrier Magic LV 3" : ItemClassification.progression,
    "Class Barrier Magic - Barrier Magic LV 4" : ItemClassification.progression,
    "Class Barrier Magic - Field Barrier 2" : ItemClassification.progression,
    "Class Barrier Magic - Distress Barrier" : ItemClassification.progression,
    "Class Barrier Magic - Barrier Magic LV 5" : ItemClassification.progression,
    "Class Barrier Magic - Barrier Magic LV 6" : ItemClassification.progression,
    "Class Barrier Magic - Field Barrier 3" : ItemClassification.progression,
    "Class Sword Master - Magic Sword LV 1" : ItemClassification.progression,
    "Class Sword Master - Mow Down 1" : ItemClassification.progression,
    "Class Sword Master - Magic Sword LV 2" : ItemClassification.progression,
    "Class Sword Master - Absorb HP" : ItemClassification.progression,
    "Class Sword Master - Magic Sword LV 3" : ItemClassification.progression,
    "Class Sword Master - Mow Down 2" : ItemClassification.progression,
    "Class Sword Master - Magic Sword LV 4" : ItemClassification.progression,
    "Class Sword Master - Boost Critical Damage" : ItemClassification.progression,
    "Class Sword Master - Magic Sword LV 5" : ItemClassification.progression,
    "Class Sword Master - Absorb MP" : ItemClassification.progression,
    "Class Sword Master - Magic Sword LV 6" : ItemClassification.progression,
    "Class Monk - Attract Aura" : ItemClassification.progression,
    "Class Monk - Counterattack Boost" : ItemClassification.progression,
    "Class Monk - Meditation" : ItemClassification.progression,
    "Class Monk - Charged Attack" : ItemClassification.progression,
    "Class Monk - Critical Hit Lift" : ItemClassification.progression,
    "Class Monk - Battle Essence" : ItemClassification.progression,
    "Class Monk - Repel Aura" : ItemClassification.progression,
    "Class Monk - Attack Amp" : ItemClassification.progression,
    "Class Monk - Less Is More" : ItemClassification.progression,
    "Class Monk - Absolute Counterattack" : ItemClassification.progression,
    "Class Guardian - Guard" : ItemClassification.progression,
    "Class Guardian - Magic Defense Up" : ItemClassification.progression,
    "Class Guardian - Boost Max HP +25%" : ItemClassification.progression,
    "Class Guardian - Sentinel Shield" : ItemClassification.progression,
    "Class Guardian - Caution" : ItemClassification.progression,
    "Class Guardian - Charged Defense" : ItemClassification.progression,
    "Class Guardian - Vigilance" : ItemClassification.progression,
    "Class Guardian - Endure" : ItemClassification.progression,
    "Class Guardian - Boost Max HP +50%" : ItemClassification.progression,
    "Class Guardian - Total Guard" : ItemClassification.progression,
    "Class Guardian - Berserker" : ItemClassification.progression,
    "Class Assassin - Steal" : ItemClassification.progression,
    "Class Assassin - Security" : ItemClassification.progression,
    "Class Assassin - Stun Bomb" : ItemClassification.progression,
    "Class Assassin - Negotiate" : ItemClassification.progression,
    "Class Assassin - Ninja Swiftness" : ItemClassification.progression,
    "Class Assassin - Stealth" : ItemClassification.progression,
    "Class Assassin - Surprise" : ItemClassification.progression,
    "Class Assassin - Loot" : ItemClassification.progression,
    "Class Assassin - Long-Range Attack" : ItemClassification.progression,
    "Class Assassin - Control" : ItemClassification.progression,
    "Class Assassin - Treasure Hunt" : ItemClassification.progression,
    "Class Assassin - Double Strike" : ItemClassification.progression,
    "Class Generalist - Accessory +1" : ItemClassification.progression,
    "Class Generalist - Skill +2" : ItemClassification.progression,
    "Class Generalist - Skill +3" : ItemClassification.progression,
    "Class Generalist - Skill +4" : ItemClassification.progression,
    "Class Generalist - Accessory +2" : ItemClassification.progression,
    "Class Generalist - Skill +5" : ItemClassification.progression,
    "Class Generalist - Skill +6" : ItemClassification.progression,
    "Class Generalist - Skill +7" : ItemClassification.progression,
    "Class Generalist - Accessory +3" : ItemClassification.progression,
    "Class Generalist - Skill +8" : ItemClassification.progression,
    "Class White Magic - Shu - White Magic LV 1" : ItemClassification.progression,
    "Class White Magic - Shu - Enhance Item Effect" : ItemClassification.progression,
    "Class White Magic - Shu - White Magic LV 2" : ItemClassification.progression,
    "Class White Magic - Shu - Double Item" : ItemClassification.progression,
    "Class White Magic - Shu - White Magic LV 3" : ItemClassification.progression,
    "Class White Magic - Shu - Regenerate HP" : ItemClassification.progression,
    "Class White Magic - Shu - White Magic LV 4" : ItemClassification.progression,
    "Class White Magic - Shu - White Magic LV 5" : ItemClassification.progression,
    "Class White Magic - Shu - White Magic LV 6" : ItemClassification.progression,
    "Class White Magic - Shu - Quick Magic Charge" : ItemClassification.progression,
    "Class White Magic - Shu - Resurrection" : ItemClassification.progression,
    "Class White Magic - Jiro - White Magic LV 1" : ItemClassification.progression,
    "Class White Magic - Jiro - Enhance Item Effect" : ItemClassification.progression,
    "Class White Magic - Jiro - White Magic LV 2" : ItemClassification.progression,
    "Class White Magic - Jiro - Double Item" : ItemClassification.progression,
    "Class White Magic - Jiro - White Magic LV 3" : ItemClassification.progression,
    "Class White Magic - Jiro - Regenerate HP" : ItemClassification.progression,
    "Class White Magic - Jiro - White Magic LV 4" : ItemClassification.progression,
    "Class White Magic - Jiro - White Magic LV 5" : ItemClassification.progression,
    "Class White Magic - Jiro - White Magic LV 6" : ItemClassification.progression,
    "Class White Magic - Jiro - Quick Magic Charge" : ItemClassification.progression,
    "Class White Magic - Jiro - Resurrection" : ItemClassification.progression,
    "Class White Magic - Kluke - White Magic LV 1" : ItemClassification.progression,
    "Class White Magic - Kluke - Enhance Item Effect" : ItemClassification.progression,
    "Class White Magic - Kluke - White Magic LV 2" : ItemClassification.progression,
    "Class White Magic - Kluke - Double Item" : ItemClassification.progression,
    "Class White Magic - Kluke - White Magic LV 3" : ItemClassification.progression,
    "Class White Magic - Kluke - Regenerate HP" : ItemClassification.progression,
    "Class White Magic - Kluke - White Magic LV 4" : ItemClassification.progression,
    "Class White Magic - Kluke - White Magic LV 5" : ItemClassification.progression,
    "Class White Magic - Kluke - White Magic LV 6" : ItemClassification.progression,
    "Class White Magic - Kluke - Quick Magic Charge" : ItemClassification.progression,
    "Class White Magic - Kluke - Resurrection" : ItemClassification.progression,
    "Class White Magic - Marumaro - White Magic LV 1" : ItemClassification.progression,
    "Class White Magic - Marumaro - Enhance Item Effect" : ItemClassification.progression,
    "Class White Magic - Marumaro - White Magic LV 2" : ItemClassification.progression,
    "Class White Magic - Marumaro - Double Item" : ItemClassification.progression,
    "Class White Magic - Marumaro - White Magic LV 3" : ItemClassification.progression,
    "Class White Magic - Marumaro - Regenerate HP" : ItemClassification.progression,
    "Class White Magic - Marumaro - White Magic LV 4" : ItemClassification.progression,
    "Class White Magic - Marumaro - White Magic LV 5" : ItemClassification.progression,
    "Class White Magic - Marumaro - White Magic LV 6" : ItemClassification.progression,
    "Class White Magic - Marumaro - Quick Magic Charge" : ItemClassification.progression,
    "Class White Magic - Marumaro - Resurrection" : ItemClassification.progression,
    "Class White Magic - Zola - White Magic LV 1" : ItemClassification.progression,
    "Class White Magic - Zola - Enhance Item Effect" : ItemClassification.progression,
    "Class White Magic - Zola - White Magic LV 2" : ItemClassification.progression,
    "Class White Magic - Zola - Double Item" : ItemClassification.progression,
    "Class White Magic - Zola - White Magic LV 3" : ItemClassification.progression,
    "Class White Magic - Zola - Regenerate HP" : ItemClassification.progression,
    "Class White Magic - Zola - White Magic LV 4" : ItemClassification.progression,
    "Class White Magic - Zola - White Magic LV 5" : ItemClassification.progression,
    "Class White Magic - Zola - White Magic LV 6" : ItemClassification.progression,
    "Class White Magic - Zola - Quick Magic Charge" : ItemClassification.progression,
    "Class White Magic - Zola - Resurrection" : ItemClassification.progression,
    "Class Black Magic - Shu - Black Magic LV 1" : ItemClassification.progression,
    "Class Black Magic - Shu - Regenerate MP" : ItemClassification.progression,
    "Class Black Magic - Shu - Black Magic LV 2" : ItemClassification.progression,
    "Class Black Magic - Shu - Black Magic LV 3" : ItemClassification.progression,
    "Class Black Magic - Shu - Boost Max MP +25%" : ItemClassification.progression,
    "Class Black Magic - Shu - Black Magic LV 4" : ItemClassification.progression,
    "Class Black Magic - Shu - Black Magic LV 5" : ItemClassification.progression,
    "Class Black Magic - Shu - Boost Max MP +50%" : ItemClassification.progression,
    "Class Black Magic - Shu - Black Magic LV 6" : ItemClassification.progression,
    "Class Black Magic - Jiro - Black Magic LV 1" : ItemClassification.progression,
    "Class Black Magic - Jiro - Regenerate MP" : ItemClassification.progression,
    "Class Black Magic - Jiro - Black Magic LV 2" : ItemClassification.progression,
    "Class Black Magic - Jiro - Black Magic LV 3" : ItemClassification.progression,
    "Class Black Magic - Jiro - Boost Max MP +25%" : ItemClassification.progression,
    "Class Black Magic - Jiro - Black Magic LV 4" : ItemClassification.progression,
    "Class Black Magic - Jiro - Black Magic LV 5" : ItemClassification.progression,
    "Class Black Magic - Jiro - Boost Max MP +50%" : ItemClassification.progression,
    "Class Black Magic - Jiro - Black Magic LV 6" : ItemClassification.progression,
    "Class Black Magic - Kluke - Black Magic LV 1" : ItemClassification.progression,
    "Class Black Magic - Kluke - Regenerate MP" : ItemClassification.progression,
    "Class Black Magic - Kluke - Black Magic LV 2" : ItemClassification.progression,
    "Class Black Magic - Kluke - Black Magic LV 3" : ItemClassification.progression,
    "Class Black Magic - Kluke - Boost Max MP +25%" : ItemClassification.progression,
    "Class Black Magic - Kluke - Black Magic LV 4" : ItemClassification.progression,
    "Class Black Magic - Kluke - Black Magic LV 5" : ItemClassification.progression,
    "Class Black Magic - Kluke - Boost Max MP +50%" : ItemClassification.progression,
    "Class Black Magic - Kluke - Black Magic LV 6" : ItemClassification.progression,
    "Class Black Magic - Marumaro - Black Magic LV 1" : ItemClassification.progression,
    "Class Black Magic - Marumaro - Regenerate MP" : ItemClassification.progression,
    "Class Black Magic - Marumaro - Black Magic LV 2" : ItemClassification.progression,
    "Class Black Magic - Marumaro - Black Magic LV 3" : ItemClassification.progression,
    "Class Black Magic - Marumaro - Boost Max MP +25%" : ItemClassification.progression,
    "Class Black Magic - Marumaro - Black Magic LV 4" : ItemClassification.progression,
    "Class Black Magic - Marumaro - Black Magic LV 5" : ItemClassification.progression,
    "Class Black Magic - Marumaro - Boost Max MP +50%" : ItemClassification.progression,
    "Class Black Magic - Marumaro - Black Magic LV 6" : ItemClassification.progression,
    "Class Black Magic - Zola - Black Magic LV 1" : ItemClassification.progression,
    "Class Black Magic - Zola - Regenerate MP" : ItemClassification.progression,
    "Class Black Magic - Zola - Black Magic LV 2" : ItemClassification.progression,
    "Class Black Magic - Zola - Black Magic LV 3" : ItemClassification.progression,
    "Class Black Magic - Zola - Boost Max MP +25%" : ItemClassification.progression,
    "Class Black Magic - Zola - Black Magic LV 4" : ItemClassification.progression,
    "Class Black Magic - Zola - Black Magic LV 5" : ItemClassification.progression,
    "Class Black Magic - Zola - Boost Max MP +50%" : ItemClassification.progression,
    "Class Black Magic - Zola - Black Magic LV 6" : ItemClassification.progression,
    "Class Support Magic - Shu - Support Magic LV 1" : ItemClassification.progression,
    "Class Support Magic - Shu - Support Magic LV 2" : ItemClassification.progression,
    "Class Support Magic - Shu - Support Magic LV 3" : ItemClassification.progression,
    "Class Support Magic - Shu - Spell Duration +50%" : ItemClassification.progression,
    "Class Support Magic - Shu - Support Magic LV 4" : ItemClassification.progression,
    "Class Support Magic - Shu - Support Magic LV 5" : ItemClassification.progression,
    "Class Support Magic - Shu - Magic Essence" : ItemClassification.progression,
    "Class Support Magic - Shu - Support Magic LV 6" : ItemClassification.progression,
    "Class Support Magic - Shu - Double-Cast" : ItemClassification.progression,
    "Class Support Magic - Jiro - Support Magic LV 1" : ItemClassification.progression,
    "Class Support Magic - Jiro - Support Magic LV 2" : ItemClassification.progression,
    "Class Support Magic - Jiro - Support Magic LV 3" : ItemClassification.progression,
    "Class Support Magic - Jiro - Spell Duration +50%" : ItemClassification.progression,
    "Class Support Magic - Jiro - Support Magic LV 4" : ItemClassification.progression,
    "Class Support Magic - Jiro - Support Magic LV 5" : ItemClassification.progression,
    "Class Support Magic - Jiro - Magic Essence" : ItemClassification.progression,
    "Class Support Magic - Jiro - Support Magic LV 6" : ItemClassification.progression,
    "Class Support Magic - Jiro - Double-Cast" : ItemClassification.progression,
    "Class Support Magic - Kluke - Support Magic LV 1" : ItemClassification.progression,
    "Class Support Magic - Kluke - Support Magic LV 2" : ItemClassification.progression,
    "Class Support Magic - Kluke - Support Magic LV 3" : ItemClassification.progression,
    "Class Support Magic - Kluke - Spell Duration +50%" : ItemClassification.progression,
    "Class Support Magic - Kluke - Support Magic LV 4" : ItemClassification.progression,
    "Class Support Magic - Kluke - Support Magic LV 5" : ItemClassification.progression,
    "Class Support Magic - Kluke - Magic Essence" : ItemClassification.progression,
    "Class Support Magic - Kluke - Support Magic LV 6" : ItemClassification.progression,
    "Class Support Magic - Kluke - Double-Cast" : ItemClassification.progression,
    "Class Support Magic - Marumaro - Support Magic LV 1" : ItemClassification.progression,
    "Class Support Magic - Marumaro - Support Magic LV 2" : ItemClassification.progression,
    "Class Support Magic - Marumaro - Support Magic LV 3" : ItemClassification.progression,
    "Class Support Magic - Marumaro - Spell Duration +50%" : ItemClassification.progression,
    "Class Support Magic - Marumaro - Support Magic LV 4" : ItemClassification.progression,
    "Class Support Magic - Marumaro - Support Magic LV 5" : ItemClassification.progression,
    "Class Support Magic - Marumaro - Magic Essence" : ItemClassification.progression,
    "Class Support Magic - Marumaro - Support Magic LV 6" : ItemClassification.progression,
    "Class Support Magic - Marumaro - Double-Cast" : ItemClassification.progression,
    "Class Support Magic - Zola - Support Magic LV 1" : ItemClassification.progression,
    "Class Support Magic - Zola - Support Magic LV 2" : ItemClassification.progression,
    "Class Support Magic - Zola - Support Magic LV 3" : ItemClassification.progression,
    "Class Support Magic - Zola - Spell Duration +50%" : ItemClassification.progression,
    "Class Support Magic - Zola - Support Magic LV 4" : ItemClassification.progression,
    "Class Support Magic - Zola - Support Magic LV 5" : ItemClassification.progression,
    "Class Support Magic - Zola - Magic Essence" : ItemClassification.progression,
    "Class Support Magic - Zola - Support Magic LV 6" : ItemClassification.progression,
    "Class Support Magic - Zola - Double-Cast" : ItemClassification.progression,
    "Class Barrier Magic - Shu - Barrier Magic LV 1" : ItemClassification.progression,
    "Class Barrier Magic - Shu - Field Barrier 1" : ItemClassification.progression,
    "Class Barrier Magic - Shu - Barrier Magic LV 2" : ItemClassification.progression,
    "Class Barrier Magic - Shu - Magic Fence" : ItemClassification.progression,
    "Class Barrier Magic - Shu - Barrier Magic LV 3" : ItemClassification.progression,
    "Class Barrier Magic - Shu - Barrier Magic LV 4" : ItemClassification.progression,
    "Class Barrier Magic - Shu - Field Barrier 2" : ItemClassification.progression,
    "Class Barrier Magic - Shu - Distress Barrier" : ItemClassification.progression,
    "Class Barrier Magic - Shu - Barrier Magic LV 5" : ItemClassification.progression,
    "Class Barrier Magic - Shu - Barrier Magic LV 6" : ItemClassification.progression,
    "Class Barrier Magic - Shu - Field Barrier 3" : ItemClassification.progression,
    "Class Barrier Magic - Jiro - Barrier Magic LV 1" : ItemClassification.progression,
    "Class Barrier Magic - Jiro - Field Barrier 1" : ItemClassification.progression,
    "Class Barrier Magic - Jiro - Barrier Magic LV 2" : ItemClassification.progression,
    "Class Barrier Magic - Jiro - Magic Fence" : ItemClassification.progression,
    "Class Barrier Magic - Jiro - Barrier Magic LV 3" : ItemClassification.progression,
    "Class Barrier Magic - Jiro - Barrier Magic LV 4" : ItemClassification.progression,
    "Class Barrier Magic - Jiro - Field Barrier 2" : ItemClassification.progression,
    "Class Barrier Magic - Jiro - Distress Barrier" : ItemClassification.progression,
    "Class Barrier Magic - Jiro - Barrier Magic LV 5" : ItemClassification.progression,
    "Class Barrier Magic - Jiro - Barrier Magic LV 6" : ItemClassification.progression,
    "Class Barrier Magic - Jiro - Field Barrier 3" : ItemClassification.progression,
    "Class Barrier Magic - Kluke - Barrier Magic LV 1" : ItemClassification.progression,
    "Class Barrier Magic - Kluke - Field Barrier 1" : ItemClassification.progression,
    "Class Barrier Magic - Kluke - Barrier Magic LV 2" : ItemClassification.progression,
    "Class Barrier Magic - Kluke - Magic Fence" : ItemClassification.progression,
    "Class Barrier Magic - Kluke - Barrier Magic LV 3" : ItemClassification.progression,
    "Class Barrier Magic - Kluke - Barrier Magic LV 4" : ItemClassification.progression,
    "Class Barrier Magic - Kluke - Field Barrier 2" : ItemClassification.progression,
    "Class Barrier Magic - Kluke - Distress Barrier" : ItemClassification.progression,
    "Class Barrier Magic - Kluke - Barrier Magic LV 5" : ItemClassification.progression,
    "Class Barrier Magic - Kluke - Barrier Magic LV 6" : ItemClassification.progression,
    "Class Barrier Magic - Kluke - Field Barrier 3" : ItemClassification.progression,
    "Class Barrier Magic - Marumaro - Barrier Magic LV 1" : ItemClassification.progression,
    "Class Barrier Magic - Marumaro - Field Barrier 1" : ItemClassification.progression,
    "Class Barrier Magic - Marumaro - Barrier Magic LV 2" : ItemClassification.progression,
    "Class Barrier Magic - Marumaro - Magic Fence" : ItemClassification.progression,
    "Class Barrier Magic - Marumaro - Barrier Magic LV 3" : ItemClassification.progression,
    "Class Barrier Magic - Marumaro - Barrier Magic LV 4" : ItemClassification.progression,
    "Class Barrier Magic - Marumaro - Field Barrier 2" : ItemClassification.progression,
    "Class Barrier Magic - Marumaro - Distress Barrier" : ItemClassification.progression,
    "Class Barrier Magic - Marumaro - Barrier Magic LV 5" : ItemClassification.progression,
    "Class Barrier Magic - Marumaro - Barrier Magic LV 6" : ItemClassification.progression,
    "Class Barrier Magic - Marumaro - Field Barrier 3" : ItemClassification.progression,
    "Class Barrier Magic - Zola - Barrier Magic LV 1" : ItemClassification.progression,
    "Class Barrier Magic - Zola - Field Barrier 1" : ItemClassification.progression,
    "Class Barrier Magic - Zola - Barrier Magic LV 2" : ItemClassification.progression,
    "Class Barrier Magic - Zola - Magic Fence" : ItemClassification.progression,
    "Class Barrier Magic - Zola - Barrier Magic LV 3" : ItemClassification.progression,
    "Class Barrier Magic - Zola - Barrier Magic LV 4" : ItemClassification.progression,
    "Class Barrier Magic - Zola - Field Barrier 2" : ItemClassification.progression,
    "Class Barrier Magic - Zola - Distress Barrier" : ItemClassification.progression,
    "Class Barrier Magic - Zola - Barrier Magic LV 5" : ItemClassification.progression,
    "Class Barrier Magic - Zola - Barrier Magic LV 6" : ItemClassification.progression,
    "Class Barrier Magic - Zola - Field Barrier 3" : ItemClassification.progression,
    "Class Sword Master - Shu - Magic Sword LV 1" : ItemClassification.progression,
    "Class Sword Master - Shu - Mow Down 1" : ItemClassification.progression,
    "Class Sword Master - Shu - Magic Sword LV 2" : ItemClassification.progression,
    "Class Sword Master - Shu - Absorb HP" : ItemClassification.progression,
    "Class Sword Master - Shu - Magic Sword LV 3" : ItemClassification.progression,
    "Class Sword Master - Shu - Mow Down 2" : ItemClassification.progression,
    "Class Sword Master - Shu - Magic Sword LV 4" : ItemClassification.progression,
    "Class Sword Master - Shu - Boost Critical Damage" : ItemClassification.progression,
    "Class Sword Master - Shu - Magic Sword LV 5" : ItemClassification.progression,
    "Class Sword Master - Shu - Absorb MP" : ItemClassification.progression,
    "Class Sword Master - Shu - Magic Sword LV 6" : ItemClassification.progression,
    "Class Sword Master - Jiro - Magic Sword LV 1" : ItemClassification.progression,
    "Class Sword Master - Jiro - Mow Down 1" : ItemClassification.progression,
    "Class Sword Master - Jiro - Magic Sword LV 2" : ItemClassification.progression,
    "Class Sword Master - Jiro - Absorb HP" : ItemClassification.progression,
    "Class Sword Master - Jiro - Magic Sword LV 3" : ItemClassification.progression,
    "Class Sword Master - Jiro - Mow Down 2" : ItemClassification.progression,
    "Class Sword Master - Jiro - Magic Sword LV 4" : ItemClassification.progression,
    "Class Sword Master - Jiro - Boost Critical Damage" : ItemClassification.progression,
    "Class Sword Master - Jiro - Magic Sword LV 5" : ItemClassification.progression,
    "Class Sword Master - Jiro - Absorb MP" : ItemClassification.progression,
    "Class Sword Master - Jiro - Magic Sword LV 6" : ItemClassification.progression,
    "Class Sword Master - Kluke - Magic Sword LV 1" : ItemClassification.progression,
    "Class Sword Master - Kluke - Mow Down 1" : ItemClassification.progression,
    "Class Sword Master - Kluke - Magic Sword LV 2" : ItemClassification.progression,
    "Class Sword Master - Kluke - Absorb HP" : ItemClassification.progression,
    "Class Sword Master - Kluke - Magic Sword LV 3" : ItemClassification.progression,
    "Class Sword Master - Kluke - Mow Down 2" : ItemClassification.progression,
    "Class Sword Master - Kluke - Magic Sword LV 4" : ItemClassification.progression,
    "Class Sword Master - Kluke - Boost Critical Damage" : ItemClassification.progression,
    "Class Sword Master - Kluke - Magic Sword LV 5" : ItemClassification.progression,
    "Class Sword Master - Kluke - Absorb MP" : ItemClassification.progression,
    "Class Sword Master - Kluke - Magic Sword LV 6" : ItemClassification.progression,
    "Class Sword Master - Marumaro - Magic Sword LV 1" : ItemClassification.progression,
    "Class Sword Master - Marumaro - Mow Down 1" : ItemClassification.progression,
    "Class Sword Master - Marumaro - Magic Sword LV 2" : ItemClassification.progression,
    "Class Sword Master - Marumaro - Absorb HP" : ItemClassification.progression,
    "Class Sword Master - Marumaro - Magic Sword LV 3" : ItemClassification.progression,
    "Class Sword Master - Marumaro - Mow Down 2" : ItemClassification.progression,
    "Class Sword Master - Marumaro - Magic Sword LV 4" : ItemClassification.progression,
    "Class Sword Master - Marumaro - Boost Critical Damage" : ItemClassification.progression,
    "Class Sword Master - Marumaro - Magic Sword LV 5" : ItemClassification.progression,
    "Class Sword Master - Marumaro - Absorb MP" : ItemClassification.progression,
    "Class Sword Master - Marumaro - Magic Sword LV 6" : ItemClassification.progression,
    "Class Sword Master - Zola - Magic Sword LV 1" : ItemClassification.progression,
    "Class Sword Master - Zola - Mow Down 1" : ItemClassification.progression,
    "Class Sword Master - Zola - Magic Sword LV 2" : ItemClassification.progression,
    "Class Sword Master - Zola - Absorb HP" : ItemClassification.progression,
    "Class Sword Master - Zola - Magic Sword LV 3" : ItemClassification.progression,
    "Class Sword Master - Zola - Mow Down 2" : ItemClassification.progression,
    "Class Sword Master - Zola - Magic Sword LV 4" : ItemClassification.progression,
    "Class Sword Master - Zola - Boost Critical Damage" : ItemClassification.progression,
    "Class Sword Master - Zola - Magic Sword LV 5" : ItemClassification.progression,
    "Class Sword Master - Zola - Absorb MP" : ItemClassification.progression,
    "Class Sword Master - Zola - Magic Sword LV 6" : ItemClassification.progression,
    "Class Monk - Shu - Attract Aura" : ItemClassification.progression,
    "Class Monk - Shu - Counterattack Boost" : ItemClassification.progression,
    "Class Monk - Shu - Meditation" : ItemClassification.progression,
    "Class Monk - Shu - Charged Attack" : ItemClassification.progression,
    "Class Monk - Shu - Critical Hit Lift" : ItemClassification.progression,
    "Class Monk - Shu - Battle Essence" : ItemClassification.progression,
    "Class Monk - Shu - Repel Aura" : ItemClassification.progression,
    "Class Monk - Shu - Attack Amp" : ItemClassification.progression,
    "Class Monk - Shu - Less Is More" : ItemClassification.progression,
    "Class Monk - Shu - Absolute Counterattack" : ItemClassification.progression,
    "Class Monk - Jiro - Attract Aura" : ItemClassification.progression,
    "Class Monk - Jiro - Counterattack Boost" : ItemClassification.progression,
    "Class Monk - Jiro - Meditation" : ItemClassification.progression,
    "Class Monk - Jiro - Charged Attack" : ItemClassification.progression,
    "Class Monk - Jiro - Critical Hit Lift" : ItemClassification.progression,
    "Class Monk - Jiro - Battle Essence" : ItemClassification.progression,
    "Class Monk - Jiro - Repel Aura" : ItemClassification.progression,
    "Class Monk - Jiro - Attack Amp" : ItemClassification.progression,
    "Class Monk - Jiro - Less Is More" : ItemClassification.progression,
    "Class Monk - Jiro - Absolute Counterattack" : ItemClassification.progression,
    "Class Monk - Kluke - Attract Aura" : ItemClassification.progression,
    "Class Monk - Kluke - Counterattack Boost" : ItemClassification.progression,
    "Class Monk - Kluke - Meditation" : ItemClassification.progression,
    "Class Monk - Kluke - Charged Attack" : ItemClassification.progression,
    "Class Monk - Kluke - Critical Hit Lift" : ItemClassification.progression,
    "Class Monk - Kluke - Battle Essence" : ItemClassification.progression,
    "Class Monk - Kluke - Repel Aura" : ItemClassification.progression,
    "Class Monk - Kluke - Attack Amp" : ItemClassification.progression,
    "Class Monk - Kluke - Less Is More" : ItemClassification.progression,
    "Class Monk - Kluke - Absolute Counterattack" : ItemClassification.progression,
    "Class Monk - Marumaro - Attract Aura" : ItemClassification.progression,
    "Class Monk - Marumaro - Counterattack Boost" : ItemClassification.progression,
    "Class Monk - Marumaro - Meditation" : ItemClassification.progression,
    "Class Monk - Marumaro - Charged Attack" : ItemClassification.progression,
    "Class Monk - Marumaro - Critical Hit Lift" : ItemClassification.progression,
    "Class Monk - Marumaro - Battle Essence" : ItemClassification.progression,
    "Class Monk - Marumaro - Repel Aura" : ItemClassification.progression,
    "Class Monk - Marumaro - Attack Amp" : ItemClassification.progression,
    "Class Monk - Marumaro - Less Is More" : ItemClassification.progression,
    "Class Monk - Marumaro - Absolute Counterattack" : ItemClassification.progression,
    "Class Monk - Zola - Attract Aura" : ItemClassification.progression,
    "Class Monk - Zola - Counterattack Boost" : ItemClassification.progression,
    "Class Monk - Zola - Meditation" : ItemClassification.progression,
    "Class Monk - Zola - Charged Attack" : ItemClassification.progression,
    "Class Monk - Zola - Critical Hit Lift" : ItemClassification.progression,
    "Class Monk - Zola - Battle Essence" : ItemClassification.progression,
    "Class Monk - Zola - Repel Aura" : ItemClassification.progression,
    "Class Monk - Zola - Attack Amp" : ItemClassification.progression,
    "Class Monk - Zola - Less Is More" : ItemClassification.progression,
    "Class Monk - Zola - Absolute Counterattack" : ItemClassification.progression,
    "Class Guardian - Shu - Guard" : ItemClassification.progression,
    "Class Guardian - Shu - Magic Defense Up" : ItemClassification.progression,
    "Class Guardian - Shu - Boost Max HP +25%" : ItemClassification.progression,
    "Class Guardian - Shu - Sentinel Shield" : ItemClassification.progression,
    "Class Guardian - Shu - Caution" : ItemClassification.progression,
    "Class Guardian - Shu - Charged Defense" : ItemClassification.progression,
    "Class Guardian - Shu - Vigilance" : ItemClassification.progression,
    "Class Guardian - Shu - Endure" : ItemClassification.progression,
    "Class Guardian - Shu - Boost Max HP +50%" : ItemClassification.progression,
    "Class Guardian - Shu - Total Guard" : ItemClassification.progression,
    "Class Guardian - Shu - Berserker" : ItemClassification.progression,
    "Class Guardian - Jiro - Guard" : ItemClassification.progression,
    "Class Guardian - Jiro - Magic Defense Up" : ItemClassification.progression,
    "Class Guardian - Jiro - Boost Max HP +25%" : ItemClassification.progression,
    "Class Guardian - Jiro - Sentinel Shield" : ItemClassification.progression,
    "Class Guardian - Jiro - Caution" : ItemClassification.progression,
    "Class Guardian - Jiro - Charged Defense" : ItemClassification.progression,
    "Class Guardian - Jiro - Vigilance" : ItemClassification.progression,
    "Class Guardian - Jiro - Endure" : ItemClassification.progression,
    "Class Guardian - Jiro - Boost Max HP +50%" : ItemClassification.progression,
    "Class Guardian - Jiro - Total Guard" : ItemClassification.progression,
    "Class Guardian - Jiro - Berserker" : ItemClassification.progression,
    "Class Guardian - Kluke - Guard" : ItemClassification.progression,
    "Class Guardian - Kluke - Magic Defense Up" : ItemClassification.progression,
    "Class Guardian - Kluke - Boost Max HP +25%" : ItemClassification.progression,
    "Class Guardian - Kluke - Sentinel Shield" : ItemClassification.progression,
    "Class Guardian - Kluke - Caution" : ItemClassification.progression,
    "Class Guardian - Kluke - Charged Defense" : ItemClassification.progression,
    "Class Guardian - Kluke - Vigilance" : ItemClassification.progression,
    "Class Guardian - Kluke - Endure" : ItemClassification.progression,
    "Class Guardian - Kluke - Boost Max HP +50%" : ItemClassification.progression,
    "Class Guardian - Kluke - Total Guard" : ItemClassification.progression,
    "Class Guardian - Kluke - Berserker" : ItemClassification.progression,
    "Class Guardian - Marumaro - Guard" : ItemClassification.progression,
    "Class Guardian - Marumaro - Magic Defense Up" : ItemClassification.progression,
    "Class Guardian - Marumaro - Boost Max HP +25%" : ItemClassification.progression,
    "Class Guardian - Marumaro - Sentinel Shield" : ItemClassification.progression,
    "Class Guardian - Marumaro - Caution" : ItemClassification.progression,
    "Class Guardian - Marumaro - Charged Defense" : ItemClassification.progression,
    "Class Guardian - Marumaro - Vigilance" : ItemClassification.progression,
    "Class Guardian - Marumaro - Endure" : ItemClassification.progression,
    "Class Guardian - Marumaro - Boost Max HP +50%" : ItemClassification.progression,
    "Class Guardian - Marumaro - Total Guard" : ItemClassification.progression,
    "Class Guardian - Marumaro - Berserker" : ItemClassification.progression,
    "Class Guardian - Zola - Guard" : ItemClassification.progression,
    "Class Guardian - Zola - Magic Defense Up" : ItemClassification.progression,
    "Class Guardian - Zola - Boost Max HP +25%" : ItemClassification.progression,
    "Class Guardian - Zola - Sentinel Shield" : ItemClassification.progression,
    "Class Guardian - Zola - Caution" : ItemClassification.progression,
    "Class Guardian - Zola - Charged Defense" : ItemClassification.progression,
    "Class Guardian - Zola - Vigilance" : ItemClassification.progression,
    "Class Guardian - Zola - Endure" : ItemClassification.progression,
    "Class Guardian - Zola - Boost Max HP +50%" : ItemClassification.progression,
    "Class Guardian - Zola - Total Guard" : ItemClassification.progression,
    "Class Guardian - Zola - Berserker" : ItemClassification.progression,
    "Class Assassin - Shu - Steal" : ItemClassification.progression,
    "Class Assassin - Shu - Security" : ItemClassification.progression,
    "Class Assassin - Shu - Stun Bomb" : ItemClassification.progression,
    "Class Assassin - Shu - Negotiate" : ItemClassification.progression,
    "Class Assassin - Shu - Ninja Swiftness" : ItemClassification.progression,
    "Class Assassin - Shu - Stealth" : ItemClassification.progression,
    "Class Assassin - Shu - Surprise" : ItemClassification.progression,
    "Class Assassin - Shu - Loot" : ItemClassification.progression,
    "Class Assassin - Shu - Long-Range Attack" : ItemClassification.progression,
    "Class Assassin - Shu - Control" : ItemClassification.progression,
    "Class Assassin - Shu - Treasure Hunt" : ItemClassification.progression,
    "Class Assassin - Shu - Double Strike" : ItemClassification.progression,
    "Class Assassin - Jiro - Steal" : ItemClassification.progression,
    "Class Assassin - Jiro - Security" : ItemClassification.progression,
    "Class Assassin - Jiro - Stun Bomb" : ItemClassification.progression,
    "Class Assassin - Jiro - Negotiate" : ItemClassification.progression,
    "Class Assassin - Jiro - Ninja Swiftness" : ItemClassification.progression,
    "Class Assassin - Jiro - Stealth" : ItemClassification.progression,
    "Class Assassin - Jiro - Surprise" : ItemClassification.progression,
    "Class Assassin - Jiro - Loot" : ItemClassification.progression,
    "Class Assassin - Jiro - Long-Range Attack" : ItemClassification.progression,
    "Class Assassin - Jiro - Control" : ItemClassification.progression,
    "Class Assassin - Jiro - Treasure Hunt" : ItemClassification.progression,
    "Class Assassin - Jiro - Double Strike" : ItemClassification.progression,
    "Class Assassin - Kluke - Steal" : ItemClassification.progression,
    "Class Assassin - Kluke - Security" : ItemClassification.progression,
    "Class Assassin - Kluke - Stun Bomb" : ItemClassification.progression,
    "Class Assassin - Kluke - Negotiate" : ItemClassification.progression,
    "Class Assassin - Kluke - Ninja Swiftness" : ItemClassification.progression,
    "Class Assassin - Kluke - Stealth" : ItemClassification.progression,
    "Class Assassin - Kluke - Surprise" : ItemClassification.progression,
    "Class Assassin - Kluke - Loot" : ItemClassification.progression,
    "Class Assassin - Kluke - Long-Range Attack" : ItemClassification.progression,
    "Class Assassin - Kluke - Control" : ItemClassification.progression,
    "Class Assassin - Kluke - Treasure Hunt" : ItemClassification.progression,
    "Class Assassin - Kluke - Double Strike" : ItemClassification.progression,
    "Class Assassin - Marumaro - Steal" : ItemClassification.progression,
    "Class Assassin - Marumaro - Security" : ItemClassification.progression,
    "Class Assassin - Marumaro - Stun Bomb" : ItemClassification.progression,
    "Class Assassin - Marumaro - Negotiate" : ItemClassification.progression,
    "Class Assassin - Marumaro - Ninja Swiftness" : ItemClassification.progression,
    "Class Assassin - Marumaro - Stealth" : ItemClassification.progression,
    "Class Assassin - Marumaro - Surprise" : ItemClassification.progression,
    "Class Assassin - Marumaro - Loot" : ItemClassification.progression,
    "Class Assassin - Marumaro - Long-Range Attack" : ItemClassification.progression,
    "Class Assassin - Marumaro - Control" : ItemClassification.progression,
    "Class Assassin - Marumaro - Treasure Hunt" : ItemClassification.progression,
    "Class Assassin - Marumaro - Double Strike" : ItemClassification.progression,
    "Class Assassin - Zola - Steal" : ItemClassification.progression,
    "Class Assassin - Zola - Security" : ItemClassification.progression,
    "Class Assassin - Zola - Stun Bomb" : ItemClassification.progression,
    "Class Assassin - Zola - Negotiate" : ItemClassification.progression,
    "Class Assassin - Zola - Ninja Swiftness" : ItemClassification.progression,
    "Class Assassin - Zola - Stealth" : ItemClassification.progression,
    "Class Assassin - Zola - Surprise" : ItemClassification.progression,
    "Class Assassin - Zola - Loot" : ItemClassification.progression,
    "Class Assassin - Zola - Long-Range Attack" : ItemClassification.progression,
    "Class Assassin - Zola - Control" : ItemClassification.progression,
    "Class Assassin - Zola - Treasure Hunt" : ItemClassification.progression,
    "Class Assassin - Zola - Double Strike" : ItemClassification.progression,
    "Class Generalist - Shu - Accessory +1" : ItemClassification.progression,
    "Class Generalist - Shu - Skill +2" : ItemClassification.progression,
    "Class Generalist - Shu - Skill +3" : ItemClassification.progression,
    "Class Generalist - Shu - Skill +4" : ItemClassification.progression,
    "Class Generalist - Shu - Accessory +2" : ItemClassification.progression,
    "Class Generalist - Shu - Skill +5" : ItemClassification.progression,
    "Class Generalist - Shu - Skill +6" : ItemClassification.progression,
    "Class Generalist - Shu - Skill +7" : ItemClassification.progression,
    "Class Generalist - Shu - Accessory +3" : ItemClassification.progression,
    "Class Generalist - Shu - Skill +8" : ItemClassification.progression,
    "Class Generalist - Jiro - Accessory +1" : ItemClassification.progression,
    "Class Generalist - Jiro - Skill +2" : ItemClassification.progression,
    "Class Generalist - Jiro - Skill +3" : ItemClassification.progression,
    "Class Generalist - Jiro - Skill +4" : ItemClassification.progression,
    "Class Generalist - Jiro - Accessory +2" : ItemClassification.progression,
    "Class Generalist - Jiro - Skill +5" : ItemClassification.progression,
    "Class Generalist - Jiro - Skill +6" : ItemClassification.progression,
    "Class Generalist - Jiro - Skill +7" : ItemClassification.progression,
    "Class Generalist - Jiro - Accessory +3" : ItemClassification.progression,
    "Class Generalist - Jiro - Skill +8" : ItemClassification.progression,
    "Class Generalist - Kluke - Accessory +1" : ItemClassification.progression,
    "Class Generalist - Kluke - Skill +2" : ItemClassification.progression,
    "Class Generalist - Kluke - Skill +3" : ItemClassification.progression,
    "Class Generalist - Kluke - Skill +4" : ItemClassification.progression,
    "Class Generalist - Kluke - Accessory +2" : ItemClassification.progression,
    "Class Generalist - Kluke - Skill +5" : ItemClassification.progression,
    "Class Generalist - Kluke - Skill +6" : ItemClassification.progression,
    "Class Generalist - Kluke - Skill +7" : ItemClassification.progression,
    "Class Generalist - Kluke - Accessory +3" : ItemClassification.progression,
    "Class Generalist - Kluke - Skill +8" : ItemClassification.progression,
    "Class Generalist - Marumaro - Accessory +1" : ItemClassification.progression,
    "Class Generalist - Marumaro - Skill +2" : ItemClassification.progression,
    "Class Generalist - Marumaro - Skill +3" : ItemClassification.progression,
    "Class Generalist - Marumaro - Skill +4" : ItemClassification.progression,
    "Class Generalist - Marumaro - Accessory +2" : ItemClassification.progression,
    "Class Generalist - Marumaro - Skill +5" : ItemClassification.progression,
    "Class Generalist - Marumaro - Skill +6" : ItemClassification.progression,
    "Class Generalist - Marumaro - Skill +7" : ItemClassification.progression,
    "Class Generalist - Marumaro - Accessory +3" : ItemClassification.progression,
    "Class Generalist - Marumaro - Skill +8" : ItemClassification.progression,
    "Class Generalist - Zola - Accessory +1" : ItemClassification.progression,
    "Class Generalist - Zola - Skill +2" : ItemClassification.progression,
    "Class Generalist - Zola - Skill +3" : ItemClassification.progression,
    "Class Generalist - Zola - Skill +4" : ItemClassification.progression,
    "Class Generalist - Zola - Accessory +2" : ItemClassification.progression,
    "Class Generalist - Zola - Skill +5" : ItemClassification.progression,
    "Class Generalist - Zola - Skill +6" : ItemClassification.progression,
    "Class Generalist - Zola - Skill +7" : ItemClassification.progression,
    "Class Generalist - Zola - Accessory +3" : ItemClassification.progression,
    "Class Generalist - Zola - Skill +8" : ItemClassification.progression,
}

class BlueDragonItem(Item):
    game = "Blue Dragon"

def get_random_filler_item_name(world: BlueDragonWorld) -> str:
    return "Nothing"

def create_item_with_correct_classification(world: BlueDragonWorld, name: str) -> BlueDragonItem:
    classification = DEFAULT_ITEM_CLASSIFICATIONS[name]

    return BlueDragonItem(name, classification, ITEM_NAME_TO_ID[name], world.player)

def create_all_items(world: BlueDragonWorld) -> None:
    itempool: list[Item] = []

    # Generated Items

    if world.options.chestsanity == "true":
        itempool.append(world.create_item("HP Up Elixir"))
        itempool.append(world.create_item("HP Up Elixir"))
        itempool.append(world.create_item("HP Up Elixir"))
        itempool.append(world.create_item("HP Up Elixir"))
        itempool.append(world.create_item("HP Up Elixir"))
        itempool.append(world.create_item("HP Up Elixir"))
        itempool.append(world.create_item("HP Up Elixir"))
        itempool.append(world.create_item("HP Up Elixir"))
        itempool.append(world.create_item("HP Up Elixir"))
        itempool.append(world.create_item("HP Up Elixir"))
        itempool.append(world.create_item("HP Up Elixir"))
        itempool.append(world.create_item("HP Up Elixir"))
        itempool.append(world.create_item("HP Up Elixir"))
        itempool.append(world.create_item("HP Up Elixir"))
        itempool.append(world.create_item("HP Up Elixir"))
        itempool.append(world.create_item("HP Up Elixir"))
        itempool.append(world.create_item("Mega Medicine"))
        itempool.append(world.create_item("Mega Medicine"))
        itempool.append(world.create_item("Mega Medicine"))
        itempool.append(world.create_item("Mega Medicine"))
        itempool.append(world.create_item("Mega Medicine"))
        itempool.append(world.create_item("Ancient Warrior's Bracelet"))
        itempool.append(world.create_item("Ancient Warrior's Bracelet"))
        itempool.append(world.create_item("Magical Medicine"))
        itempool.append(world.create_item("Magical Medicine"))
        itempool.append(world.create_item("Magical Medicine"))
        itempool.append(world.create_item("Magical Medicine"))
        itempool.append(world.create_item("Magical Medicine"))
        itempool.append(world.create_item("Magical Medicine"))
        itempool.append(world.create_item("Magical Medicine"))
        itempool.append(world.create_item("Magical Medicine"))
        itempool.append(world.create_item("Magical Medicine"))
        itempool.append(world.create_item("Magical Medicine"))
        itempool.append(world.create_item("The Way of the Thief"))
        itempool.append(world.create_item("The Way of the Thief"))
        itempool.append(world.create_item("The Way of the Thief"))
        itempool.append(world.create_item("The Way of the Thief"))
        itempool.append(world.create_item("The Way of the Thief"))
        itempool.append(world.create_item("The Way of the Thief"))
        itempool.append(world.create_item("The Way of the Thief"))
        itempool.append(world.create_item("Sapphire"))
        itempool.append(world.create_item("Sapphire"))
        itempool.append(world.create_item("Sapphire"))
        itempool.append(world.create_item("Sapphire"))
        itempool.append(world.create_item("Sleep Powder"))
        itempool.append(world.create_item("Sleep Powder"))
        itempool.append(world.create_item("Sleep Powder"))
        itempool.append(world.create_item("Sleep Powder"))
        itempool.append(world.create_item("Sleep Powder"))
        itempool.append(world.create_item("Sleep Powder"))
        itempool.append(world.create_item("Sleep Powder"))
        itempool.append(world.create_item("Medals x 7"))
        itempool.append(world.create_item("Medals x 7"))
        itempool.append(world.create_item("Medals x 7"))
        itempool.append(world.create_item("Medals x 7"))
        itempool.append(world.create_item("Medals x 7"))
        itempool.append(world.create_item("Medals x 7"))
        itempool.append(world.create_item("Medals x 7"))
        itempool.append(world.create_item("Medals x 7"))
        itempool.append(world.create_item("Medals x 7"))
        itempool.append(world.create_item("Medals x 7"))
        itempool.append(world.create_item("Medals x 7"))
        itempool.append(world.create_item("Medals x 7"))
        itempool.append(world.create_item("Medals x 7"))
        itempool.append(world.create_item("Medals x 7"))
        itempool.append(world.create_item("Medals x 7"))
        itempool.append(world.create_item("Medals x 7"))
        itempool.append(world.create_item("Medals x 7"))
        itempool.append(world.create_item("Medals x 7"))
        itempool.append(world.create_item("Medals x 7"))
        itempool.append(world.create_item("Medals x 7"))
        itempool.append(world.create_item("Medals x 7"))
        itempool.append(world.create_item("Medals x 7"))
        itempool.append(world.create_item("Medals x 7"))
        itempool.append(world.create_item("Medals x 7"))
        itempool.append(world.create_item("Medals x 7"))
        itempool.append(world.create_item("Medals x 7"))
        itempool.append(world.create_item("Medals x 7"))
        itempool.append(world.create_item("Medals x 7"))
        itempool.append(world.create_item("Ordeal Ring"))
        itempool.append(world.create_item("Ordeal Ring"))
        itempool.append(world.create_item("Ordeal Ring"))
        itempool.append(world.create_item("Ordeal Ring"))
        itempool.append(world.create_item("Medals"))
        itempool.append(world.create_item("Medals"))
        itempool.append(world.create_item("Medals"))
        itempool.append(world.create_item("Medals"))
        itempool.append(world.create_item("Medals"))
        itempool.append(world.create_item("Medals"))
        itempool.append(world.create_item("Medals"))
        itempool.append(world.create_item("Medals"))
        itempool.append(world.create_item("Medals"))
        itempool.append(world.create_item("Medals"))
        itempool.append(world.create_item("Medals"))
        itempool.append(world.create_item("Medals"))
        itempool.append(world.create_item("Medals"))
        itempool.append(world.create_item("Medals"))
        itempool.append(world.create_item("Medals"))
        itempool.append(world.create_item("Medals"))
        itempool.append(world.create_item("Medals"))
        itempool.append(world.create_item("Medals"))
        itempool.append(world.create_item("Medals"))
        itempool.append(world.create_item("Medals"))
        itempool.append(world.create_item("Medals"))
        itempool.append(world.create_item("Medals x 9"))
        itempool.append(world.create_item("Medals x 9"))
        itempool.append(world.create_item("Medals x 9"))
        itempool.append(world.create_item("Medals x 9"))
        itempool.append(world.create_item("Medals x 9"))
        itempool.append(world.create_item("Medals x 9"))
        itempool.append(world.create_item("Medals x 9"))
        itempool.append(world.create_item("Medals x 9"))
        itempool.append(world.create_item("Medals x 9"))
        itempool.append(world.create_item("Medals x 9"))
        itempool.append(world.create_item("Medals x 9"))
        itempool.append(world.create_item("Medals x 9"))
        itempool.append(world.create_item("Medals x 9"))
        itempool.append(world.create_item("Medals x 9"))
        itempool.append(world.create_item("Medals x 9"))
        itempool.append(world.create_item("Medals x 9"))
        itempool.append(world.create_item("Medals x 9"))
        itempool.append(world.create_item("Medals x 9"))
        itempool.append(world.create_item("Medals x 9"))
        itempool.append(world.create_item("Grand Shadow Crystal"))
        itempool.append(world.create_item("Grand Shadow Crystal"))
        itempool.append(world.create_item("Grand Shadow Crystal"))
        itempool.append(world.create_item("Grand Shadow Crystal"))
        itempool.append(world.create_item("Grand Shadow Crystal"))
        itempool.append(world.create_item("Grand Shadow Crystal"))
        itempool.append(world.create_item("Grand Shadow Crystal"))
        itempool.append(world.create_item("Grand Shadow Crystal"))
        itempool.append(world.create_item("Grand Shadow Crystal"))
        itempool.append(world.create_item("Grand Shadow Crystal"))
        itempool.append(world.create_item("Grand Shadow Crystal"))
        itempool.append(world.create_item("Grand Shadow Crystal"))
        itempool.append(world.create_item("Grand Shadow Crystal"))
        itempool.append(world.create_item("Grand Shadow Crystal"))
        itempool.append(world.create_item("Grand Shadow Crystal"))
        itempool.append(world.create_item("Grand Shadow Crystal"))
        itempool.append(world.create_item("Grand Shadow Crystal"))
        itempool.append(world.create_item("Grand Shadow Crystal"))
        itempool.append(world.create_item("Ordeal Earring"))
        itempool.append(world.create_item("Ordeal Earring"))
        itempool.append(world.create_item("Ordeal Earring"))
        itempool.append(world.create_item("Ordeal Earring"))
        itempool.append(world.create_item("Medals x 3"))
        itempool.append(world.create_item("Medals x 3"))
        itempool.append(world.create_item("Medals x 3"))
        itempool.append(world.create_item("Medals x 3"))
        itempool.append(world.create_item("Medals x 3"))
        itempool.append(world.create_item("Medals x 3"))
        itempool.append(world.create_item("Medals x 3"))
        itempool.append(world.create_item("Medals x 3"))
        itempool.append(world.create_item("Medals x 3"))
        itempool.append(world.create_item("Medals x 3"))
        itempool.append(world.create_item("Medals x 3"))
        itempool.append(world.create_item("Medals x 3"))
        itempool.append(world.create_item("Medals x 3"))
        itempool.append(world.create_item("Medals x 3"))
        itempool.append(world.create_item("Medals x 3"))
        itempool.append(world.create_item("Medals x 3"))
        itempool.append(world.create_item("Medals x 3"))
        itempool.append(world.create_item("Medals x 3"))
        itempool.append(world.create_item("Medals x 3"))
        itempool.append(world.create_item("Medals x 3"))
        itempool.append(world.create_item("Medals x 3"))
        itempool.append(world.create_item("Medals x 3"))
        itempool.append(world.create_item("Medals x 3"))
        itempool.append(world.create_item("Medals x 3"))
        itempool.append(world.create_item("Medals x 3"))
        itempool.append(world.create_item("Flame Bracelet"))
        itempool.append(world.create_item("Flame Bracelet"))
        itempool.append(world.create_item("Devee Idol"))
        itempool.append(world.create_item("Ultra Medicine"))
        itempool.append(world.create_item("Ultra Medicine"))
        itempool.append(world.create_item("Ultra Medicine"))
        itempool.append(world.create_item("Ultra Medicine"))
        itempool.append(world.create_item("Ultra Medicine"))
        itempool.append(world.create_item("Ultra Medicine"))
        itempool.append(world.create_item("Ultra Medicine"))
        itempool.append(world.create_item("Ultra Medicine"))
        itempool.append(world.create_item("Ultra Medicine"))
        itempool.append(world.create_item("Ultra Medicine"))
        itempool.append(world.create_item("Ultra Medicine"))
        itempool.append(world.create_item("Invisibility Elixir"))
        itempool.append(world.create_item("Invisibility Elixir"))
        itempool.append(world.create_item("Invisibility Elixir"))
        itempool.append(world.create_item("Invisibility Elixir"))
        itempool.append(world.create_item("Grand Ruby"))
        itempool.append(world.create_item("Grand Ruby"))
        itempool.append(world.create_item("Grand Ruby"))
        itempool.append(world.create_item("Grand Ruby"))
        itempool.append(world.create_item("Grand Ruby"))
        itempool.append(world.create_item("Grand Ruby"))
        itempool.append(world.create_item("Grand Ruby"))
        itempool.append(world.create_item("Grand Ruby"))
        itempool.append(world.create_item("Mega Magical Medicine"))
        itempool.append(world.create_item("Mega Magical Medicine"))
        itempool.append(world.create_item("Mega Magical Medicine"))
        itempool.append(world.create_item("Mega Magical Medicine"))
        itempool.append(world.create_item("Mega Magical Medicine"))
        itempool.append(world.create_item("Mega Magical Medicine"))
        itempool.append(world.create_item("Mega Magical Medicine"))
        itempool.append(world.create_item("Mega Magical Medicine"))
        itempool.append(world.create_item("Mega Magical Medicine"))
        itempool.append(world.create_item("Mega Magical Medicine"))
        itempool.append(world.create_item("Mega Magical Medicine"))
        itempool.append(world.create_item("Mega Magical Medicine"))
        itempool.append(world.create_item("Mega Magical Medicine"))
        itempool.append(world.create_item("Mega Magical Medicine"))
        itempool.append(world.create_item("Medals x 8"))
        itempool.append(world.create_item("Medals x 8"))
        itempool.append(world.create_item("Medals x 8"))
        itempool.append(world.create_item("Medals x 8"))
        itempool.append(world.create_item("Medals x 8"))
        itempool.append(world.create_item("Medals x 8"))
        itempool.append(world.create_item("Medals x 8"))
        itempool.append(world.create_item("Medals x 8"))
        itempool.append(world.create_item("Medals x 8"))
        itempool.append(world.create_item("Lv 3 - Winda"))
        itempool.append(world.create_item("Lv 3 - Winda"))
        itempool.append(world.create_item("Lv 3 - Winda"))
        itempool.append(world.create_item("Lv 3 - Winda"))
        itempool.append(world.create_item("Gold x 2000"))
        itempool.append(world.create_item("Gold x 2000"))
        itempool.append(world.create_item("Gold x 2000"))
        itempool.append(world.create_item("Gold x 2000"))
        itempool.append(world.create_item("Gold x 2000"))
        itempool.append(world.create_item("Broken Eternal Engine"))
        itempool.append(world.create_item("Broken Eternal Engine"))
        itempool.append(world.create_item("Broken Eternal Engine"))
        itempool.append(world.create_item("Broken Eternal Engine"))
        itempool.append(world.create_item("Broken Eternal Engine"))
        itempool.append(world.create_item("Broken Eternal Engine"))
        itempool.append(world.create_item("Broken Eternal Engine"))
        itempool.append(world.create_item("Broken Eternal Engine"))
        itempool.append(world.create_item("Broken Eternal Engine"))
        itempool.append(world.create_item("Broken Eternal Engine"))
        itempool.append(world.create_item("Broken Eternal Engine"))
        itempool.append(world.create_item("Broken Eternal Engine"))
        itempool.append(world.create_item("Broken Eternal Engine"))
        itempool.append(world.create_item("Broken Eternal Engine"))
        itempool.append(world.create_item("Broken Eternal Engine"))
        itempool.append(world.create_item("Broken Eternal Engine"))
        itempool.append(world.create_item("Broken Eternal Engine"))
        itempool.append(world.create_item("Acorn Shoes"))
        itempool.append(world.create_item("Eternal Engine Bracelet"))
        itempool.append(world.create_item("Kimono Sash"))
        itempool.append(world.create_item("Kimono Sash"))
        itempool.append(world.create_item("Thorn Branch"))
        itempool.append(world.create_item("Thorn Branch"))
        itempool.append(world.create_item("Thorn Branch"))
        itempool.append(world.create_item("Thorn Branch"))
        itempool.append(world.create_item("Thorn Branch"))
        itempool.append(world.create_item("Thorn Branch"))
        itempool.append(world.create_item("Thorn Branch"))
        itempool.append(world.create_item("Thorn Branch"))
        itempool.append(world.create_item("Thorn Branch"))
        itempool.append(world.create_item("Thorn Branch"))
        itempool.append(world.create_item("Thorn Branch"))
        itempool.append(world.create_item("Thorn Branch"))
        itempool.append(world.create_item("Thorn Branch"))
        itempool.append(world.create_item("Part of Eternal Engine"))
        itempool.append(world.create_item("Part of Eternal Engine"))
        itempool.append(world.create_item("Part of Eternal Engine"))
        itempool.append(world.create_item("Part of Eternal Engine"))
        itempool.append(world.create_item("Part of Eternal Engine"))
        itempool.append(world.create_item("Part of Eternal Engine"))
        itempool.append(world.create_item("Part of Eternal Engine"))
        itempool.append(world.create_item("Part of Eternal Engine"))
        itempool.append(world.create_item("Part of Eternal Engine"))
        itempool.append(world.create_item("Part of Eternal Engine"))
        itempool.append(world.create_item("Part of Eternal Engine"))
        itempool.append(world.create_item("Part of Eternal Engine"))
        itempool.append(world.create_item("Part of Eternal Engine"))
        itempool.append(world.create_item("Part of Eternal Engine"))
        itempool.append(world.create_item("Part of Eternal Engine"))
        itempool.append(world.create_item("Part of Eternal Engine"))
        itempool.append(world.create_item("Part of Eternal Engine"))
        itempool.append(world.create_item("Part of Eternal Engine"))
        itempool.append(world.create_item("Part of Eternal Engine"))
        itempool.append(world.create_item("Prismatic Crystal"))
        itempool.append(world.create_item("Prismatic Crystal"))
        itempool.append(world.create_item("Prismatic Crystal"))
        itempool.append(world.create_item("Prismatic Crystal"))
        itempool.append(world.create_item("Prismatic Crystal"))
        itempool.append(world.create_item("Prismatic Crystal"))
        itempool.append(world.create_item("Prismatic Crystal"))
        itempool.append(world.create_item("Prismatic Crystal"))
        itempool.append(world.create_item("Prismatic Crystal"))
        itempool.append(world.create_item("Prismatic Crystal"))
        itempool.append(world.create_item("Prismatic Crystal"))
        itempool.append(world.create_item("Prismatic Crystal"))
        itempool.append(world.create_item("Prismatic Crystal"))
        itempool.append(world.create_item("Prismatic Crystal"))
        itempool.append(world.create_item("Prismatic Crystal"))
        itempool.append(world.create_item("Iridescent Wind"))
        itempool.append(world.create_item("Iridescent Wind"))
        itempool.append(world.create_item("Iridescent Wind"))
        itempool.append(world.create_item("Iridescent Wind"))
        itempool.append(world.create_item("Iridescent Wind"))
        itempool.append(world.create_item("Iridescent Wind"))
        itempool.append(world.create_item("Iridescent Wind"))
        itempool.append(world.create_item("Iridescent Wind"))
        itempool.append(world.create_item("Iridescent Wind"))
        itempool.append(world.create_item("Iridescent Wind"))
        itempool.append(world.create_item("Iridescent Wind"))
        itempool.append(world.create_item("Iridescent Wind"))
        itempool.append(world.create_item("Iridescent Wind"))
        itempool.append(world.create_item("Iridescent Wind"))
        itempool.append(world.create_item("Iridescent Wind"))
        itempool.append(world.create_item("Iridescent Wind"))
        itempool.append(world.create_item("Iridescent Wind"))
        itempool.append(world.create_item("Iridescent Wind"))
        itempool.append(world.create_item("Iridescent Wind"))
        itempool.append(world.create_item("Iridescent Cyclone"))
        itempool.append(world.create_item("Iridescent Cyclone"))
        itempool.append(world.create_item("Iridescent Cyclone"))
        itempool.append(world.create_item("Iridescent Cyclone"))
        itempool.append(world.create_item("Iridescent Cyclone"))
        itempool.append(world.create_item("Iridescent Cyclone"))
        itempool.append(world.create_item("Iridescent Cyclone"))
        itempool.append(world.create_item("Iridescent Cyclone"))
        itempool.append(world.create_item("Iridescent Cyclone"))
        itempool.append(world.create_item("Iridescent Cyclone"))
        itempool.append(world.create_item("Iridescent Cyclone"))
        itempool.append(world.create_item("Iridescent Cyclone"))
        itempool.append(world.create_item("Iridescent Cyclone"))
        itempool.append(world.create_item("Iridescent Cyclone"))
        itempool.append(world.create_item("Iridescent Cyclone"))
        itempool.append(world.create_item("Iridescent Cyclone"))
        itempool.append(world.create_item("Iridescent Cyclone"))
        itempool.append(world.create_item("Iridescent Cyclone"))
        itempool.append(world.create_item("Medicine"))
        itempool.append(world.create_item("Medicine"))
        itempool.append(world.create_item("Medicine"))
        itempool.append(world.create_item("Medicine"))
        itempool.append(world.create_item("Medicine"))
        itempool.append(world.create_item("Medicine"))
        itempool.append(world.create_item("Medicine"))
        itempool.append(world.create_item("Medicine"))
        itempool.append(world.create_item("Medicine"))
        itempool.append(world.create_item("Medicine"))
        itempool.append(world.create_item("Medicine"))
        itempool.append(world.create_item("Medicine"))
        itempool.append(world.create_item("Medicine"))
        itempool.append(world.create_item("Medicine"))
        itempool.append(world.create_item("Medicine"))
        itempool.append(world.create_item("Medicine"))
        itempool.append(world.create_item("Antidote"))
        itempool.append(world.create_item("Antidote"))
        itempool.append(world.create_item("Antidote"))
        itempool.append(world.create_item("Antidote"))
        itempool.append(world.create_item("Antidote"))
        itempool.append(world.create_item("Antidote"))
        itempool.append(world.create_item("Antidote"))
        itempool.append(world.create_item("Antidote"))
        itempool.append(world.create_item("Antidote"))
        itempool.append(world.create_item("Antidote"))
        itempool.append(world.create_item("Antidote"))
        itempool.append(world.create_item("Antidote"))
        itempool.append(world.create_item("Antidote"))
        itempool.append(world.create_item("Ruby"))
        itempool.append(world.create_item("Ruby"))
        itempool.append(world.create_item("Ruby"))
        itempool.append(world.create_item("Ruby"))
        itempool.append(world.create_item("Ruby"))
        itempool.append(world.create_item("Ruby"))
        itempool.append(world.create_item("Stone Bracelet"))
        itempool.append(world.create_item("Stone Bracelet"))
        itempool.append(world.create_item("Stone Bracelet"))
        itempool.append(world.create_item("Stone Bracelet"))
        itempool.append(world.create_item("Lv 3 - Reflect"))
        itempool.append(world.create_item("Mystery Part Alpha"))
        itempool.append(world.create_item("Lv 3 - Anchor"))
        itempool.append(world.create_item("Gorgo Elixir"))
        itempool.append(world.create_item("Gorgo Elixir"))
        itempool.append(world.create_item("Gorgo Elixir"))
        itempool.append(world.create_item("Gorgo Elixir"))
        itempool.append(world.create_item("Gorgo Elixir"))
        itempool.append(world.create_item("Gorgo Elixir"))
        itempool.append(world.create_item("Gorgo Elixir"))
        itempool.append(world.create_item("Gorgo Elixir"))
        itempool.append(world.create_item("Gorgo Elixir"))
        itempool.append(world.create_item("Ancient Feather"))
        itempool.append(world.create_item("Ancient Feather"))
        itempool.append(world.create_item("Ancient Feather"))
        itempool.append(world.create_item("Ancient Feather"))
        itempool.append(world.create_item("Ancient Feather"))
        itempool.append(world.create_item("Ancient Feather"))
        itempool.append(world.create_item("Ancient Feather"))
        itempool.append(world.create_item("Ancient Feather"))
        itempool.append(world.create_item("Ancient Feather"))
        itempool.append(world.create_item("Ancient Feather"))
        itempool.append(world.create_item("Ancient Feather"))
        itempool.append(world.create_item("Black Belt"))
        itempool.append(world.create_item("Black Belt"))
        itempool.append(world.create_item("Gravitic Ring"))
        itempool.append(world.create_item("Eternity Earring"))
        itempool.append(world.create_item("Lv 4 - Kelolon"))
        itempool.append(world.create_item("Devee Elixir"))
        itempool.append(world.create_item("Devee Elixir"))
        itempool.append(world.create_item("Devee Elixir"))
        itempool.append(world.create_item("Devee Elixir"))
        itempool.append(world.create_item("Grand Amethyst"))
        itempool.append(world.create_item("Grand Amethyst"))
        itempool.append(world.create_item("Grand Amethyst"))
        itempool.append(world.create_item("Grand Amethyst"))
        itempool.append(world.create_item("Grand Amethyst"))
        itempool.append(world.create_item("Grand Amethyst"))
        itempool.append(world.create_item("Grand Amethyst"))
        itempool.append(world.create_item("Grand Amethyst"))
        itempool.append(world.create_item("Magic Elixir"))
        itempool.append(world.create_item("Magic Elixir"))
        itempool.append(world.create_item("Magic Elixir"))
        itempool.append(world.create_item("Magic Elixir"))
        itempool.append(world.create_item("Magic Elixir"))
        itempool.append(world.create_item("Grand Light Crystal"))
        itempool.append(world.create_item("Grand Light Crystal"))
        itempool.append(world.create_item("Grand Light Crystal"))
        itempool.append(world.create_item("Grand Light Crystal"))
        itempool.append(world.create_item("Grand Light Crystal"))
        itempool.append(world.create_item("Grand Light Crystal"))
        itempool.append(world.create_item("Grand Light Crystal"))
        itempool.append(world.create_item("Grand Light Crystal"))
        itempool.append(world.create_item("Grand Light Crystal"))
        itempool.append(world.create_item("Grand Light Crystal"))
        itempool.append(world.create_item("Grand Light Crystal"))
        itempool.append(world.create_item("Grand Light Crystal"))
        itempool.append(world.create_item("Grand Light Crystal"))
        itempool.append(world.create_item("Grand Light Crystal"))
        itempool.append(world.create_item("Grand Light Crystal"))
        itempool.append(world.create_item("Repeater Weed"))
        itempool.append(world.create_item("Repeater Weed"))
        itempool.append(world.create_item("Repeater Weed"))
        itempool.append(world.create_item("Repeater Weed"))
        itempool.append(world.create_item("Repeater Weed"))
        itempool.append(world.create_item("Repeater Weed"))
        itempool.append(world.create_item("Repeater Weed"))
        itempool.append(world.create_item("Repeater Weed"))
        itempool.append(world.create_item("Zephyr Chocolate"))
        itempool.append(world.create_item("Bow Tie"))
        itempool.append(world.create_item("Bow Tie"))
        itempool.append(world.create_item("Bow Tie"))
        itempool.append(world.create_item("Bow Tie"))
        itempool.append(world.create_item("Medals x 5"))
        itempool.append(world.create_item("Medals x 5"))
        itempool.append(world.create_item("Medals x 5"))
        itempool.append(world.create_item("Medals x 5"))
        itempool.append(world.create_item("Medals x 5"))
        itempool.append(world.create_item("Medals x 5"))
        itempool.append(world.create_item("Medals x 5"))
        itempool.append(world.create_item("Medals x 5"))
        itempool.append(world.create_item("Medals x 5"))
        itempool.append(world.create_item("Medals x 5"))
        itempool.append(world.create_item("Medals x 5"))
        itempool.append(world.create_item("Medals x 5"))
        itempool.append(world.create_item("Medals x 5"))
        itempool.append(world.create_item("Medals x 5"))
        itempool.append(world.create_item("Medals x 5"))
        itempool.append(world.create_item("Medals x 5"))
        itempool.append(world.create_item("Medals x 5"))
        itempool.append(world.create_item("Medals x 5"))
        itempool.append(world.create_item("Medals x 5"))
        itempool.append(world.create_item("Medals x 5"))
        itempool.append(world.create_item("Medals x 10"))
        itempool.append(world.create_item("Medals x 10"))
        itempool.append(world.create_item("Medals x 10"))
        itempool.append(world.create_item("Medals x 10"))
        itempool.append(world.create_item("Poo Bracelet"))
        itempool.append(world.create_item("Cure-All"))
        itempool.append(world.create_item("Cure-All"))
        itempool.append(world.create_item("Cure-All"))
        itempool.append(world.create_item("Cure-All"))
        itempool.append(world.create_item("Cure-All"))
        itempool.append(world.create_item("Cure-All"))
        itempool.append(world.create_item("Cure-All"))
        itempool.append(world.create_item("Cure-All"))
        itempool.append(world.create_item("Cure-All"))
        itempool.append(world.create_item("Cure-All"))
        itempool.append(world.create_item("Cure-All"))
        itempool.append(world.create_item("Cure-All"))
        itempool.append(world.create_item("Cure-All"))
        itempool.append(world.create_item("Cure-All"))
        itempool.append(world.create_item("Cure-All"))
        itempool.append(world.create_item("Power-Swap Dart"))
        itempool.append(world.create_item("Power-Swap Dart"))
        itempool.append(world.create_item("Power-Swap Dart"))
        itempool.append(world.create_item("Power-Swap Dart"))
        itempool.append(world.create_item("Power-Swap Dart"))
        itempool.append(world.create_item("Power-Swap Dart"))
        itempool.append(world.create_item("Power-Swap Dart"))
        itempool.append(world.create_item("Power-Swap Dart"))
        itempool.append(world.create_item("Power-Swap Dart"))
        itempool.append(world.create_item("Lv 6 - Groundus"))
        itempool.append(world.create_item("Lv 5 - Waterus"))
        itempool.append(world.create_item("Chain"))
        itempool.append(world.create_item("Chain"))
        itempool.append(world.create_item("Medals x 25"))
        itempool.append(world.create_item("Grand Tribes' Necklace"))
        itempool.append(world.create_item("Grand Tribes' Necklace"))
        itempool.append(world.create_item("Alacrity Elixir"))
        itempool.append(world.create_item("Mirror Earring"))
        itempool.append(world.create_item("Gold x 1000"))
        itempool.append(world.create_item("Gold x 1000"))
        itempool.append(world.create_item("Gold x 1000"))
        itempool.append(world.create_item("Gold x 1000"))
        itempool.append(world.create_item("Gold x 1000"))
        itempool.append(world.create_item("Gold x 1000"))
        itempool.append(world.create_item("Gold x 1000"))
        itempool.append(world.create_item("Flawless Sapphire"))
        itempool.append(world.create_item("Flawless Sapphire"))
        itempool.append(world.create_item("Flawless Sapphire"))
        itempool.append(world.create_item("Flawless Sapphire"))
        itempool.append(world.create_item("Flawless Sapphire"))
        itempool.append(world.create_item("Flawless Sapphire"))
        itempool.append(world.create_item("Flawless Sapphire"))
        itempool.append(world.create_item("Flawless Sapphire"))
        itempool.append(world.create_item("Flawless Sapphire"))
        itempool.append(world.create_item("Flawless Sapphire"))
        itempool.append(world.create_item("Flawless Sapphire"))
        itempool.append(world.create_item("Flawless Sapphire"))
        itempool.append(world.create_item("Flawless Sapphire"))
        itempool.append(world.create_item("Scarf"))
        itempool.append(world.create_item("Gem of Jibral"))
        itempool.append(world.create_item("MP Boost Elixir"))
        itempool.append(world.create_item("MP Boost Elixir"))
        itempool.append(world.create_item("MP Boost Elixir"))
        itempool.append(world.create_item("MP Boost Elixir"))
        itempool.append(world.create_item("MP Boost Elixir"))
        itempool.append(world.create_item("MP Boost Elixir"))
        itempool.append(world.create_item("Generalist Heart"))
        itempool.append(world.create_item("Generalist Heart"))
        itempool.append(world.create_item("Generalist Heart"))
        itempool.append(world.create_item("Generalist Heart"))
        itempool.append(world.create_item("Generalist Heart"))
        itempool.append(world.create_item("Mega MP Up Elixir"))
        itempool.append(world.create_item("Mega MP Up Elixir"))
        itempool.append(world.create_item("Mega MP Up Elixir"))
        itempool.append(world.create_item("Mega MP Up Elixir"))
        itempool.append(world.create_item("Mega MP Up Elixir"))
        itempool.append(world.create_item("Magic Shoes"))
        itempool.append(world.create_item("Magic Shoes"))
        itempool.append(world.create_item("Magic Shoes"))
        itempool.append(world.create_item("Magic Shoes"))
        itempool.append(world.create_item("Flawless Amethyst"))
        itempool.append(world.create_item("Flawless Amethyst"))
        itempool.append(world.create_item("Flawless Amethyst"))
        itempool.append(world.create_item("Flawless Amethyst"))
        itempool.append(world.create_item("Flawless Amethyst"))
        itempool.append(world.create_item("Flawless Amethyst"))
        itempool.append(world.create_item("Flawless Amethyst"))
        itempool.append(world.create_item("Flawless Amethyst"))
        itempool.append(world.create_item("Flawless Amethyst"))
        itempool.append(world.create_item("Flawless Amethyst"))
        itempool.append(world.create_item("Flawless Amethyst"))
        itempool.append(world.create_item("Flawless Amethyst"))
        itempool.append(world.create_item("Flawless Amethyst"))
        itempool.append(world.create_item("Flawless Amethyst"))
        itempool.append(world.create_item("Flawless Amethyst"))
        itempool.append(world.create_item("Flawless Amethyst"))
        itempool.append(world.create_item("Lv 6 - Quickus"))
        itempool.append(world.create_item("Lv 6 - Quickus"))
        itempool.append(world.create_item("Lv 6 - Quickus"))
        itempool.append(world.create_item("Lv 6 - Zephyrus"))
        itempool.append(world.create_item("Lv 6 - Zephyrus"))
        itempool.append(world.create_item("Lv 6 - Zephyrus"))
        itempool.append(world.create_item("Sahlia's Cookie"))
        itempool.append(world.create_item("Sahlia's Cookie"))
        itempool.append(world.create_item("Sahlia's Cookie"))
        itempool.append(world.create_item("Sahlia's Cookie"))
        itempool.append(world.create_item("Cookie Recipe"))
        itempool.append(world.create_item("Cookie Recipe"))
        itempool.append(world.create_item("Cookie Recipe"))
        itempool.append(world.create_item("Cookie Recipe"))
        itempool.append(world.create_item("Kelolon Necklace"))
        itempool.append(world.create_item("Kelolon Necklace"))
        itempool.append(world.create_item("Kelolon Necklace"))
        itempool.append(world.create_item("Kelolon Necklace"))
        itempool.append(world.create_item("Kelolon Necklace"))
        itempool.append(world.create_item("Eternal Engine Necklace"))
        itempool.append(world.create_item("Coating Part B"))
        itempool.append(world.create_item("Ghost-Crusher Bracelet"))
        itempool.append(world.create_item("Mega HP Up Elixir"))
        itempool.append(world.create_item("Mega HP Up Elixir"))
        itempool.append(world.create_item("Mega HP Up Elixir"))
        itempool.append(world.create_item("Mega HP Up Elixir"))
        itempool.append(world.create_item("Ultra Magical Medicine"))
        itempool.append(world.create_item("Ultra Magical Medicine"))
        itempool.append(world.create_item("Ultra Magical Medicine"))
        itempool.append(world.create_item("Ultra Magical Medicine"))
        itempool.append(world.create_item("Ultra Magical Medicine"))
        itempool.append(world.create_item("Ultra Magical Medicine"))
        itempool.append(world.create_item("Ultra Magical Medicine"))
        itempool.append(world.create_item("Ultra Magical Medicine"))
        itempool.append(world.create_item("Ultra Magical Medicine"))
        itempool.append(world.create_item("Ultra Magical Medicine"))
        itempool.append(world.create_item("Ultra Magical Medicine"))
        itempool.append(world.create_item("Ultra Magical Medicine"))
        itempool.append(world.create_item("Ultra Magical Medicine"))
        itempool.append(world.create_item("Ultra Magical Medicine"))
        itempool.append(world.create_item("Aurora Droplet"))
        itempool.append(world.create_item("Aurora Droplet"))
        itempool.append(world.create_item("Aurora Droplet"))
        itempool.append(world.create_item("Aurora Droplet"))
        itempool.append(world.create_item("Aurora Droplet"))
        itempool.append(world.create_item("Aurora Droplet"))
        itempool.append(world.create_item("Aurora Droplet"))
        itempool.append(world.create_item("Aurora Droplet"))
        itempool.append(world.create_item("Aurora Droplet"))
        itempool.append(world.create_item("Aurora Droplet"))
        itempool.append(world.create_item("Aurora Droplet"))
        itempool.append(world.create_item("Fortification Elixir"))
        itempool.append(world.create_item("Medals x 2"))
        itempool.append(world.create_item("Medals x 2"))
        itempool.append(world.create_item("Medals x 2"))
        itempool.append(world.create_item("Medals x 2"))
        itempool.append(world.create_item("Medals x 2"))
        itempool.append(world.create_item("Medals x 2"))
        itempool.append(world.create_item("Medals x 2"))
        itempool.append(world.create_item("Eyepatch"))
        itempool.append(world.create_item("Forbidden Crystals"))
        itempool.append(world.create_item("Forbidden Crystals"))
        itempool.append(world.create_item("Shadow Crystal"))
        itempool.append(world.create_item("Shadow Crystal"))
        itempool.append(world.create_item("Shadow Crystal"))
        itempool.append(world.create_item("Shadow Crystal"))
        itempool.append(world.create_item("Shadow Crystal"))
        itempool.append(world.create_item("Shadow Crystal"))
        itempool.append(world.create_item("Shadow Crystal"))
        itempool.append(world.create_item("Shadow Crystal"))
        itempool.append(world.create_item("Shadow Crystal"))
        itempool.append(world.create_item("Shadow Crystal"))
        itempool.append(world.create_item("Shadow Crystal"))
        itempool.append(world.create_item("Shadow Crystal"))
        itempool.append(world.create_item("Shadow Crystal"))
        itempool.append(world.create_item("Shadow Crystal"))
        itempool.append(world.create_item("Light Crystal"))
        itempool.append(world.create_item("Light Crystal"))
        itempool.append(world.create_item("Light Crystal"))
        itempool.append(world.create_item("Light Crystal"))
        itempool.append(world.create_item("Light Crystal"))
        itempool.append(world.create_item("Light Crystal"))
        itempool.append(world.create_item("Light Crystal"))
        itempool.append(world.create_item("Light Crystal"))
        itempool.append(world.create_item("Light Crystal"))
        itempool.append(world.create_item("Light Crystal"))
        itempool.append(world.create_item("Light Crystal"))
        itempool.append(world.create_item("Light Crystal"))
        itempool.append(world.create_item("Light Crystal"))
        itempool.append(world.create_item("Light Crystal"))
        itempool.append(world.create_item("Light Crystal"))
        itempool.append(world.create_item("Missile Upgrade Part B"))
        itempool.append(world.create_item("Mirror Bracelet"))
        itempool.append(world.create_item("Special Gift Card"))
        itempool.append(world.create_item("Special Gift Card"))
        itempool.append(world.create_item("Fire Ring"))
        itempool.append(world.create_item("Fire Ring"))
        itempool.append(world.create_item("Princess' Kiss"))
        itempool.append(world.create_item("Princess' Kiss"))
        itempool.append(world.create_item("Princess' Kiss"))
        itempool.append(world.create_item("Princess' Kiss"))
        itempool.append(world.create_item("Princess' Kiss"))
        itempool.append(world.create_item("Princess' Kiss"))
        itempool.append(world.create_item("Princess' Kiss"))
        itempool.append(world.create_item("Princess' Kiss"))
        itempool.append(world.create_item("Deodorant"))
        itempool.append(world.create_item("Deodorant"))
        itempool.append(world.create_item("Deodorant"))
        itempool.append(world.create_item("Deodorant"))
        itempool.append(world.create_item("Deodorant"))
        itempool.append(world.create_item("Lv 3 - Heala"))
        itempool.append(world.create_item("Lv 3 - Heala"))
        itempool.append(world.create_item("Mobility Balm"))
        itempool.append(world.create_item("Mobility Balm"))
        itempool.append(world.create_item("Mobility Balm"))
        itempool.append(world.create_item("Mobility Balm"))
        itempool.append(world.create_item("Mobility Balm"))
        itempool.append(world.create_item("Ancient Phonograph"))
        itempool.append(world.create_item("Ancient Phonograph"))
        itempool.append(world.create_item("Thorn Grass"))
        itempool.append(world.create_item("Thorn Grass"))
        itempool.append(world.create_item("Thorn Grass"))
        itempool.append(world.create_item("Thorn Grass"))
        itempool.append(world.create_item("Thorn Grass"))
        itempool.append(world.create_item("Thorn Grass"))
        itempool.append(world.create_item("Thorn Grass"))
        itempool.append(world.create_item("Thorn Grass"))
        itempool.append(world.create_item("Kelolon Powder"))
        itempool.append(world.create_item("Kelolon Powder"))
        itempool.append(world.create_item("Kelolon Powder"))
        itempool.append(world.create_item("Kelolon Powder"))
        itempool.append(world.create_item("Kelolon Powder"))
        itempool.append(world.create_item("Kelolon Powder"))
        itempool.append(world.create_item("Kelolon Powder"))
        itempool.append(world.create_item("Kelolon Powder"))
        itempool.append(world.create_item("Steadiness Salve"))
        itempool.append(world.create_item("Steadiness Salve"))
        itempool.append(world.create_item("Steadiness Salve"))
        itempool.append(world.create_item("Steadiness Salve"))
        itempool.append(world.create_item("Grand Tribes' Earring"))
        itempool.append(world.create_item("Grand Tribes' Earring"))
        itempool.append(world.create_item("Grand Tribes' Ring"))
        itempool.append(world.create_item("Grand Tribes' Ring"))
        itempool.append(world.create_item("Mega Invisibility Elixir"))
        itempool.append(world.create_item("Mega Invisibility Elixir"))
        itempool.append(world.create_item("Mega Invisibility Elixir"))
        itempool.append(world.create_item("Mega Invisibility Elixir"))
        itempool.append(world.create_item("Mega Invisibility Elixir"))
        itempool.append(world.create_item("Mega Invisibility Elixir"))
        itempool.append(world.create_item("Medals x 20"))
        itempool.append(world.create_item("Body Builder's Elixir"))
        itempool.append(world.create_item("Body Builder's Elixir"))
        itempool.append(world.create_item("Banana"))
        itempool.append(world.create_item("First-Aid Urn"))
        itempool.append(world.create_item("War-Mage Elixir"))
        itempool.append(world.create_item("War-Mage Elixir"))
        itempool.append(world.create_item("Medals x 4"))
        itempool.append(world.create_item("Medals x 4"))
        itempool.append(world.create_item("Medals x 4"))
        itempool.append(world.create_item("Medals x 4"))
        itempool.append(world.create_item("Medals x 4"))
        itempool.append(world.create_item("Vitality Elixir"))
        itempool.append(world.create_item("Vitality Elixir"))
        itempool.append(world.create_item("Vitality Elixir"))
        itempool.append(world.create_item("Vitality Elixir"))
        itempool.append(world.create_item("Vitality Elixir"))
        itempool.append(world.create_item("Vitality Elixir"))
        itempool.append(world.create_item("Dog Collar"))
        itempool.append(world.create_item("Dog Collar"))
        itempool.append(world.create_item("Dog Collar"))
        itempool.append(world.create_item("Royal's Ring"))
        itempool.append(world.create_item("Royal's Ring"))
        itempool.append(world.create_item("Royal's Ring"))
        itempool.append(world.create_item("Thorn Vines"))
        itempool.append(world.create_item("Thorn Vines"))
        itempool.append(world.create_item("Thorn Vines"))
        itempool.append(world.create_item("Thorn Vines"))
        itempool.append(world.create_item("Thorn Vines"))
        itempool.append(world.create_item("Thorn Vines"))
        itempool.append(world.create_item("Thorn Vines"))
        itempool.append(world.create_item("Stout Garlic"))
        itempool.append(world.create_item("Stout Garlic"))
        itempool.append(world.create_item("Stout Garlic"))
        itempool.append(world.create_item("Stout Garlic"))
        itempool.append(world.create_item("Stout Garlic"))
        itempool.append(world.create_item("Stout Garlic"))
        itempool.append(world.create_item("Leather Belt"))
        itempool.append(world.create_item("Leather Belt"))
        itempool.append(world.create_item("Leather Belt"))
        itempool.append(world.create_item("Leather Belt"))
        itempool.append(world.create_item("Shield Earring"))
        itempool.append(world.create_item("Water Earring"))
        itempool.append(world.create_item("Water Earring"))
        itempool.append(world.create_item("Grand Emerald"))
        itempool.append(world.create_item("Grand Emerald"))
        itempool.append(world.create_item("Grand Emerald"))
        itempool.append(world.create_item("Grand Emerald"))
        itempool.append(world.create_item("Grand Emerald"))
        itempool.append(world.create_item("Grand Emerald"))
        itempool.append(world.create_item("Grand Emerald"))
        itempool.append(world.create_item("Grand Emerald"))
        itempool.append(world.create_item("Ancient Fossil"))
        itempool.append(world.create_item("Ancient Fossil"))
        itempool.append(world.create_item("Ancient Fossil"))
        itempool.append(world.create_item("Ancient Fossil"))
        itempool.append(world.create_item("Ancient Fossil"))
        itempool.append(world.create_item("Ancient Fossil"))
        itempool.append(world.create_item("Ancient Fossil"))
        itempool.append(world.create_item("Ancient Fossil"))
        itempool.append(world.create_item("Ancient Fossil"))
        itempool.append(world.create_item("Ancient Fossil"))
        itempool.append(world.create_item("Ancient Fossil"))
        itempool.append(world.create_item("Lv 4 - Resista"))
        itempool.append(world.create_item("Lv 4 - Resista"))
        itempool.append(world.create_item("Gold x 3000"))
        itempool.append(world.create_item("Grand Sapphire"))
        itempool.append(world.create_item("Grand Sapphire"))
        itempool.append(world.create_item("Grand Sapphire"))
        itempool.append(world.create_item("Grand Sapphire"))
        itempool.append(world.create_item("Grand Sapphire"))
        itempool.append(world.create_item("Grand Sapphire"))
        itempool.append(world.create_item("Grand Sapphire"))
        itempool.append(world.create_item("Amethyst"))
        itempool.append(world.create_item("Amethyst"))
        itempool.append(world.create_item("Amethyst"))
        itempool.append(world.create_item("Mental Surge"))
        itempool.append(world.create_item("Mental Surge"))
        itempool.append(world.create_item("Mental Surge"))
        itempool.append(world.create_item("Shell Earring"))
        itempool.append(world.create_item("Shell Badge"))
        itempool.append(world.create_item("Phoenix Talon"))
        itempool.append(world.create_item("Phoenix Talon"))
        itempool.append(world.create_item("Phoenix Talon"))
        itempool.append(world.create_item("Phoenix Talon"))
        itempool.append(world.create_item("Phoenix Talon"))
        itempool.append(world.create_item("Phoenix Talon"))
        itempool.append(world.create_item("Phoenix Talon"))
        itempool.append(world.create_item("Barrier Magic Heart"))
        itempool.append(world.create_item("Barrier Magic Heart"))
        itempool.append(world.create_item("Barrier Magic Heart"))
        itempool.append(world.create_item("Barrier Magic Heart"))
        itempool.append(world.create_item("Barrier Magic Heart"))
        itempool.append(world.create_item("Gold x 100"))
        itempool.append(world.create_item("Gold x 100"))
        itempool.append(world.create_item("Gold x 100"))
        itempool.append(world.create_item("Gold x 100"))
        itempool.append(world.create_item("Gold x 100"))
        itempool.append(world.create_item("Gold x 100"))
        itempool.append(world.create_item("Gold x 100"))
        itempool.append(world.create_item("Phoenix Wing"))
        itempool.append(world.create_item("Phoenix Wing"))
        itempool.append(world.create_item("Phoenix Wing"))
        itempool.append(world.create_item("Phoenix Wing"))
        itempool.append(world.create_item("Phoenix Wing"))
        itempool.append(world.create_item("Phoenix Wing"))
        itempool.append(world.create_item("Phoenix Wing"))
        itempool.append(world.create_item("Phoenix Wing"))
        itempool.append(world.create_item("Phoenix Wing"))
        itempool.append(world.create_item("Phoenix Wing"))
        itempool.append(world.create_item("Phoenix Wing"))
        itempool.append(world.create_item("Phoenix Wing"))
        itempool.append(world.create_item("Phoenix Wing"))
        itempool.append(world.create_item("Phoenix Wing"))
        itempool.append(world.create_item("Phoenix Wing"))
        itempool.append(world.create_item("Magical Fortification Elixir"))
        itempool.append(world.create_item("Kelolon Elixir"))
        itempool.append(world.create_item("Kelolon Elixir"))
        itempool.append(world.create_item("Fireplace Key"))
        itempool.append(world.create_item("Gold x 300"))
        itempool.append(world.create_item("Gold x 300"))
        itempool.append(world.create_item("Gold x 300"))
        itempool.append(world.create_item("Stone Necklace"))
        itempool.append(world.create_item("Stone Necklace"))
        itempool.append(world.create_item("Stone Necklace"))
        itempool.append(world.create_item("Bellybutton Ring of Fire"))
        itempool.append(world.create_item("Bellybutton Ring of Fire"))
        itempool.append(world.create_item("Creature Compendium"))
        itempool.append(world.create_item("Lv 1 - Flare"))
        itempool.append(world.create_item("Stone Earring"))
        itempool.append(world.create_item("Cross Trainers"))
        itempool.append(world.create_item("Cross Trainers"))
        itempool.append(world.create_item("Stone Ring"))
        itempool.append(world.create_item("Stone Ring"))
        itempool.append(world.create_item("Emerald"))
        itempool.append(world.create_item("Emerald"))
        itempool.append(world.create_item("Fresh Garlic"))
        itempool.append(world.create_item("Fresh Garlic"))
        itempool.append(world.create_item("Gold x 200"))
        itempool.append(world.create_item("Copper Bracelet"))
        itempool.append(world.create_item("Gold x 500"))
        itempool.append(world.create_item("Gold x 500"))
        itempool.append(world.create_item("Gold x 500"))
        itempool.append(world.create_item("Gold x 500"))
        itempool.append(world.create_item("Gold x 500"))
        itempool.append(world.create_item("Gold x 500"))
        itempool.append(world.create_item("Gold x 500"))
        itempool.append(world.create_item("Gold x 500"))
        itempool.append(world.create_item("Gold x 500"))
        itempool.append(world.create_item("Copper Earring"))
        itempool.append(world.create_item("Bellybutton Ring of Water"))
        itempool.append(world.create_item("No-Ghost Device"))
        itempool.append(world.create_item("No-Ghost Device"))
        itempool.append(world.create_item("Ancient Warrior's Necklace"))
        itempool.append(world.create_item("Ancient Warrior's Necklace"))
        itempool.append(world.create_item("Ancient Warrior's Necklace"))
        itempool.append(world.create_item("Lv 1 - Shine"))
        itempool.append(world.create_item("Lv 5 - Slowus"))
        itempool.append(world.create_item("Lv 6 - Trapfloorus"))
        itempool.append(world.create_item("Ancient Warrior's Earring"))
        itempool.append(world.create_item("Ancient Warrior's Earring"))
        itempool.append(world.create_item("Head Doctor's Office Key"))
        itempool.append(world.create_item("Silver Ring"))
        itempool.append(world.create_item("Silver Bracelet"))
        itempool.append(world.create_item("Magic Crystal Ring"))
        itempool.append(world.create_item("Safe Key"))
        itempool.append(world.create_item("Black Magic Heart"))
        itempool.append(world.create_item("Black Magic Heart"))
        itempool.append(world.create_item("Black Magic Heart"))
        itempool.append(world.create_item("White Magic Heart"))
        itempool.append(world.create_item("White Magic Heart"))
        itempool.append(world.create_item("Silver Necklace"))
        itempool.append(world.create_item("Magic Crystal Necklace"))
        itempool.append(world.create_item("Lv 5 - Shellus"))
        itempool.append(world.create_item("Treasure Chest Key"))
        itempool.append(world.create_item("Poison Powder"))
        itempool.append(world.create_item("Poison Powder"))
        itempool.append(world.create_item("Poison Powder"))
        itempool.append(world.create_item("Poison Powder"))
        itempool.append(world.create_item("Silver Earring"))
        itempool.append(world.create_item("Magic Crystal Bracelet"))
        itempool.append(world.create_item("Medals x 6"))
        itempool.append(world.create_item("Medals x 6"))
        itempool.append(world.create_item("Hexagonal Crystal"))
        itempool.append(world.create_item("Lv 3 - Flara"))
        itempool.append(world.create_item("Water Necklace"))
        itempool.append(world.create_item("Fish-Shaped Key"))
        itempool.append(world.create_item("Flip-Flops"))
        itempool.append(world.create_item("Earth Bracelet"))
        itempool.append(world.create_item("Death Earring"))
        itempool.append(world.create_item("Spirit of the Elder Tree"))
        itempool.append(world.create_item("Water Ring"))
        itempool.append(world.create_item("Lv 4 - Shina"))
        itempool.append(world.create_item("Earth Necklace"))
        itempool.append(world.create_item("Wind Earring"))
        itempool.append(world.create_item("Earth Ring"))
        itempool.append(world.create_item("Gabo Leaf"))
        itempool.append(world.create_item("Gabo Leaf"))
        itempool.append(world.create_item("Gabo Leaf"))
        itempool.append(world.create_item("Wind Bracelet"))
        itempool.append(world.create_item("Lv 2 - Dizzy"))
        itempool.append(world.create_item("Lv 2 - Resist"))
        itempool.append(world.create_item("Lv 5 - Windus"))
        itempool.append(world.create_item("Medals x 40"))
        itempool.append(world.create_item("Ordeal Necklace"))
        itempool.append(world.create_item("Earth Earring"))
        itempool.append(world.create_item("Spark Dragon's Fang"))
        itempool.append(world.create_item("Flawless Ruby"))
        itempool.append(world.create_item("Flawless Ruby"))
        itempool.append(world.create_item("Flawless Ruby"))
        itempool.append(world.create_item("Flawless Ruby"))
        itempool.append(world.create_item("Flawless Ruby"))
        itempool.append(world.create_item("Flawless Ruby"))
        itempool.append(world.create_item("Flawless Ruby"))
        itempool.append(world.create_item("Flawless Emerald"))
        itempool.append(world.create_item("Flawless Emerald"))
        itempool.append(world.create_item("Flawless Emerald"))
        itempool.append(world.create_item("Flawless Emerald"))
        itempool.append(world.create_item("Flawless Emerald"))
        itempool.append(world.create_item("Flawless Emerald"))
        itempool.append(world.create_item("Flawless Emerald"))
        itempool.append(world.create_item("Flawless Emerald"))
        itempool.append(world.create_item("Flawless Emerald"))
        itempool.append(world.create_item("Flawless Emerald"))
        itempool.append(world.create_item("Lv 4 - Cure Paralysis"))
        itempool.append(world.create_item("Fire Earring"))
        itempool.append(world.create_item("Wind Necklace"))
        itempool.append(world.create_item("Wind Necklace"))
        itempool.append(world.create_item("Water Bracelet"))
        itempool.append(world.create_item("Water Bracelet"))
        itempool.append(world.create_item("Jibral Ring"))
        itempool.append(world.create_item("Shabby Book"))
        itempool.append(world.create_item("Jibral Earring"))
        itempool.append(world.create_item("Lv 4 - Trapfloora"))
        itempool.append(world.create_item("Lv 4 - Shadowa"))
        itempool.append(world.create_item("Elevator Key"))
        itempool.append(world.create_item("Jibral Bracelet"))
        itempool.append(world.create_item("Supermetal Necklace"))
        itempool.append(world.create_item("Supermetal Earring"))
        itempool.append(world.create_item("Shoes of the Ancients"))
        itempool.append(world.create_item("Bellybutton Ring of Wind"))
        itempool.append(world.create_item("Stone Shoes"))
        itempool.append(world.create_item("Stone Shoes"))
        itempool.append(world.create_item("Ancient Sorcerer's Necklace"))
        itempool.append(world.create_item("Moody Dragon's Fang"))
        itempool.append(world.create_item("Crystal Ring"))
        itempool.append(world.create_item("Crystal Ring"))
        itempool.append(world.create_item("Renew Earring"))
        itempool.append(world.create_item("Shoes of Hermes"))
        itempool.append(world.create_item("Ballet Shoes"))
        itempool.append(world.create_item("Ballet Shoes"))
        itempool.append(world.create_item("Lv 5 - Shieldus"))
        itempool.append(world.create_item("Mystery Part Beta"))
        itempool.append(world.create_item("Golden Eternal Engine"))
        itempool.append(world.create_item("Medals x 15"))
        itempool.append(world.create_item("Medals x 15"))
        itempool.append(world.create_item("Kerchief"))
        itempool.append(world.create_item("Crystal Bracelet"))
        itempool.append(world.create_item("Crystal Bracelet"))
        itempool.append(world.create_item("Belt of Hermes"))
        itempool.append(world.create_item("Belt of Hermes"))
        itempool.append(world.create_item("Ancient Warrior's Ring"))
        itempool.append(world.create_item("Ancient Warrior's Ring"))
        itempool.append(world.create_item("Champion's Belt"))
        itempool.append(world.create_item("Lv 5 - Flarus"))
        itempool.append(world.create_item("Mirror Ring"))
        itempool.append(world.create_item("Lv 5 - Regenera"))
        itempool.append(world.create_item("Lv 6 - Resistus"))
        itempool.append(world.create_item("Lv 6 - Cure-All"))
        itempool.append(world.create_item("Lv 6 - Extractus"))
        itempool.append(world.create_item("Lv 5 - Erase"))
        itempool.append(world.create_item("Lv 5 - Healus"))
        itempool.append(world.create_item("Lv 5 - Reflecta"))
        itempool.append(world.create_item("Lv 5 - Paralyze"))
        itempool.append(world.create_item("Lv 5 - HP Max Up"))
        itempool.append(world.create_item("Mirror Necklace"))
        itempool.append(world.create_item("Ribbon"))
        itempool.append(world.create_item("Crystal Earring"))
        itempool.append(world.create_item("Lv 6 - Curse"))
        itempool.append(world.create_item("Flower Shard"))
        itempool.append(world.create_item("Sacred Tree Shard"))
        itempool.append(world.create_item("Gravitic Necklace"))
        itempool.append(world.create_item("Magic Life-Crusher Bracelet"))
        itempool.append(world.create_item("Ancient King's Ring"))
        itempool.append(world.create_item("Shadowstep Shoes"))
        itempool.append(world.create_item("Medals x 50"))
        itempool.append(world.create_item("Gold x 10000"))
        itempool.append(world.create_item("Weapon Parts"))
        itempool.append(world.create_item("Key to Layer One"))
        itempool.append(world.create_item("Tech-Crusher Bracelet"))
        itempool.append(world.create_item("Key to Layer Two"))
        itempool.append(world.create_item("Renew Bracelet"))
        itempool.append(world.create_item("Key to Layer Three"))
        itempool.append(world.create_item("Mystery Part Deux"))
        itempool.append(world.create_item("Infinity Earring"))
        itempool.append(world.create_item("Lv 6 - Shadowus"))
        itempool.append(world.create_item("Deep Sea Key"))
        itempool.append(world.create_item("Lv 6 - Wallus"))
        itempool.append(world.create_item("Infinity Ring"))
        itempool.append(world.create_item("Laser Barrier Parts"))
        itempool.append(world.create_item("Lv 6 - Magic Atk Up"))
        itempool.append(world.create_item("Ancient King's Necklace"))
        itempool.append(world.create_item("Ancient King's Bracelet"))
        itempool.append(world.create_item("Lv 6 - Previve"))
        itempool.append(world.create_item("Ancient King's Earring"))
        itempool.append(world.create_item("Brawler Elixir"))
        itempool.append(world.create_item("Gravitic Earring"))
        itempool.append(world.create_item("Eternity Bracelet"))
        itempool.append(world.create_item("Gravitic Bracelet"))
        itempool.append(world.create_item("Missile Upgrade Part A"))
        itempool.append(world.create_item("Prismatic Cyclone Bracelet"))
        itempool.append(world.create_item("Renew Ring"))
        itempool.append(world.create_item("Mystery Part Gamma"))
        itempool.append(world.create_item("Eternity Ring"))
        itempool.append(world.create_item("Eternity Necklace"))
        itempool.append(world.create_item("Life-Crusher Bracelet"))
        itempool.append(world.create_item("Shield Badge"))
        itempool.append(world.create_item("Lei"))
        itempool.append(world.create_item("Infinity Bracelet"))
        itempool.append(world.create_item("Infinity Necklace"))
        itempool.append(world.create_item("Coating Part A"))
        itempool.append(world.create_item("Renew Necklace"))
        itempool.append(world.create_item("Monk Heart"))
        itempool.append(world.create_item("Monk Heart"))
        itempool.append(world.create_item("Prismatic Wind Bracelet"))
        itempool.append(world.create_item("Himiko's Earring"))
        itempool.append(world.create_item("Guardian Heart"))
        itempool.append(world.create_item("Assassin Heart"))
        itempool.append(world.create_item("Himiko's Necklace"))
        itempool.append(world.create_item("Support Magic Heart"))
        itempool.append(world.create_item("Ancient Emblem - Moon"))
        itempool.append(world.create_item("Ancient Emblem - Sun"))
        itempool.append(world.create_item("Ancient Emblem - Void"))
        itempool.append(world.create_item("Sword Master Heart"))
        itempool.append(world.create_item("Himiko's Bracelet"))
        itempool.append(world.create_item("Nene's Bracelet"))
        itempool.append(world.create_item("Nene's Necklace"))
        itempool.append(world.create_item("Himiko's Ring"))
        itempool.append(world.create_item("All-Heart"))
        itempool.append(world.create_item("All-Heart"))
        itempool.append(world.create_item("Lock-On Upgrade Part A"))
        itempool.append(world.create_item("Epistle of the King Ghost"))
        itempool.append(world.create_item("Lock-On Upgrade Part B"))
        itempool.append(world.create_item("Stomach-Band"))
        itempool.append(world.create_item("Medals x 30"))
        itempool.append(world.create_item("Medals x 30"))
        itempool.append(world.create_item("Bellybutton Ring of Earth"))
        itempool.append(world.create_item("Mystery Part Un"))
        itempool.append(world.create_item("Gold x 5000"))
        itempool.append(world.create_item("Diamond-Encrusted Ring"))
        itempool.append(world.create_item("Grand Tribes' Bracelet"))
        itempool.append(world.create_item("Golden Poo"))
        itempool.append(world.create_item("Golden Poo"))
        itempool.append(world.create_item("Autograph Paper"))
        itempool.append(world.create_item("Magic Crystal Earring"))
        itempool.append(world.create_item("Stone-Be-Gone"))
        itempool.append(world.create_item("Copper Necklace"))
        itempool.append(world.create_item("Wind Ring"))
        itempool.append(world.create_item("Ordeal Bracelet"))
        itempool.append(world.create_item("Fire Necklace"))
        itempool.append(world.create_item("Heatsink Parts"))
        itempool.append(world.create_item("Medals x 13"))
        itempool.append(world.create_item("Blizzard Dragon's Fang"))
        itempool.append(world.create_item("Amethyst Dragon's Fang"))
        itempool.append(world.create_item("Phantom Dragon's Fang"))
        itempool.append(world.create_item("Autographed Manuscript"))
        itempool.append(world.create_item("Sun Necklace"))
        itempool.append(world.create_item("Mystery Part Trois"))

    if world.options.warpsanity == "warp_points":
        itempool.append(world.create_item("Warp Point Unlock - Drill Machine"))
        itempool.append(world.create_item("Warp Point Unlock - Ancient Hospital Ruins"))
        itempool.append(world.create_item("Warp Point Unlock - Lago Village"))
        itempool.append(world.create_item("Warp Point Unlock - Forest Camp"))
        itempool.append(world.create_item("Warp Point Unlock - Forest of the Dead"))
        itempool.append(world.create_item("Warp Point Unlock - Gul Mountains"))
        itempool.append(world.create_item("Warp Point Unlock - Talta Village"))
        itempool.append(world.create_item("Warp Point Unlock - Mural Town"))
        itempool.append(world.create_item("Warp Point Unlock - Jibral Castle Town"))
        itempool.append(world.create_item("Warp Point Unlock - Alumaru Village"))
        itempool.append(world.create_item("Warp Point Unlock - Laser Field"))
        itempool.append(world.create_item("Warp Point Unlock - Baroy Town"))
        itempool.append(world.create_item("Warp Point Unlock - Ancient Factory"))
        itempool.append(world.create_item("Warp Point Unlock - Ancient Prison - Moat"))
        itempool.append(world.create_item("Warp Point Unlock - Pachess Town"))
        itempool.append(world.create_item("Warp Point Unlock - Devour Village"))
        itempool.append(world.create_item("Warp Point Unlock - Noluta Village"))
        itempool.append(world.create_item("Warp Point Unlock - Lal Mountains Camp"))
        itempool.append(world.create_item("Warp Point Unlock - Kelaso Village"))
        itempool.append(world.create_item("Warp Point Unlock - Sea Cube"))
        itempool.append(world.create_item("Warp Point Unlock - Mecha-Robo Cube"))
        itempool.append(world.create_item("Warp Point Unlock - Primitive Cube"))
        itempool.append(world.create_item("Warp Point Unlock - Primitive Cube - Cauldron Chamber"))

    if world.options.warpsanity == "warp_keys":
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))

    if world.options.warpsanity == "warp_points_and_keys":
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))
        itempool.append(world.create_item("Warp Key"))

    if world.options.skillsanity == "no_requirements_global":
        itempool.append(world.create_item("Class White Magic - White Magic LV 1"))
        itempool.append(world.create_item("Class White Magic - Enhance Item Effect"))
        itempool.append(world.create_item("Class White Magic - White Magic LV 2"))
        itempool.append(world.create_item("Class White Magic - Double Item"))
        itempool.append(world.create_item("Class White Magic - White Magic LV 3"))
        itempool.append(world.create_item("Class White Magic - Regenerate HP"))
        itempool.append(world.create_item("Class White Magic - White Magic LV 4"))
        itempool.append(world.create_item("Class White Magic - White Magic LV 5"))
        itempool.append(world.create_item("Class White Magic - White Magic LV 6"))
        itempool.append(world.create_item("Class White Magic - Quick Magic Charge"))
        itempool.append(world.create_item("Class White Magic - Resurrection"))
        itempool.append(world.create_item("Class Black Magic - Black Magic LV 1"))
        itempool.append(world.create_item("Class Black Magic - Regenerate MP"))
        itempool.append(world.create_item("Class Black Magic - Black Magic LV 2"))
        itempool.append(world.create_item("Class Black Magic - Black Magic LV 3"))
        itempool.append(world.create_item("Class Black Magic - Boost Max MP +25%"))
        itempool.append(world.create_item("Class Black Magic - Black Magic LV 4"))
        itempool.append(world.create_item("Class Black Magic - Black Magic LV 5"))
        itempool.append(world.create_item("Class Black Magic - Boost Max MP +50%"))
        itempool.append(world.create_item("Class Black Magic - Black Magic LV 6"))
        itempool.append(world.create_item("Class Support Magic - Support Magic LV 1"))
        itempool.append(world.create_item("Class Support Magic - Support Magic LV 2"))
        itempool.append(world.create_item("Class Support Magic - Support Magic LV 3"))
        itempool.append(world.create_item("Class Support Magic - Spell Duration +50%"))
        itempool.append(world.create_item("Class Support Magic - Support Magic LV 4"))
        itempool.append(world.create_item("Class Support Magic - Support Magic LV 5"))
        itempool.append(world.create_item("Class Support Magic - Magic Essence"))
        itempool.append(world.create_item("Class Support Magic - Support Magic LV 6"))
        itempool.append(world.create_item("Class Support Magic - Double-Cast"))
        itempool.append(world.create_item("Class Barrier Magic - Barrier Magic LV 1"))
        itempool.append(world.create_item("Class Barrier Magic - Field Barrier 1"))
        itempool.append(world.create_item("Class Barrier Magic - Barrier Magic LV 2"))
        itempool.append(world.create_item("Class Barrier Magic - Magic Fence"))
        itempool.append(world.create_item("Class Barrier Magic - Barrier Magic LV 3"))
        itempool.append(world.create_item("Class Barrier Magic - Barrier Magic LV 4"))
        itempool.append(world.create_item("Class Barrier Magic - Field Barrier 2"))
        itempool.append(world.create_item("Class Barrier Magic - Distress Barrier"))
        itempool.append(world.create_item("Class Barrier Magic - Barrier Magic LV 5"))
        itempool.append(world.create_item("Class Barrier Magic - Barrier Magic LV 6"))
        itempool.append(world.create_item("Class Barrier Magic - Field Barrier 3"))
        itempool.append(world.create_item("Class Sword Master - Magic Sword LV 1"))
        itempool.append(world.create_item("Class Sword Master - Mow Down 1"))
        itempool.append(world.create_item("Class Sword Master - Magic Sword LV 2"))
        itempool.append(world.create_item("Class Sword Master - Absorb HP"))
        itempool.append(world.create_item("Class Sword Master - Magic Sword LV 3"))
        itempool.append(world.create_item("Class Sword Master - Mow Down 2"))
        itempool.append(world.create_item("Class Sword Master - Magic Sword LV 4"))
        itempool.append(world.create_item("Class Sword Master - Boost Critical Damage"))
        itempool.append(world.create_item("Class Sword Master - Magic Sword LV 5"))
        itempool.append(world.create_item("Class Sword Master - Absorb MP"))
        itempool.append(world.create_item("Class Sword Master - Magic Sword LV 6"))
        itempool.append(world.create_item("Class Monk - Attract Aura"))
        itempool.append(world.create_item("Class Monk - Counterattack Boost"))
        itempool.append(world.create_item("Class Monk - Meditation"))
        itempool.append(world.create_item("Class Monk - Charged Attack"))
        itempool.append(world.create_item("Class Monk - Critical Hit Lift"))
        itempool.append(world.create_item("Class Monk - Battle Essence"))
        itempool.append(world.create_item("Class Monk - Repel Aura"))
        itempool.append(world.create_item("Class Monk - Attack Amp"))
        itempool.append(world.create_item("Class Monk - Less Is More"))
        itempool.append(world.create_item("Class Monk - Absolute Counterattack"))
        itempool.append(world.create_item("Class Guardian - Guard"))
        itempool.append(world.create_item("Class Guardian - Magic Defense Up"))
        itempool.append(world.create_item("Class Guardian - Boost Max HP +25%"))
        itempool.append(world.create_item("Class Guardian - Sentinel Shield"))
        itempool.append(world.create_item("Class Guardian - Caution"))
        itempool.append(world.create_item("Class Guardian - Charged Defense"))
        itempool.append(world.create_item("Class Guardian - Vigilance"))
        itempool.append(world.create_item("Class Guardian - Endure"))
        itempool.append(world.create_item("Class Guardian - Boost Max HP +50%"))
        itempool.append(world.create_item("Class Guardian - Total Guard"))
        itempool.append(world.create_item("Class Guardian - Berserker"))
        itempool.append(world.create_item("Class Assassin - Steal"))
        itempool.append(world.create_item("Class Assassin - Security"))
        itempool.append(world.create_item("Class Assassin - Stun Bomb"))
        itempool.append(world.create_item("Class Assassin - Negotiate"))
        itempool.append(world.create_item("Class Assassin - Ninja Swiftness"))
        itempool.append(world.create_item("Class Assassin - Stealth"))
        itempool.append(world.create_item("Class Assassin - Surprise"))
        itempool.append(world.create_item("Class Assassin - Loot"))
        itempool.append(world.create_item("Class Assassin - Long-Range Attack"))
        itempool.append(world.create_item("Class Assassin - Control"))
        itempool.append(world.create_item("Class Assassin - Treasure Hunt"))
        itempool.append(world.create_item("Class Assassin - Double Strike"))
        itempool.append(world.create_item("Class Generalist - Accessory +1"))
        itempool.append(world.create_item("Class Generalist - Skill +2"))
        itempool.append(world.create_item("Class Generalist - Skill +3"))
        itempool.append(world.create_item("Class Generalist - Skill +4"))
        itempool.append(world.create_item("Class Generalist - Accessory +2"))
        itempool.append(world.create_item("Class Generalist - Skill +5"))
        itempool.append(world.create_item("Class Generalist - Skill +6"))
        itempool.append(world.create_item("Class Generalist - Skill +7"))
        itempool.append(world.create_item("Class Generalist - Accessory +3"))
        itempool.append(world.create_item("Class Generalist - Skill +8"))

    if world.options.skillsanity == "requires_rank_global":
        itempool.append(world.create_item("Class White Magic - White Magic LV 1"))
        itempool.append(world.create_item("Class White Magic - Enhance Item Effect"))
        itempool.append(world.create_item("Class White Magic - White Magic LV 2"))
        itempool.append(world.create_item("Class White Magic - Double Item"))
        itempool.append(world.create_item("Class White Magic - White Magic LV 3"))
        itempool.append(world.create_item("Class White Magic - Regenerate HP"))
        itempool.append(world.create_item("Class White Magic - White Magic LV 4"))
        itempool.append(world.create_item("Class White Magic - White Magic LV 5"))
        itempool.append(world.create_item("Class White Magic - White Magic LV 6"))
        itempool.append(world.create_item("Class White Magic - Quick Magic Charge"))
        itempool.append(world.create_item("Class White Magic - Resurrection"))
        itempool.append(world.create_item("Class Black Magic - Black Magic LV 1"))
        itempool.append(world.create_item("Class Black Magic - Regenerate MP"))
        itempool.append(world.create_item("Class Black Magic - Black Magic LV 2"))
        itempool.append(world.create_item("Class Black Magic - Black Magic LV 3"))
        itempool.append(world.create_item("Class Black Magic - Boost Max MP +25%"))
        itempool.append(world.create_item("Class Black Magic - Black Magic LV 4"))
        itempool.append(world.create_item("Class Black Magic - Black Magic LV 5"))
        itempool.append(world.create_item("Class Black Magic - Boost Max MP +50%"))
        itempool.append(world.create_item("Class Black Magic - Black Magic LV 6"))
        itempool.append(world.create_item("Class Support Magic - Support Magic LV 1"))
        itempool.append(world.create_item("Class Support Magic - Support Magic LV 2"))
        itempool.append(world.create_item("Class Support Magic - Support Magic LV 3"))
        itempool.append(world.create_item("Class Support Magic - Spell Duration +50%"))
        itempool.append(world.create_item("Class Support Magic - Support Magic LV 4"))
        itempool.append(world.create_item("Class Support Magic - Support Magic LV 5"))
        itempool.append(world.create_item("Class Support Magic - Magic Essence"))
        itempool.append(world.create_item("Class Support Magic - Support Magic LV 6"))
        itempool.append(world.create_item("Class Support Magic - Double-Cast"))
        itempool.append(world.create_item("Class Barrier Magic - Barrier Magic LV 1"))
        itempool.append(world.create_item("Class Barrier Magic - Field Barrier 1"))
        itempool.append(world.create_item("Class Barrier Magic - Barrier Magic LV 2"))
        itempool.append(world.create_item("Class Barrier Magic - Magic Fence"))
        itempool.append(world.create_item("Class Barrier Magic - Barrier Magic LV 3"))
        itempool.append(world.create_item("Class Barrier Magic - Barrier Magic LV 4"))
        itempool.append(world.create_item("Class Barrier Magic - Field Barrier 2"))
        itempool.append(world.create_item("Class Barrier Magic - Distress Barrier"))
        itempool.append(world.create_item("Class Barrier Magic - Barrier Magic LV 5"))
        itempool.append(world.create_item("Class Barrier Magic - Barrier Magic LV 6"))
        itempool.append(world.create_item("Class Barrier Magic - Field Barrier 3"))
        itempool.append(world.create_item("Class Sword Master - Magic Sword LV 1"))
        itempool.append(world.create_item("Class Sword Master - Mow Down 1"))
        itempool.append(world.create_item("Class Sword Master - Magic Sword LV 2"))
        itempool.append(world.create_item("Class Sword Master - Absorb HP"))
        itempool.append(world.create_item("Class Sword Master - Magic Sword LV 3"))
        itempool.append(world.create_item("Class Sword Master - Mow Down 2"))
        itempool.append(world.create_item("Class Sword Master - Magic Sword LV 4"))
        itempool.append(world.create_item("Class Sword Master - Boost Critical Damage"))
        itempool.append(world.create_item("Class Sword Master - Magic Sword LV 5"))
        itempool.append(world.create_item("Class Sword Master - Absorb MP"))
        itempool.append(world.create_item("Class Sword Master - Magic Sword LV 6"))
        itempool.append(world.create_item("Class Monk - Attract Aura"))
        itempool.append(world.create_item("Class Monk - Counterattack Boost"))
        itempool.append(world.create_item("Class Monk - Meditation"))
        itempool.append(world.create_item("Class Monk - Charged Attack"))
        itempool.append(world.create_item("Class Monk - Critical Hit Lift"))
        itempool.append(world.create_item("Class Monk - Battle Essence"))
        itempool.append(world.create_item("Class Monk - Repel Aura"))
        itempool.append(world.create_item("Class Monk - Attack Amp"))
        itempool.append(world.create_item("Class Monk - Less Is More"))
        itempool.append(world.create_item("Class Monk - Absolute Counterattack"))
        itempool.append(world.create_item("Class Guardian - Guard"))
        itempool.append(world.create_item("Class Guardian - Magic Defense Up"))
        itempool.append(world.create_item("Class Guardian - Boost Max HP +25%"))
        itempool.append(world.create_item("Class Guardian - Sentinel Shield"))
        itempool.append(world.create_item("Class Guardian - Caution"))
        itempool.append(world.create_item("Class Guardian - Charged Defense"))
        itempool.append(world.create_item("Class Guardian - Vigilance"))
        itempool.append(world.create_item("Class Guardian - Endure"))
        itempool.append(world.create_item("Class Guardian - Boost Max HP +50%"))
        itempool.append(world.create_item("Class Guardian - Total Guard"))
        itempool.append(world.create_item("Class Guardian - Berserker"))
        itempool.append(world.create_item("Class Assassin - Steal"))
        itempool.append(world.create_item("Class Assassin - Security"))
        itempool.append(world.create_item("Class Assassin - Stun Bomb"))
        itempool.append(world.create_item("Class Assassin - Negotiate"))
        itempool.append(world.create_item("Class Assassin - Ninja Swiftness"))
        itempool.append(world.create_item("Class Assassin - Stealth"))
        itempool.append(world.create_item("Class Assassin - Surprise"))
        itempool.append(world.create_item("Class Assassin - Loot"))
        itempool.append(world.create_item("Class Assassin - Long-Range Attack"))
        itempool.append(world.create_item("Class Assassin - Control"))
        itempool.append(world.create_item("Class Assassin - Treasure Hunt"))
        itempool.append(world.create_item("Class Assassin - Double Strike"))
        itempool.append(world.create_item("Class Generalist - Accessory +1"))
        itempool.append(world.create_item("Class Generalist - Skill +2"))
        itempool.append(world.create_item("Class Generalist - Skill +3"))
        itempool.append(world.create_item("Class Generalist - Skill +4"))
        itempool.append(world.create_item("Class Generalist - Accessory +2"))
        itempool.append(world.create_item("Class Generalist - Skill +5"))
        itempool.append(world.create_item("Class Generalist - Skill +6"))
        itempool.append(world.create_item("Class Generalist - Skill +7"))
        itempool.append(world.create_item("Class Generalist - Accessory +3"))
        itempool.append(world.create_item("Class Generalist - Skill +8"))

    if world.options.skillsanity == "no_requirements_per_character":
        itempool.append(world.create_item("Class White Magic - Shu - White Magic LV 1"))
        itempool.append(world.create_item("Class White Magic - Shu - Enhance Item Effect"))
        itempool.append(world.create_item("Class White Magic - Shu - White Magic LV 2"))
        itempool.append(world.create_item("Class White Magic - Shu - Double Item"))
        itempool.append(world.create_item("Class White Magic - Shu - White Magic LV 3"))
        itempool.append(world.create_item("Class White Magic - Shu - Regenerate HP"))
        itempool.append(world.create_item("Class White Magic - Shu - White Magic LV 4"))
        itempool.append(world.create_item("Class White Magic - Shu - White Magic LV 5"))
        itempool.append(world.create_item("Class White Magic - Shu - White Magic LV 6"))
        itempool.append(world.create_item("Class White Magic - Shu - Quick Magic Charge"))
        itempool.append(world.create_item("Class White Magic - Shu - Resurrection"))
        itempool.append(world.create_item("Class White Magic - Jiro - White Magic LV 1"))
        itempool.append(world.create_item("Class White Magic - Jiro - Enhance Item Effect"))
        itempool.append(world.create_item("Class White Magic - Jiro - White Magic LV 2"))
        itempool.append(world.create_item("Class White Magic - Jiro - Double Item"))
        itempool.append(world.create_item("Class White Magic - Jiro - White Magic LV 3"))
        itempool.append(world.create_item("Class White Magic - Jiro - Regenerate HP"))
        itempool.append(world.create_item("Class White Magic - Jiro - White Magic LV 4"))
        itempool.append(world.create_item("Class White Magic - Jiro - White Magic LV 5"))
        itempool.append(world.create_item("Class White Magic - Jiro - White Magic LV 6"))
        itempool.append(world.create_item("Class White Magic - Jiro - Quick Magic Charge"))
        itempool.append(world.create_item("Class White Magic - Jiro - Resurrection"))
        itempool.append(world.create_item("Class White Magic - Kluke - White Magic LV 1"))
        itempool.append(world.create_item("Class White Magic - Kluke - Enhance Item Effect"))
        itempool.append(world.create_item("Class White Magic - Kluke - White Magic LV 2"))
        itempool.append(world.create_item("Class White Magic - Kluke - Double Item"))
        itempool.append(world.create_item("Class White Magic - Kluke - White Magic LV 3"))
        itempool.append(world.create_item("Class White Magic - Kluke - Regenerate HP"))
        itempool.append(world.create_item("Class White Magic - Kluke - White Magic LV 4"))
        itempool.append(world.create_item("Class White Magic - Kluke - White Magic LV 5"))
        itempool.append(world.create_item("Class White Magic - Kluke - White Magic LV 6"))
        itempool.append(world.create_item("Class White Magic - Kluke - Quick Magic Charge"))
        itempool.append(world.create_item("Class White Magic - Kluke - Resurrection"))
        itempool.append(world.create_item("Class White Magic - Marumaro - White Magic LV 1"))
        itempool.append(world.create_item("Class White Magic - Marumaro - Enhance Item Effect"))
        itempool.append(world.create_item("Class White Magic - Marumaro - White Magic LV 2"))
        itempool.append(world.create_item("Class White Magic - Marumaro - Double Item"))
        itempool.append(world.create_item("Class White Magic - Marumaro - White Magic LV 3"))
        itempool.append(world.create_item("Class White Magic - Marumaro - Regenerate HP"))
        itempool.append(world.create_item("Class White Magic - Marumaro - White Magic LV 4"))
        itempool.append(world.create_item("Class White Magic - Marumaro - White Magic LV 5"))
        itempool.append(world.create_item("Class White Magic - Marumaro - White Magic LV 6"))
        itempool.append(world.create_item("Class White Magic - Marumaro - Quick Magic Charge"))
        itempool.append(world.create_item("Class White Magic - Marumaro - Resurrection"))
        itempool.append(world.create_item("Class White Magic - Zola - White Magic LV 1"))
        itempool.append(world.create_item("Class White Magic - Zola - Enhance Item Effect"))
        itempool.append(world.create_item("Class White Magic - Zola - White Magic LV 2"))
        itempool.append(world.create_item("Class White Magic - Zola - Double Item"))
        itempool.append(world.create_item("Class White Magic - Zola - White Magic LV 3"))
        itempool.append(world.create_item("Class White Magic - Zola - Regenerate HP"))
        itempool.append(world.create_item("Class White Magic - Zola - White Magic LV 4"))
        itempool.append(world.create_item("Class White Magic - Zola - White Magic LV 5"))
        itempool.append(world.create_item("Class White Magic - Zola - White Magic LV 6"))
        itempool.append(world.create_item("Class White Magic - Zola - Quick Magic Charge"))
        itempool.append(world.create_item("Class White Magic - Zola - Resurrection"))
        itempool.append(world.create_item("Class Black Magic - Shu - Black Magic LV 1"))
        itempool.append(world.create_item("Class Black Magic - Shu - Regenerate MP"))
        itempool.append(world.create_item("Class Black Magic - Shu - Black Magic LV 2"))
        itempool.append(world.create_item("Class Black Magic - Shu - Black Magic LV 3"))
        itempool.append(world.create_item("Class Black Magic - Shu - Boost Max MP +25%"))
        itempool.append(world.create_item("Class Black Magic - Shu - Black Magic LV 4"))
        itempool.append(world.create_item("Class Black Magic - Shu - Black Magic LV 5"))
        itempool.append(world.create_item("Class Black Magic - Shu - Boost Max MP +50%"))
        itempool.append(world.create_item("Class Black Magic - Shu - Black Magic LV 6"))
        itempool.append(world.create_item("Class Black Magic - Jiro - Black Magic LV 1"))
        itempool.append(world.create_item("Class Black Magic - Jiro - Regenerate MP"))
        itempool.append(world.create_item("Class Black Magic - Jiro - Black Magic LV 2"))
        itempool.append(world.create_item("Class Black Magic - Jiro - Black Magic LV 3"))
        itempool.append(world.create_item("Class Black Magic - Jiro - Boost Max MP +25%"))
        itempool.append(world.create_item("Class Black Magic - Jiro - Black Magic LV 4"))
        itempool.append(world.create_item("Class Black Magic - Jiro - Black Magic LV 5"))
        itempool.append(world.create_item("Class Black Magic - Jiro - Boost Max MP +50%"))
        itempool.append(world.create_item("Class Black Magic - Jiro - Black Magic LV 6"))
        itempool.append(world.create_item("Class Black Magic - Kluke - Black Magic LV 1"))
        itempool.append(world.create_item("Class Black Magic - Kluke - Regenerate MP"))
        itempool.append(world.create_item("Class Black Magic - Kluke - Black Magic LV 2"))
        itempool.append(world.create_item("Class Black Magic - Kluke - Black Magic LV 3"))
        itempool.append(world.create_item("Class Black Magic - Kluke - Boost Max MP +25%"))
        itempool.append(world.create_item("Class Black Magic - Kluke - Black Magic LV 4"))
        itempool.append(world.create_item("Class Black Magic - Kluke - Black Magic LV 5"))
        itempool.append(world.create_item("Class Black Magic - Kluke - Boost Max MP +50%"))
        itempool.append(world.create_item("Class Black Magic - Kluke - Black Magic LV 6"))
        itempool.append(world.create_item("Class Black Magic - Marumaro - Black Magic LV 1"))
        itempool.append(world.create_item("Class Black Magic - Marumaro - Regenerate MP"))
        itempool.append(world.create_item("Class Black Magic - Marumaro - Black Magic LV 2"))
        itempool.append(world.create_item("Class Black Magic - Marumaro - Black Magic LV 3"))
        itempool.append(world.create_item("Class Black Magic - Marumaro - Boost Max MP +25%"))
        itempool.append(world.create_item("Class Black Magic - Marumaro - Black Magic LV 4"))
        itempool.append(world.create_item("Class Black Magic - Marumaro - Black Magic LV 5"))
        itempool.append(world.create_item("Class Black Magic - Marumaro - Boost Max MP +50%"))
        itempool.append(world.create_item("Class Black Magic - Marumaro - Black Magic LV 6"))
        itempool.append(world.create_item("Class Black Magic - Zola - Black Magic LV 1"))
        itempool.append(world.create_item("Class Black Magic - Zola - Regenerate MP"))
        itempool.append(world.create_item("Class Black Magic - Zola - Black Magic LV 2"))
        itempool.append(world.create_item("Class Black Magic - Zola - Black Magic LV 3"))
        itempool.append(world.create_item("Class Black Magic - Zola - Boost Max MP +25%"))
        itempool.append(world.create_item("Class Black Magic - Zola - Black Magic LV 4"))
        itempool.append(world.create_item("Class Black Magic - Zola - Black Magic LV 5"))
        itempool.append(world.create_item("Class Black Magic - Zola - Boost Max MP +50%"))
        itempool.append(world.create_item("Class Black Magic - Zola - Black Magic LV 6"))
        itempool.append(world.create_item("Class Support Magic - Shu - Support Magic LV 1"))
        itempool.append(world.create_item("Class Support Magic - Shu - Support Magic LV 2"))
        itempool.append(world.create_item("Class Support Magic - Shu - Support Magic LV 3"))
        itempool.append(world.create_item("Class Support Magic - Shu - Spell Duration +50%"))
        itempool.append(world.create_item("Class Support Magic - Shu - Support Magic LV 4"))
        itempool.append(world.create_item("Class Support Magic - Shu - Support Magic LV 5"))
        itempool.append(world.create_item("Class Support Magic - Shu - Magic Essence"))
        itempool.append(world.create_item("Class Support Magic - Shu - Support Magic LV 6"))
        itempool.append(world.create_item("Class Support Magic - Shu - Double-Cast"))
        itempool.append(world.create_item("Class Support Magic - Jiro - Support Magic LV 1"))
        itempool.append(world.create_item("Class Support Magic - Jiro - Support Magic LV 2"))
        itempool.append(world.create_item("Class Support Magic - Jiro - Support Magic LV 3"))
        itempool.append(world.create_item("Class Support Magic - Jiro - Spell Duration +50%"))
        itempool.append(world.create_item("Class Support Magic - Jiro - Support Magic LV 4"))
        itempool.append(world.create_item("Class Support Magic - Jiro - Support Magic LV 5"))
        itempool.append(world.create_item("Class Support Magic - Jiro - Magic Essence"))
        itempool.append(world.create_item("Class Support Magic - Jiro - Support Magic LV 6"))
        itempool.append(world.create_item("Class Support Magic - Jiro - Double-Cast"))
        itempool.append(world.create_item("Class Support Magic - Kluke - Support Magic LV 1"))
        itempool.append(world.create_item("Class Support Magic - Kluke - Support Magic LV 2"))
        itempool.append(world.create_item("Class Support Magic - Kluke - Support Magic LV 3"))
        itempool.append(world.create_item("Class Support Magic - Kluke - Spell Duration +50%"))
        itempool.append(world.create_item("Class Support Magic - Kluke - Support Magic LV 4"))
        itempool.append(world.create_item("Class Support Magic - Kluke - Support Magic LV 5"))
        itempool.append(world.create_item("Class Support Magic - Kluke - Magic Essence"))
        itempool.append(world.create_item("Class Support Magic - Kluke - Support Magic LV 6"))
        itempool.append(world.create_item("Class Support Magic - Kluke - Double-Cast"))
        itempool.append(world.create_item("Class Support Magic - Marumaro - Support Magic LV 1"))
        itempool.append(world.create_item("Class Support Magic - Marumaro - Support Magic LV 2"))
        itempool.append(world.create_item("Class Support Magic - Marumaro - Support Magic LV 3"))
        itempool.append(world.create_item("Class Support Magic - Marumaro - Spell Duration +50%"))
        itempool.append(world.create_item("Class Support Magic - Marumaro - Support Magic LV 4"))
        itempool.append(world.create_item("Class Support Magic - Marumaro - Support Magic LV 5"))
        itempool.append(world.create_item("Class Support Magic - Marumaro - Magic Essence"))
        itempool.append(world.create_item("Class Support Magic - Marumaro - Support Magic LV 6"))
        itempool.append(world.create_item("Class Support Magic - Marumaro - Double-Cast"))
        itempool.append(world.create_item("Class Support Magic - Zola - Support Magic LV 1"))
        itempool.append(world.create_item("Class Support Magic - Zola - Support Magic LV 2"))
        itempool.append(world.create_item("Class Support Magic - Zola - Support Magic LV 3"))
        itempool.append(world.create_item("Class Support Magic - Zola - Spell Duration +50%"))
        itempool.append(world.create_item("Class Support Magic - Zola - Support Magic LV 4"))
        itempool.append(world.create_item("Class Support Magic - Zola - Support Magic LV 5"))
        itempool.append(world.create_item("Class Support Magic - Zola - Magic Essence"))
        itempool.append(world.create_item("Class Support Magic - Zola - Support Magic LV 6"))
        itempool.append(world.create_item("Class Support Magic - Zola - Double-Cast"))
        itempool.append(world.create_item("Class Barrier Magic - Shu - Barrier Magic LV 1"))
        itempool.append(world.create_item("Class Barrier Magic - Shu - Field Barrier 1"))
        itempool.append(world.create_item("Class Barrier Magic - Shu - Barrier Magic LV 2"))
        itempool.append(world.create_item("Class Barrier Magic - Shu - Magic Fence"))
        itempool.append(world.create_item("Class Barrier Magic - Shu - Barrier Magic LV 3"))
        itempool.append(world.create_item("Class Barrier Magic - Shu - Barrier Magic LV 4"))
        itempool.append(world.create_item("Class Barrier Magic - Shu - Field Barrier 2"))
        itempool.append(world.create_item("Class Barrier Magic - Shu - Distress Barrier"))
        itempool.append(world.create_item("Class Barrier Magic - Shu - Barrier Magic LV 5"))
        itempool.append(world.create_item("Class Barrier Magic - Shu - Barrier Magic LV 6"))
        itempool.append(world.create_item("Class Barrier Magic - Shu - Field Barrier 3"))
        itempool.append(world.create_item("Class Barrier Magic - Jiro - Barrier Magic LV 1"))
        itempool.append(world.create_item("Class Barrier Magic - Jiro - Field Barrier 1"))
        itempool.append(world.create_item("Class Barrier Magic - Jiro - Barrier Magic LV 2"))
        itempool.append(world.create_item("Class Barrier Magic - Jiro - Magic Fence"))
        itempool.append(world.create_item("Class Barrier Magic - Jiro - Barrier Magic LV 3"))
        itempool.append(world.create_item("Class Barrier Magic - Jiro - Barrier Magic LV 4"))
        itempool.append(world.create_item("Class Barrier Magic - Jiro - Field Barrier 2"))
        itempool.append(world.create_item("Class Barrier Magic - Jiro - Distress Barrier"))
        itempool.append(world.create_item("Class Barrier Magic - Jiro - Barrier Magic LV 5"))
        itempool.append(world.create_item("Class Barrier Magic - Jiro - Barrier Magic LV 6"))
        itempool.append(world.create_item("Class Barrier Magic - Jiro - Field Barrier 3"))
        itempool.append(world.create_item("Class Barrier Magic - Kluke - Barrier Magic LV 1"))
        itempool.append(world.create_item("Class Barrier Magic - Kluke - Field Barrier 1"))
        itempool.append(world.create_item("Class Barrier Magic - Kluke - Barrier Magic LV 2"))
        itempool.append(world.create_item("Class Barrier Magic - Kluke - Magic Fence"))
        itempool.append(world.create_item("Class Barrier Magic - Kluke - Barrier Magic LV 3"))
        itempool.append(world.create_item("Class Barrier Magic - Kluke - Barrier Magic LV 4"))
        itempool.append(world.create_item("Class Barrier Magic - Kluke - Field Barrier 2"))
        itempool.append(world.create_item("Class Barrier Magic - Kluke - Distress Barrier"))
        itempool.append(world.create_item("Class Barrier Magic - Kluke - Barrier Magic LV 5"))
        itempool.append(world.create_item("Class Barrier Magic - Kluke - Barrier Magic LV 6"))
        itempool.append(world.create_item("Class Barrier Magic - Kluke - Field Barrier 3"))
        itempool.append(world.create_item("Class Barrier Magic - Marumaro - Barrier Magic LV 1"))
        itempool.append(world.create_item("Class Barrier Magic - Marumaro - Field Barrier 1"))
        itempool.append(world.create_item("Class Barrier Magic - Marumaro - Barrier Magic LV 2"))
        itempool.append(world.create_item("Class Barrier Magic - Marumaro - Magic Fence"))
        itempool.append(world.create_item("Class Barrier Magic - Marumaro - Barrier Magic LV 3"))
        itempool.append(world.create_item("Class Barrier Magic - Marumaro - Barrier Magic LV 4"))
        itempool.append(world.create_item("Class Barrier Magic - Marumaro - Field Barrier 2"))
        itempool.append(world.create_item("Class Barrier Magic - Marumaro - Distress Barrier"))
        itempool.append(world.create_item("Class Barrier Magic - Marumaro - Barrier Magic LV 5"))
        itempool.append(world.create_item("Class Barrier Magic - Marumaro - Barrier Magic LV 6"))
        itempool.append(world.create_item("Class Barrier Magic - Marumaro - Field Barrier 3"))
        itempool.append(world.create_item("Class Barrier Magic - Zola - Barrier Magic LV 1"))
        itempool.append(world.create_item("Class Barrier Magic - Zola - Field Barrier 1"))
        itempool.append(world.create_item("Class Barrier Magic - Zola - Barrier Magic LV 2"))
        itempool.append(world.create_item("Class Barrier Magic - Zola - Magic Fence"))
        itempool.append(world.create_item("Class Barrier Magic - Zola - Barrier Magic LV 3"))
        itempool.append(world.create_item("Class Barrier Magic - Zola - Barrier Magic LV 4"))
        itempool.append(world.create_item("Class Barrier Magic - Zola - Field Barrier 2"))
        itempool.append(world.create_item("Class Barrier Magic - Zola - Distress Barrier"))
        itempool.append(world.create_item("Class Barrier Magic - Zola - Barrier Magic LV 5"))
        itempool.append(world.create_item("Class Barrier Magic - Zola - Barrier Magic LV 6"))
        itempool.append(world.create_item("Class Barrier Magic - Zola - Field Barrier 3"))
        itempool.append(world.create_item("Class Sword Master - Shu - Magic Sword LV 1"))
        itempool.append(world.create_item("Class Sword Master - Shu - Mow Down 1"))
        itempool.append(world.create_item("Class Sword Master - Shu - Magic Sword LV 2"))
        itempool.append(world.create_item("Class Sword Master - Shu - Absorb HP"))
        itempool.append(world.create_item("Class Sword Master - Shu - Magic Sword LV 3"))
        itempool.append(world.create_item("Class Sword Master - Shu - Mow Down 2"))
        itempool.append(world.create_item("Class Sword Master - Shu - Magic Sword LV 4"))
        itempool.append(world.create_item("Class Sword Master - Shu - Boost Critical Damage"))
        itempool.append(world.create_item("Class Sword Master - Shu - Magic Sword LV 5"))
        itempool.append(world.create_item("Class Sword Master - Shu - Absorb MP"))
        itempool.append(world.create_item("Class Sword Master - Shu - Magic Sword LV 6"))
        itempool.append(world.create_item("Class Sword Master - Jiro - Magic Sword LV 1"))
        itempool.append(world.create_item("Class Sword Master - Jiro - Mow Down 1"))
        itempool.append(world.create_item("Class Sword Master - Jiro - Magic Sword LV 2"))
        itempool.append(world.create_item("Class Sword Master - Jiro - Absorb HP"))
        itempool.append(world.create_item("Class Sword Master - Jiro - Magic Sword LV 3"))
        itempool.append(world.create_item("Class Sword Master - Jiro - Mow Down 2"))
        itempool.append(world.create_item("Class Sword Master - Jiro - Magic Sword LV 4"))
        itempool.append(world.create_item("Class Sword Master - Jiro - Boost Critical Damage"))
        itempool.append(world.create_item("Class Sword Master - Jiro - Magic Sword LV 5"))
        itempool.append(world.create_item("Class Sword Master - Jiro - Absorb MP"))
        itempool.append(world.create_item("Class Sword Master - Jiro - Magic Sword LV 6"))
        itempool.append(world.create_item("Class Sword Master - Kluke - Magic Sword LV 1"))
        itempool.append(world.create_item("Class Sword Master - Kluke - Mow Down 1"))
        itempool.append(world.create_item("Class Sword Master - Kluke - Magic Sword LV 2"))
        itempool.append(world.create_item("Class Sword Master - Kluke - Absorb HP"))
        itempool.append(world.create_item("Class Sword Master - Kluke - Magic Sword LV 3"))
        itempool.append(world.create_item("Class Sword Master - Kluke - Mow Down 2"))
        itempool.append(world.create_item("Class Sword Master - Kluke - Magic Sword LV 4"))
        itempool.append(world.create_item("Class Sword Master - Kluke - Boost Critical Damage"))
        itempool.append(world.create_item("Class Sword Master - Kluke - Magic Sword LV 5"))
        itempool.append(world.create_item("Class Sword Master - Kluke - Absorb MP"))
        itempool.append(world.create_item("Class Sword Master - Kluke - Magic Sword LV 6"))
        itempool.append(world.create_item("Class Sword Master - Marumaro - Magic Sword LV 1"))
        itempool.append(world.create_item("Class Sword Master - Marumaro - Mow Down 1"))
        itempool.append(world.create_item("Class Sword Master - Marumaro - Magic Sword LV 2"))
        itempool.append(world.create_item("Class Sword Master - Marumaro - Absorb HP"))
        itempool.append(world.create_item("Class Sword Master - Marumaro - Magic Sword LV 3"))
        itempool.append(world.create_item("Class Sword Master - Marumaro - Mow Down 2"))
        itempool.append(world.create_item("Class Sword Master - Marumaro - Magic Sword LV 4"))
        itempool.append(world.create_item("Class Sword Master - Marumaro - Boost Critical Damage"))
        itempool.append(world.create_item("Class Sword Master - Marumaro - Magic Sword LV 5"))
        itempool.append(world.create_item("Class Sword Master - Marumaro - Absorb MP"))
        itempool.append(world.create_item("Class Sword Master - Marumaro - Magic Sword LV 6"))
        itempool.append(world.create_item("Class Sword Master - Zola - Magic Sword LV 1"))
        itempool.append(world.create_item("Class Sword Master - Zola - Mow Down 1"))
        itempool.append(world.create_item("Class Sword Master - Zola - Magic Sword LV 2"))
        itempool.append(world.create_item("Class Sword Master - Zola - Absorb HP"))
        itempool.append(world.create_item("Class Sword Master - Zola - Magic Sword LV 3"))
        itempool.append(world.create_item("Class Sword Master - Zola - Mow Down 2"))
        itempool.append(world.create_item("Class Sword Master - Zola - Magic Sword LV 4"))
        itempool.append(world.create_item("Class Sword Master - Zola - Boost Critical Damage"))
        itempool.append(world.create_item("Class Sword Master - Zola - Magic Sword LV 5"))
        itempool.append(world.create_item("Class Sword Master - Zola - Absorb MP"))
        itempool.append(world.create_item("Class Sword Master - Zola - Magic Sword LV 6"))
        itempool.append(world.create_item("Class Monk - Shu - Attract Aura"))
        itempool.append(world.create_item("Class Monk - Shu - Counterattack Boost"))
        itempool.append(world.create_item("Class Monk - Shu - Meditation"))
        itempool.append(world.create_item("Class Monk - Shu - Charged Attack"))
        itempool.append(world.create_item("Class Monk - Shu - Critical Hit Lift"))
        itempool.append(world.create_item("Class Monk - Shu - Battle Essence"))
        itempool.append(world.create_item("Class Monk - Shu - Repel Aura"))
        itempool.append(world.create_item("Class Monk - Shu - Attack Amp"))
        itempool.append(world.create_item("Class Monk - Shu - Less Is More"))
        itempool.append(world.create_item("Class Monk - Shu - Absolute Counterattack"))
        itempool.append(world.create_item("Class Monk - Jiro - Attract Aura"))
        itempool.append(world.create_item("Class Monk - Jiro - Counterattack Boost"))
        itempool.append(world.create_item("Class Monk - Jiro - Meditation"))
        itempool.append(world.create_item("Class Monk - Jiro - Charged Attack"))
        itempool.append(world.create_item("Class Monk - Jiro - Critical Hit Lift"))
        itempool.append(world.create_item("Class Monk - Jiro - Battle Essence"))
        itempool.append(world.create_item("Class Monk - Jiro - Repel Aura"))
        itempool.append(world.create_item("Class Monk - Jiro - Attack Amp"))
        itempool.append(world.create_item("Class Monk - Jiro - Less Is More"))
        itempool.append(world.create_item("Class Monk - Jiro - Absolute Counterattack"))
        itempool.append(world.create_item("Class Monk - Kluke - Attract Aura"))
        itempool.append(world.create_item("Class Monk - Kluke - Counterattack Boost"))
        itempool.append(world.create_item("Class Monk - Kluke - Meditation"))
        itempool.append(world.create_item("Class Monk - Kluke - Charged Attack"))
        itempool.append(world.create_item("Class Monk - Kluke - Critical Hit Lift"))
        itempool.append(world.create_item("Class Monk - Kluke - Battle Essence"))
        itempool.append(world.create_item("Class Monk - Kluke - Repel Aura"))
        itempool.append(world.create_item("Class Monk - Kluke - Attack Amp"))
        itempool.append(world.create_item("Class Monk - Kluke - Less Is More"))
        itempool.append(world.create_item("Class Monk - Kluke - Absolute Counterattack"))
        itempool.append(world.create_item("Class Monk - Marumaro - Attract Aura"))
        itempool.append(world.create_item("Class Monk - Marumaro - Counterattack Boost"))
        itempool.append(world.create_item("Class Monk - Marumaro - Meditation"))
        itempool.append(world.create_item("Class Monk - Marumaro - Charged Attack"))
        itempool.append(world.create_item("Class Monk - Marumaro - Critical Hit Lift"))
        itempool.append(world.create_item("Class Monk - Marumaro - Battle Essence"))
        itempool.append(world.create_item("Class Monk - Marumaro - Repel Aura"))
        itempool.append(world.create_item("Class Monk - Marumaro - Attack Amp"))
        itempool.append(world.create_item("Class Monk - Marumaro - Less Is More"))
        itempool.append(world.create_item("Class Monk - Marumaro - Absolute Counterattack"))
        itempool.append(world.create_item("Class Monk - Zola - Attract Aura"))
        itempool.append(world.create_item("Class Monk - Zola - Counterattack Boost"))
        itempool.append(world.create_item("Class Monk - Zola - Meditation"))
        itempool.append(world.create_item("Class Monk - Zola - Charged Attack"))
        itempool.append(world.create_item("Class Monk - Zola - Critical Hit Lift"))
        itempool.append(world.create_item("Class Monk - Zola - Battle Essence"))
        itempool.append(world.create_item("Class Monk - Zola - Repel Aura"))
        itempool.append(world.create_item("Class Monk - Zola - Attack Amp"))
        itempool.append(world.create_item("Class Monk - Zola - Less Is More"))
        itempool.append(world.create_item("Class Monk - Zola - Absolute Counterattack"))
        itempool.append(world.create_item("Class Guardian - Shu - Guard"))
        itempool.append(world.create_item("Class Guardian - Shu - Magic Defense Up"))
        itempool.append(world.create_item("Class Guardian - Shu - Boost Max HP +25%"))
        itempool.append(world.create_item("Class Guardian - Shu - Sentinel Shield"))
        itempool.append(world.create_item("Class Guardian - Shu - Caution"))
        itempool.append(world.create_item("Class Guardian - Shu - Charged Defense"))
        itempool.append(world.create_item("Class Guardian - Shu - Vigilance"))
        itempool.append(world.create_item("Class Guardian - Shu - Endure"))
        itempool.append(world.create_item("Class Guardian - Shu - Boost Max HP +50%"))
        itempool.append(world.create_item("Class Guardian - Shu - Total Guard"))
        itempool.append(world.create_item("Class Guardian - Shu - Berserker"))
        itempool.append(world.create_item("Class Guardian - Jiro - Guard"))
        itempool.append(world.create_item("Class Guardian - Jiro - Magic Defense Up"))
        itempool.append(world.create_item("Class Guardian - Jiro - Boost Max HP +25%"))
        itempool.append(world.create_item("Class Guardian - Jiro - Sentinel Shield"))
        itempool.append(world.create_item("Class Guardian - Jiro - Caution"))
        itempool.append(world.create_item("Class Guardian - Jiro - Charged Defense"))
        itempool.append(world.create_item("Class Guardian - Jiro - Vigilance"))
        itempool.append(world.create_item("Class Guardian - Jiro - Endure"))
        itempool.append(world.create_item("Class Guardian - Jiro - Boost Max HP +50%"))
        itempool.append(world.create_item("Class Guardian - Jiro - Total Guard"))
        itempool.append(world.create_item("Class Guardian - Jiro - Berserker"))
        itempool.append(world.create_item("Class Guardian - Kluke - Guard"))
        itempool.append(world.create_item("Class Guardian - Kluke - Magic Defense Up"))
        itempool.append(world.create_item("Class Guardian - Kluke - Boost Max HP +25%"))
        itempool.append(world.create_item("Class Guardian - Kluke - Sentinel Shield"))
        itempool.append(world.create_item("Class Guardian - Kluke - Caution"))
        itempool.append(world.create_item("Class Guardian - Kluke - Charged Defense"))
        itempool.append(world.create_item("Class Guardian - Kluke - Vigilance"))
        itempool.append(world.create_item("Class Guardian - Kluke - Endure"))
        itempool.append(world.create_item("Class Guardian - Kluke - Boost Max HP +50%"))
        itempool.append(world.create_item("Class Guardian - Kluke - Total Guard"))
        itempool.append(world.create_item("Class Guardian - Kluke - Berserker"))
        itempool.append(world.create_item("Class Guardian - Marumaro - Guard"))
        itempool.append(world.create_item("Class Guardian - Marumaro - Magic Defense Up"))
        itempool.append(world.create_item("Class Guardian - Marumaro - Boost Max HP +25%"))
        itempool.append(world.create_item("Class Guardian - Marumaro - Sentinel Shield"))
        itempool.append(world.create_item("Class Guardian - Marumaro - Caution"))
        itempool.append(world.create_item("Class Guardian - Marumaro - Charged Defense"))
        itempool.append(world.create_item("Class Guardian - Marumaro - Vigilance"))
        itempool.append(world.create_item("Class Guardian - Marumaro - Endure"))
        itempool.append(world.create_item("Class Guardian - Marumaro - Boost Max HP +50%"))
        itempool.append(world.create_item("Class Guardian - Marumaro - Total Guard"))
        itempool.append(world.create_item("Class Guardian - Marumaro - Berserker"))
        itempool.append(world.create_item("Class Guardian - Zola - Guard"))
        itempool.append(world.create_item("Class Guardian - Zola - Magic Defense Up"))
        itempool.append(world.create_item("Class Guardian - Zola - Boost Max HP +25%"))
        itempool.append(world.create_item("Class Guardian - Zola - Sentinel Shield"))
        itempool.append(world.create_item("Class Guardian - Zola - Caution"))
        itempool.append(world.create_item("Class Guardian - Zola - Charged Defense"))
        itempool.append(world.create_item("Class Guardian - Zola - Vigilance"))
        itempool.append(world.create_item("Class Guardian - Zola - Endure"))
        itempool.append(world.create_item("Class Guardian - Zola - Boost Max HP +50%"))
        itempool.append(world.create_item("Class Guardian - Zola - Total Guard"))
        itempool.append(world.create_item("Class Guardian - Zola - Berserker"))
        itempool.append(world.create_item("Class Assassin - Shu - Steal"))
        itempool.append(world.create_item("Class Assassin - Shu - Security"))
        itempool.append(world.create_item("Class Assassin - Shu - Stun Bomb"))
        itempool.append(world.create_item("Class Assassin - Shu - Negotiate"))
        itempool.append(world.create_item("Class Assassin - Shu - Ninja Swiftness"))
        itempool.append(world.create_item("Class Assassin - Shu - Stealth"))
        itempool.append(world.create_item("Class Assassin - Shu - Surprise"))
        itempool.append(world.create_item("Class Assassin - Shu - Loot"))
        itempool.append(world.create_item("Class Assassin - Shu - Long-Range Attack"))
        itempool.append(world.create_item("Class Assassin - Shu - Control"))
        itempool.append(world.create_item("Class Assassin - Shu - Treasure Hunt"))
        itempool.append(world.create_item("Class Assassin - Shu - Double Strike"))
        itempool.append(world.create_item("Class Assassin - Jiro - Steal"))
        itempool.append(world.create_item("Class Assassin - Jiro - Security"))
        itempool.append(world.create_item("Class Assassin - Jiro - Stun Bomb"))
        itempool.append(world.create_item("Class Assassin - Jiro - Negotiate"))
        itempool.append(world.create_item("Class Assassin - Jiro - Ninja Swiftness"))
        itempool.append(world.create_item("Class Assassin - Jiro - Stealth"))
        itempool.append(world.create_item("Class Assassin - Jiro - Surprise"))
        itempool.append(world.create_item("Class Assassin - Jiro - Loot"))
        itempool.append(world.create_item("Class Assassin - Jiro - Long-Range Attack"))
        itempool.append(world.create_item("Class Assassin - Jiro - Control"))
        itempool.append(world.create_item("Class Assassin - Jiro - Treasure Hunt"))
        itempool.append(world.create_item("Class Assassin - Jiro - Double Strike"))
        itempool.append(world.create_item("Class Assassin - Kluke - Steal"))
        itempool.append(world.create_item("Class Assassin - Kluke - Security"))
        itempool.append(world.create_item("Class Assassin - Kluke - Stun Bomb"))
        itempool.append(world.create_item("Class Assassin - Kluke - Negotiate"))
        itempool.append(world.create_item("Class Assassin - Kluke - Ninja Swiftness"))
        itempool.append(world.create_item("Class Assassin - Kluke - Stealth"))
        itempool.append(world.create_item("Class Assassin - Kluke - Surprise"))
        itempool.append(world.create_item("Class Assassin - Kluke - Loot"))
        itempool.append(world.create_item("Class Assassin - Kluke - Long-Range Attack"))
        itempool.append(world.create_item("Class Assassin - Kluke - Control"))
        itempool.append(world.create_item("Class Assassin - Kluke - Treasure Hunt"))
        itempool.append(world.create_item("Class Assassin - Kluke - Double Strike"))
        itempool.append(world.create_item("Class Assassin - Marumaro - Steal"))
        itempool.append(world.create_item("Class Assassin - Marumaro - Security"))
        itempool.append(world.create_item("Class Assassin - Marumaro - Stun Bomb"))
        itempool.append(world.create_item("Class Assassin - Marumaro - Negotiate"))
        itempool.append(world.create_item("Class Assassin - Marumaro - Ninja Swiftness"))
        itempool.append(world.create_item("Class Assassin - Marumaro - Stealth"))
        itempool.append(world.create_item("Class Assassin - Marumaro - Surprise"))
        itempool.append(world.create_item("Class Assassin - Marumaro - Loot"))
        itempool.append(world.create_item("Class Assassin - Marumaro - Long-Range Attack"))
        itempool.append(world.create_item("Class Assassin - Marumaro - Control"))
        itempool.append(world.create_item("Class Assassin - Marumaro - Treasure Hunt"))
        itempool.append(world.create_item("Class Assassin - Marumaro - Double Strike"))
        itempool.append(world.create_item("Class Assassin - Zola - Steal"))
        itempool.append(world.create_item("Class Assassin - Zola - Security"))
        itempool.append(world.create_item("Class Assassin - Zola - Stun Bomb"))
        itempool.append(world.create_item("Class Assassin - Zola - Negotiate"))
        itempool.append(world.create_item("Class Assassin - Zola - Ninja Swiftness"))
        itempool.append(world.create_item("Class Assassin - Zola - Stealth"))
        itempool.append(world.create_item("Class Assassin - Zola - Surprise"))
        itempool.append(world.create_item("Class Assassin - Zola - Loot"))
        itempool.append(world.create_item("Class Assassin - Zola - Long-Range Attack"))
        itempool.append(world.create_item("Class Assassin - Zola - Control"))
        itempool.append(world.create_item("Class Assassin - Zola - Treasure Hunt"))
        itempool.append(world.create_item("Class Assassin - Zola - Double Strike"))
        itempool.append(world.create_item("Class Generalist - Shu - Accessory +1"))
        itempool.append(world.create_item("Class Generalist - Shu - Skill +2"))
        itempool.append(world.create_item("Class Generalist - Shu - Skill +3"))
        itempool.append(world.create_item("Class Generalist - Shu - Skill +4"))
        itempool.append(world.create_item("Class Generalist - Shu - Accessory +2"))
        itempool.append(world.create_item("Class Generalist - Shu - Skill +5"))
        itempool.append(world.create_item("Class Generalist - Shu - Skill +6"))
        itempool.append(world.create_item("Class Generalist - Shu - Skill +7"))
        itempool.append(world.create_item("Class Generalist - Shu - Accessory +3"))
        itempool.append(world.create_item("Class Generalist - Shu - Skill +8"))
        itempool.append(world.create_item("Class Generalist - Jiro - Accessory +1"))
        itempool.append(world.create_item("Class Generalist - Jiro - Skill +2"))
        itempool.append(world.create_item("Class Generalist - Jiro - Skill +3"))
        itempool.append(world.create_item("Class Generalist - Jiro - Skill +4"))
        itempool.append(world.create_item("Class Generalist - Jiro - Accessory +2"))
        itempool.append(world.create_item("Class Generalist - Jiro - Skill +5"))
        itempool.append(world.create_item("Class Generalist - Jiro - Skill +6"))
        itempool.append(world.create_item("Class Generalist - Jiro - Skill +7"))
        itempool.append(world.create_item("Class Generalist - Jiro - Accessory +3"))
        itempool.append(world.create_item("Class Generalist - Jiro - Skill +8"))
        itempool.append(world.create_item("Class Generalist - Kluke - Accessory +1"))
        itempool.append(world.create_item("Class Generalist - Kluke - Skill +2"))
        itempool.append(world.create_item("Class Generalist - Kluke - Skill +3"))
        itempool.append(world.create_item("Class Generalist - Kluke - Skill +4"))
        itempool.append(world.create_item("Class Generalist - Kluke - Accessory +2"))
        itempool.append(world.create_item("Class Generalist - Kluke - Skill +5"))
        itempool.append(world.create_item("Class Generalist - Kluke - Skill +6"))
        itempool.append(world.create_item("Class Generalist - Kluke - Skill +7"))
        itempool.append(world.create_item("Class Generalist - Kluke - Accessory +3"))
        itempool.append(world.create_item("Class Generalist - Kluke - Skill +8"))
        itempool.append(world.create_item("Class Generalist - Marumaro - Accessory +1"))
        itempool.append(world.create_item("Class Generalist - Marumaro - Skill +2"))
        itempool.append(world.create_item("Class Generalist - Marumaro - Skill +3"))
        itempool.append(world.create_item("Class Generalist - Marumaro - Skill +4"))
        itempool.append(world.create_item("Class Generalist - Marumaro - Accessory +2"))
        itempool.append(world.create_item("Class Generalist - Marumaro - Skill +5"))
        itempool.append(world.create_item("Class Generalist - Marumaro - Skill +6"))
        itempool.append(world.create_item("Class Generalist - Marumaro - Skill +7"))
        itempool.append(world.create_item("Class Generalist - Marumaro - Accessory +3"))
        itempool.append(world.create_item("Class Generalist - Marumaro - Skill +8"))
        itempool.append(world.create_item("Class Generalist - Zola - Accessory +1"))
        itempool.append(world.create_item("Class Generalist - Zola - Skill +2"))
        itempool.append(world.create_item("Class Generalist - Zola - Skill +3"))
        itempool.append(world.create_item("Class Generalist - Zola - Skill +4"))
        itempool.append(world.create_item("Class Generalist - Zola - Accessory +2"))
        itempool.append(world.create_item("Class Generalist - Zola - Skill +5"))
        itempool.append(world.create_item("Class Generalist - Zola - Skill +6"))
        itempool.append(world.create_item("Class Generalist - Zola - Skill +7"))
        itempool.append(world.create_item("Class Generalist - Zola - Accessory +3"))
        itempool.append(world.create_item("Class Generalist - Zola - Skill +8"))

    if world.options.skillsanity == "requires_rank_per_character":
        itempool.append(world.create_item("Class White Magic - Shu - White Magic LV 1"))
        itempool.append(world.create_item("Class White Magic - Shu - Enhance Item Effect"))
        itempool.append(world.create_item("Class White Magic - Shu - White Magic LV 2"))
        itempool.append(world.create_item("Class White Magic - Shu - Double Item"))
        itempool.append(world.create_item("Class White Magic - Shu - White Magic LV 3"))
        itempool.append(world.create_item("Class White Magic - Shu - Regenerate HP"))
        itempool.append(world.create_item("Class White Magic - Shu - White Magic LV 4"))
        itempool.append(world.create_item("Class White Magic - Shu - White Magic LV 5"))
        itempool.append(world.create_item("Class White Magic - Shu - White Magic LV 6"))
        itempool.append(world.create_item("Class White Magic - Shu - Quick Magic Charge"))
        itempool.append(world.create_item("Class White Magic - Shu - Resurrection"))
        itempool.append(world.create_item("Class White Magic - Jiro - White Magic LV 1"))
        itempool.append(world.create_item("Class White Magic - Jiro - Enhance Item Effect"))
        itempool.append(world.create_item("Class White Magic - Jiro - White Magic LV 2"))
        itempool.append(world.create_item("Class White Magic - Jiro - Double Item"))
        itempool.append(world.create_item("Class White Magic - Jiro - White Magic LV 3"))
        itempool.append(world.create_item("Class White Magic - Jiro - Regenerate HP"))
        itempool.append(world.create_item("Class White Magic - Jiro - White Magic LV 4"))
        itempool.append(world.create_item("Class White Magic - Jiro - White Magic LV 5"))
        itempool.append(world.create_item("Class White Magic - Jiro - White Magic LV 6"))
        itempool.append(world.create_item("Class White Magic - Jiro - Quick Magic Charge"))
        itempool.append(world.create_item("Class White Magic - Jiro - Resurrection"))
        itempool.append(world.create_item("Class White Magic - Kluke - White Magic LV 1"))
        itempool.append(world.create_item("Class White Magic - Kluke - Enhance Item Effect"))
        itempool.append(world.create_item("Class White Magic - Kluke - White Magic LV 2"))
        itempool.append(world.create_item("Class White Magic - Kluke - Double Item"))
        itempool.append(world.create_item("Class White Magic - Kluke - White Magic LV 3"))
        itempool.append(world.create_item("Class White Magic - Kluke - Regenerate HP"))
        itempool.append(world.create_item("Class White Magic - Kluke - White Magic LV 4"))
        itempool.append(world.create_item("Class White Magic - Kluke - White Magic LV 5"))
        itempool.append(world.create_item("Class White Magic - Kluke - White Magic LV 6"))
        itempool.append(world.create_item("Class White Magic - Kluke - Quick Magic Charge"))
        itempool.append(world.create_item("Class White Magic - Kluke - Resurrection"))
        itempool.append(world.create_item("Class White Magic - Marumaro - White Magic LV 1"))
        itempool.append(world.create_item("Class White Magic - Marumaro - Enhance Item Effect"))
        itempool.append(world.create_item("Class White Magic - Marumaro - White Magic LV 2"))
        itempool.append(world.create_item("Class White Magic - Marumaro - Double Item"))
        itempool.append(world.create_item("Class White Magic - Marumaro - White Magic LV 3"))
        itempool.append(world.create_item("Class White Magic - Marumaro - Regenerate HP"))
        itempool.append(world.create_item("Class White Magic - Marumaro - White Magic LV 4"))
        itempool.append(world.create_item("Class White Magic - Marumaro - White Magic LV 5"))
        itempool.append(world.create_item("Class White Magic - Marumaro - White Magic LV 6"))
        itempool.append(world.create_item("Class White Magic - Marumaro - Quick Magic Charge"))
        itempool.append(world.create_item("Class White Magic - Marumaro - Resurrection"))
        itempool.append(world.create_item("Class White Magic - Zola - White Magic LV 1"))
        itempool.append(world.create_item("Class White Magic - Zola - Enhance Item Effect"))
        itempool.append(world.create_item("Class White Magic - Zola - White Magic LV 2"))
        itempool.append(world.create_item("Class White Magic - Zola - Double Item"))
        itempool.append(world.create_item("Class White Magic - Zola - White Magic LV 3"))
        itempool.append(world.create_item("Class White Magic - Zola - Regenerate HP"))
        itempool.append(world.create_item("Class White Magic - Zola - White Magic LV 4"))
        itempool.append(world.create_item("Class White Magic - Zola - White Magic LV 5"))
        itempool.append(world.create_item("Class White Magic - Zola - White Magic LV 6"))
        itempool.append(world.create_item("Class White Magic - Zola - Quick Magic Charge"))
        itempool.append(world.create_item("Class White Magic - Zola - Resurrection"))
        itempool.append(world.create_item("Class Black Magic - Shu - Black Magic LV 1"))
        itempool.append(world.create_item("Class Black Magic - Shu - Regenerate MP"))
        itempool.append(world.create_item("Class Black Magic - Shu - Black Magic LV 2"))
        itempool.append(world.create_item("Class Black Magic - Shu - Black Magic LV 3"))
        itempool.append(world.create_item("Class Black Magic - Shu - Boost Max MP +25%"))
        itempool.append(world.create_item("Class Black Magic - Shu - Black Magic LV 4"))
        itempool.append(world.create_item("Class Black Magic - Shu - Black Magic LV 5"))
        itempool.append(world.create_item("Class Black Magic - Shu - Boost Max MP +50%"))
        itempool.append(world.create_item("Class Black Magic - Shu - Black Magic LV 6"))
        itempool.append(world.create_item("Class Black Magic - Jiro - Black Magic LV 1"))
        itempool.append(world.create_item("Class Black Magic - Jiro - Regenerate MP"))
        itempool.append(world.create_item("Class Black Magic - Jiro - Black Magic LV 2"))
        itempool.append(world.create_item("Class Black Magic - Jiro - Black Magic LV 3"))
        itempool.append(world.create_item("Class Black Magic - Jiro - Boost Max MP +25%"))
        itempool.append(world.create_item("Class Black Magic - Jiro - Black Magic LV 4"))
        itempool.append(world.create_item("Class Black Magic - Jiro - Black Magic LV 5"))
        itempool.append(world.create_item("Class Black Magic - Jiro - Boost Max MP +50%"))
        itempool.append(world.create_item("Class Black Magic - Jiro - Black Magic LV 6"))
        itempool.append(world.create_item("Class Black Magic - Kluke - Black Magic LV 1"))
        itempool.append(world.create_item("Class Black Magic - Kluke - Regenerate MP"))
        itempool.append(world.create_item("Class Black Magic - Kluke - Black Magic LV 2"))
        itempool.append(world.create_item("Class Black Magic - Kluke - Black Magic LV 3"))
        itempool.append(world.create_item("Class Black Magic - Kluke - Boost Max MP +25%"))
        itempool.append(world.create_item("Class Black Magic - Kluke - Black Magic LV 4"))
        itempool.append(world.create_item("Class Black Magic - Kluke - Black Magic LV 5"))
        itempool.append(world.create_item("Class Black Magic - Kluke - Boost Max MP +50%"))
        itempool.append(world.create_item("Class Black Magic - Kluke - Black Magic LV 6"))
        itempool.append(world.create_item("Class Black Magic - Marumaro - Black Magic LV 1"))
        itempool.append(world.create_item("Class Black Magic - Marumaro - Regenerate MP"))
        itempool.append(world.create_item("Class Black Magic - Marumaro - Black Magic LV 2"))
        itempool.append(world.create_item("Class Black Magic - Marumaro - Black Magic LV 3"))
        itempool.append(world.create_item("Class Black Magic - Marumaro - Boost Max MP +25%"))
        itempool.append(world.create_item("Class Black Magic - Marumaro - Black Magic LV 4"))
        itempool.append(world.create_item("Class Black Magic - Marumaro - Black Magic LV 5"))
        itempool.append(world.create_item("Class Black Magic - Marumaro - Boost Max MP +50%"))
        itempool.append(world.create_item("Class Black Magic - Marumaro - Black Magic LV 6"))
        itempool.append(world.create_item("Class Black Magic - Zola - Black Magic LV 1"))
        itempool.append(world.create_item("Class Black Magic - Zola - Regenerate MP"))
        itempool.append(world.create_item("Class Black Magic - Zola - Black Magic LV 2"))
        itempool.append(world.create_item("Class Black Magic - Zola - Black Magic LV 3"))
        itempool.append(world.create_item("Class Black Magic - Zola - Boost Max MP +25%"))
        itempool.append(world.create_item("Class Black Magic - Zola - Black Magic LV 4"))
        itempool.append(world.create_item("Class Black Magic - Zola - Black Magic LV 5"))
        itempool.append(world.create_item("Class Black Magic - Zola - Boost Max MP +50%"))
        itempool.append(world.create_item("Class Black Magic - Zola - Black Magic LV 6"))
        itempool.append(world.create_item("Class Support Magic - Shu - Support Magic LV 1"))
        itempool.append(world.create_item("Class Support Magic - Shu - Support Magic LV 2"))
        itempool.append(world.create_item("Class Support Magic - Shu - Support Magic LV 3"))
        itempool.append(world.create_item("Class Support Magic - Shu - Spell Duration +50%"))
        itempool.append(world.create_item("Class Support Magic - Shu - Support Magic LV 4"))
        itempool.append(world.create_item("Class Support Magic - Shu - Support Magic LV 5"))
        itempool.append(world.create_item("Class Support Magic - Shu - Magic Essence"))
        itempool.append(world.create_item("Class Support Magic - Shu - Support Magic LV 6"))
        itempool.append(world.create_item("Class Support Magic - Shu - Double-Cast"))
        itempool.append(world.create_item("Class Support Magic - Jiro - Support Magic LV 1"))
        itempool.append(world.create_item("Class Support Magic - Jiro - Support Magic LV 2"))
        itempool.append(world.create_item("Class Support Magic - Jiro - Support Magic LV 3"))
        itempool.append(world.create_item("Class Support Magic - Jiro - Spell Duration +50%"))
        itempool.append(world.create_item("Class Support Magic - Jiro - Support Magic LV 4"))
        itempool.append(world.create_item("Class Support Magic - Jiro - Support Magic LV 5"))
        itempool.append(world.create_item("Class Support Magic - Jiro - Magic Essence"))
        itempool.append(world.create_item("Class Support Magic - Jiro - Support Magic LV 6"))
        itempool.append(world.create_item("Class Support Magic - Jiro - Double-Cast"))
        itempool.append(world.create_item("Class Support Magic - Kluke - Support Magic LV 1"))
        itempool.append(world.create_item("Class Support Magic - Kluke - Support Magic LV 2"))
        itempool.append(world.create_item("Class Support Magic - Kluke - Support Magic LV 3"))
        itempool.append(world.create_item("Class Support Magic - Kluke - Spell Duration +50%"))
        itempool.append(world.create_item("Class Support Magic - Kluke - Support Magic LV 4"))
        itempool.append(world.create_item("Class Support Magic - Kluke - Support Magic LV 5"))
        itempool.append(world.create_item("Class Support Magic - Kluke - Magic Essence"))
        itempool.append(world.create_item("Class Support Magic - Kluke - Support Magic LV 6"))
        itempool.append(world.create_item("Class Support Magic - Kluke - Double-Cast"))
        itempool.append(world.create_item("Class Support Magic - Marumaro - Support Magic LV 1"))
        itempool.append(world.create_item("Class Support Magic - Marumaro - Support Magic LV 2"))
        itempool.append(world.create_item("Class Support Magic - Marumaro - Support Magic LV 3"))
        itempool.append(world.create_item("Class Support Magic - Marumaro - Spell Duration +50%"))
        itempool.append(world.create_item("Class Support Magic - Marumaro - Support Magic LV 4"))
        itempool.append(world.create_item("Class Support Magic - Marumaro - Support Magic LV 5"))
        itempool.append(world.create_item("Class Support Magic - Marumaro - Magic Essence"))
        itempool.append(world.create_item("Class Support Magic - Marumaro - Support Magic LV 6"))
        itempool.append(world.create_item("Class Support Magic - Marumaro - Double-Cast"))
        itempool.append(world.create_item("Class Support Magic - Zola - Support Magic LV 1"))
        itempool.append(world.create_item("Class Support Magic - Zola - Support Magic LV 2"))
        itempool.append(world.create_item("Class Support Magic - Zola - Support Magic LV 3"))
        itempool.append(world.create_item("Class Support Magic - Zola - Spell Duration +50%"))
        itempool.append(world.create_item("Class Support Magic - Zola - Support Magic LV 4"))
        itempool.append(world.create_item("Class Support Magic - Zola - Support Magic LV 5"))
        itempool.append(world.create_item("Class Support Magic - Zola - Magic Essence"))
        itempool.append(world.create_item("Class Support Magic - Zola - Support Magic LV 6"))
        itempool.append(world.create_item("Class Support Magic - Zola - Double-Cast"))
        itempool.append(world.create_item("Class Barrier Magic - Shu - Barrier Magic LV 1"))
        itempool.append(world.create_item("Class Barrier Magic - Shu - Field Barrier 1"))
        itempool.append(world.create_item("Class Barrier Magic - Shu - Barrier Magic LV 2"))
        itempool.append(world.create_item("Class Barrier Magic - Shu - Magic Fence"))
        itempool.append(world.create_item("Class Barrier Magic - Shu - Barrier Magic LV 3"))
        itempool.append(world.create_item("Class Barrier Magic - Shu - Barrier Magic LV 4"))
        itempool.append(world.create_item("Class Barrier Magic - Shu - Field Barrier 2"))
        itempool.append(world.create_item("Class Barrier Magic - Shu - Distress Barrier"))
        itempool.append(world.create_item("Class Barrier Magic - Shu - Barrier Magic LV 5"))
        itempool.append(world.create_item("Class Barrier Magic - Shu - Barrier Magic LV 6"))
        itempool.append(world.create_item("Class Barrier Magic - Shu - Field Barrier 3"))
        itempool.append(world.create_item("Class Barrier Magic - Jiro - Barrier Magic LV 1"))
        itempool.append(world.create_item("Class Barrier Magic - Jiro - Field Barrier 1"))
        itempool.append(world.create_item("Class Barrier Magic - Jiro - Barrier Magic LV 2"))
        itempool.append(world.create_item("Class Barrier Magic - Jiro - Magic Fence"))
        itempool.append(world.create_item("Class Barrier Magic - Jiro - Barrier Magic LV 3"))
        itempool.append(world.create_item("Class Barrier Magic - Jiro - Barrier Magic LV 4"))
        itempool.append(world.create_item("Class Barrier Magic - Jiro - Field Barrier 2"))
        itempool.append(world.create_item("Class Barrier Magic - Jiro - Distress Barrier"))
        itempool.append(world.create_item("Class Barrier Magic - Jiro - Barrier Magic LV 5"))
        itempool.append(world.create_item("Class Barrier Magic - Jiro - Barrier Magic LV 6"))
        itempool.append(world.create_item("Class Barrier Magic - Jiro - Field Barrier 3"))
        itempool.append(world.create_item("Class Barrier Magic - Kluke - Barrier Magic LV 1"))
        itempool.append(world.create_item("Class Barrier Magic - Kluke - Field Barrier 1"))
        itempool.append(world.create_item("Class Barrier Magic - Kluke - Barrier Magic LV 2"))
        itempool.append(world.create_item("Class Barrier Magic - Kluke - Magic Fence"))
        itempool.append(world.create_item("Class Barrier Magic - Kluke - Barrier Magic LV 3"))
        itempool.append(world.create_item("Class Barrier Magic - Kluke - Barrier Magic LV 4"))
        itempool.append(world.create_item("Class Barrier Magic - Kluke - Field Barrier 2"))
        itempool.append(world.create_item("Class Barrier Magic - Kluke - Distress Barrier"))
        itempool.append(world.create_item("Class Barrier Magic - Kluke - Barrier Magic LV 5"))
        itempool.append(world.create_item("Class Barrier Magic - Kluke - Barrier Magic LV 6"))
        itempool.append(world.create_item("Class Barrier Magic - Kluke - Field Barrier 3"))
        itempool.append(world.create_item("Class Barrier Magic - Marumaro - Barrier Magic LV 1"))
        itempool.append(world.create_item("Class Barrier Magic - Marumaro - Field Barrier 1"))
        itempool.append(world.create_item("Class Barrier Magic - Marumaro - Barrier Magic LV 2"))
        itempool.append(world.create_item("Class Barrier Magic - Marumaro - Magic Fence"))
        itempool.append(world.create_item("Class Barrier Magic - Marumaro - Barrier Magic LV 3"))
        itempool.append(world.create_item("Class Barrier Magic - Marumaro - Barrier Magic LV 4"))
        itempool.append(world.create_item("Class Barrier Magic - Marumaro - Field Barrier 2"))
        itempool.append(world.create_item("Class Barrier Magic - Marumaro - Distress Barrier"))
        itempool.append(world.create_item("Class Barrier Magic - Marumaro - Barrier Magic LV 5"))
        itempool.append(world.create_item("Class Barrier Magic - Marumaro - Barrier Magic LV 6"))
        itempool.append(world.create_item("Class Barrier Magic - Marumaro - Field Barrier 3"))
        itempool.append(world.create_item("Class Barrier Magic - Zola - Barrier Magic LV 1"))
        itempool.append(world.create_item("Class Barrier Magic - Zola - Field Barrier 1"))
        itempool.append(world.create_item("Class Barrier Magic - Zola - Barrier Magic LV 2"))
        itempool.append(world.create_item("Class Barrier Magic - Zola - Magic Fence"))
        itempool.append(world.create_item("Class Barrier Magic - Zola - Barrier Magic LV 3"))
        itempool.append(world.create_item("Class Barrier Magic - Zola - Barrier Magic LV 4"))
        itempool.append(world.create_item("Class Barrier Magic - Zola - Field Barrier 2"))
        itempool.append(world.create_item("Class Barrier Magic - Zola - Distress Barrier"))
        itempool.append(world.create_item("Class Barrier Magic - Zola - Barrier Magic LV 5"))
        itempool.append(world.create_item("Class Barrier Magic - Zola - Barrier Magic LV 6"))
        itempool.append(world.create_item("Class Barrier Magic - Zola - Field Barrier 3"))
        itempool.append(world.create_item("Class Sword Master - Shu - Magic Sword LV 1"))
        itempool.append(world.create_item("Class Sword Master - Shu - Mow Down 1"))
        itempool.append(world.create_item("Class Sword Master - Shu - Magic Sword LV 2"))
        itempool.append(world.create_item("Class Sword Master - Shu - Absorb HP"))
        itempool.append(world.create_item("Class Sword Master - Shu - Magic Sword LV 3"))
        itempool.append(world.create_item("Class Sword Master - Shu - Mow Down 2"))
        itempool.append(world.create_item("Class Sword Master - Shu - Magic Sword LV 4"))
        itempool.append(world.create_item("Class Sword Master - Shu - Boost Critical Damage"))
        itempool.append(world.create_item("Class Sword Master - Shu - Magic Sword LV 5"))
        itempool.append(world.create_item("Class Sword Master - Shu - Absorb MP"))
        itempool.append(world.create_item("Class Sword Master - Shu - Magic Sword LV 6"))
        itempool.append(world.create_item("Class Sword Master - Jiro - Magic Sword LV 1"))
        itempool.append(world.create_item("Class Sword Master - Jiro - Mow Down 1"))
        itempool.append(world.create_item("Class Sword Master - Jiro - Magic Sword LV 2"))
        itempool.append(world.create_item("Class Sword Master - Jiro - Absorb HP"))
        itempool.append(world.create_item("Class Sword Master - Jiro - Magic Sword LV 3"))
        itempool.append(world.create_item("Class Sword Master - Jiro - Mow Down 2"))
        itempool.append(world.create_item("Class Sword Master - Jiro - Magic Sword LV 4"))
        itempool.append(world.create_item("Class Sword Master - Jiro - Boost Critical Damage"))
        itempool.append(world.create_item("Class Sword Master - Jiro - Magic Sword LV 5"))
        itempool.append(world.create_item("Class Sword Master - Jiro - Absorb MP"))
        itempool.append(world.create_item("Class Sword Master - Jiro - Magic Sword LV 6"))
        itempool.append(world.create_item("Class Sword Master - Kluke - Magic Sword LV 1"))
        itempool.append(world.create_item("Class Sword Master - Kluke - Mow Down 1"))
        itempool.append(world.create_item("Class Sword Master - Kluke - Magic Sword LV 2"))
        itempool.append(world.create_item("Class Sword Master - Kluke - Absorb HP"))
        itempool.append(world.create_item("Class Sword Master - Kluke - Magic Sword LV 3"))
        itempool.append(world.create_item("Class Sword Master - Kluke - Mow Down 2"))
        itempool.append(world.create_item("Class Sword Master - Kluke - Magic Sword LV 4"))
        itempool.append(world.create_item("Class Sword Master - Kluke - Boost Critical Damage"))
        itempool.append(world.create_item("Class Sword Master - Kluke - Magic Sword LV 5"))
        itempool.append(world.create_item("Class Sword Master - Kluke - Absorb MP"))
        itempool.append(world.create_item("Class Sword Master - Kluke - Magic Sword LV 6"))
        itempool.append(world.create_item("Class Sword Master - Marumaro - Magic Sword LV 1"))
        itempool.append(world.create_item("Class Sword Master - Marumaro - Mow Down 1"))
        itempool.append(world.create_item("Class Sword Master - Marumaro - Magic Sword LV 2"))
        itempool.append(world.create_item("Class Sword Master - Marumaro - Absorb HP"))
        itempool.append(world.create_item("Class Sword Master - Marumaro - Magic Sword LV 3"))
        itempool.append(world.create_item("Class Sword Master - Marumaro - Mow Down 2"))
        itempool.append(world.create_item("Class Sword Master - Marumaro - Magic Sword LV 4"))
        itempool.append(world.create_item("Class Sword Master - Marumaro - Boost Critical Damage"))
        itempool.append(world.create_item("Class Sword Master - Marumaro - Magic Sword LV 5"))
        itempool.append(world.create_item("Class Sword Master - Marumaro - Absorb MP"))
        itempool.append(world.create_item("Class Sword Master - Marumaro - Magic Sword LV 6"))
        itempool.append(world.create_item("Class Sword Master - Zola - Magic Sword LV 1"))
        itempool.append(world.create_item("Class Sword Master - Zola - Mow Down 1"))
        itempool.append(world.create_item("Class Sword Master - Zola - Magic Sword LV 2"))
        itempool.append(world.create_item("Class Sword Master - Zola - Absorb HP"))
        itempool.append(world.create_item("Class Sword Master - Zola - Magic Sword LV 3"))
        itempool.append(world.create_item("Class Sword Master - Zola - Mow Down 2"))
        itempool.append(world.create_item("Class Sword Master - Zola - Magic Sword LV 4"))
        itempool.append(world.create_item("Class Sword Master - Zola - Boost Critical Damage"))
        itempool.append(world.create_item("Class Sword Master - Zola - Magic Sword LV 5"))
        itempool.append(world.create_item("Class Sword Master - Zola - Absorb MP"))
        itempool.append(world.create_item("Class Sword Master - Zola - Magic Sword LV 6"))
        itempool.append(world.create_item("Class Monk - Shu - Attract Aura"))
        itempool.append(world.create_item("Class Monk - Shu - Counterattack Boost"))
        itempool.append(world.create_item("Class Monk - Shu - Meditation"))
        itempool.append(world.create_item("Class Monk - Shu - Charged Attack"))
        itempool.append(world.create_item("Class Monk - Shu - Critical Hit Lift"))
        itempool.append(world.create_item("Class Monk - Shu - Battle Essence"))
        itempool.append(world.create_item("Class Monk - Shu - Repel Aura"))
        itempool.append(world.create_item("Class Monk - Shu - Attack Amp"))
        itempool.append(world.create_item("Class Monk - Shu - Less Is More"))
        itempool.append(world.create_item("Class Monk - Shu - Absolute Counterattack"))
        itempool.append(world.create_item("Class Monk - Jiro - Attract Aura"))
        itempool.append(world.create_item("Class Monk - Jiro - Counterattack Boost"))
        itempool.append(world.create_item("Class Monk - Jiro - Meditation"))
        itempool.append(world.create_item("Class Monk - Jiro - Charged Attack"))
        itempool.append(world.create_item("Class Monk - Jiro - Critical Hit Lift"))
        itempool.append(world.create_item("Class Monk - Jiro - Battle Essence"))
        itempool.append(world.create_item("Class Monk - Jiro - Repel Aura"))
        itempool.append(world.create_item("Class Monk - Jiro - Attack Amp"))
        itempool.append(world.create_item("Class Monk - Jiro - Less Is More"))
        itempool.append(world.create_item("Class Monk - Jiro - Absolute Counterattack"))
        itempool.append(world.create_item("Class Monk - Kluke - Attract Aura"))
        itempool.append(world.create_item("Class Monk - Kluke - Counterattack Boost"))
        itempool.append(world.create_item("Class Monk - Kluke - Meditation"))
        itempool.append(world.create_item("Class Monk - Kluke - Charged Attack"))
        itempool.append(world.create_item("Class Monk - Kluke - Critical Hit Lift"))
        itempool.append(world.create_item("Class Monk - Kluke - Battle Essence"))
        itempool.append(world.create_item("Class Monk - Kluke - Repel Aura"))
        itempool.append(world.create_item("Class Monk - Kluke - Attack Amp"))
        itempool.append(world.create_item("Class Monk - Kluke - Less Is More"))
        itempool.append(world.create_item("Class Monk - Kluke - Absolute Counterattack"))
        itempool.append(world.create_item("Class Monk - Marumaro - Attract Aura"))
        itempool.append(world.create_item("Class Monk - Marumaro - Counterattack Boost"))
        itempool.append(world.create_item("Class Monk - Marumaro - Meditation"))
        itempool.append(world.create_item("Class Monk - Marumaro - Charged Attack"))
        itempool.append(world.create_item("Class Monk - Marumaro - Critical Hit Lift"))
        itempool.append(world.create_item("Class Monk - Marumaro - Battle Essence"))
        itempool.append(world.create_item("Class Monk - Marumaro - Repel Aura"))
        itempool.append(world.create_item("Class Monk - Marumaro - Attack Amp"))
        itempool.append(world.create_item("Class Monk - Marumaro - Less Is More"))
        itempool.append(world.create_item("Class Monk - Marumaro - Absolute Counterattack"))
        itempool.append(world.create_item("Class Monk - Zola - Attract Aura"))
        itempool.append(world.create_item("Class Monk - Zola - Counterattack Boost"))
        itempool.append(world.create_item("Class Monk - Zola - Meditation"))
        itempool.append(world.create_item("Class Monk - Zola - Charged Attack"))
        itempool.append(world.create_item("Class Monk - Zola - Critical Hit Lift"))
        itempool.append(world.create_item("Class Monk - Zola - Battle Essence"))
        itempool.append(world.create_item("Class Monk - Zola - Repel Aura"))
        itempool.append(world.create_item("Class Monk - Zola - Attack Amp"))
        itempool.append(world.create_item("Class Monk - Zola - Less Is More"))
        itempool.append(world.create_item("Class Monk - Zola - Absolute Counterattack"))
        itempool.append(world.create_item("Class Guardian - Shu - Guard"))
        itempool.append(world.create_item("Class Guardian - Shu - Magic Defense Up"))
        itempool.append(world.create_item("Class Guardian - Shu - Boost Max HP +25%"))
        itempool.append(world.create_item("Class Guardian - Shu - Sentinel Shield"))
        itempool.append(world.create_item("Class Guardian - Shu - Caution"))
        itempool.append(world.create_item("Class Guardian - Shu - Charged Defense"))
        itempool.append(world.create_item("Class Guardian - Shu - Vigilance"))
        itempool.append(world.create_item("Class Guardian - Shu - Endure"))
        itempool.append(world.create_item("Class Guardian - Shu - Boost Max HP +50%"))
        itempool.append(world.create_item("Class Guardian - Shu - Total Guard"))
        itempool.append(world.create_item("Class Guardian - Shu - Berserker"))
        itempool.append(world.create_item("Class Guardian - Jiro - Guard"))
        itempool.append(world.create_item("Class Guardian - Jiro - Magic Defense Up"))
        itempool.append(world.create_item("Class Guardian - Jiro - Boost Max HP +25%"))
        itempool.append(world.create_item("Class Guardian - Jiro - Sentinel Shield"))
        itempool.append(world.create_item("Class Guardian - Jiro - Caution"))
        itempool.append(world.create_item("Class Guardian - Jiro - Charged Defense"))
        itempool.append(world.create_item("Class Guardian - Jiro - Vigilance"))
        itempool.append(world.create_item("Class Guardian - Jiro - Endure"))
        itempool.append(world.create_item("Class Guardian - Jiro - Boost Max HP +50%"))
        itempool.append(world.create_item("Class Guardian - Jiro - Total Guard"))
        itempool.append(world.create_item("Class Guardian - Jiro - Berserker"))
        itempool.append(world.create_item("Class Guardian - Kluke - Guard"))
        itempool.append(world.create_item("Class Guardian - Kluke - Magic Defense Up"))
        itempool.append(world.create_item("Class Guardian - Kluke - Boost Max HP +25%"))
        itempool.append(world.create_item("Class Guardian - Kluke - Sentinel Shield"))
        itempool.append(world.create_item("Class Guardian - Kluke - Caution"))
        itempool.append(world.create_item("Class Guardian - Kluke - Charged Defense"))
        itempool.append(world.create_item("Class Guardian - Kluke - Vigilance"))
        itempool.append(world.create_item("Class Guardian - Kluke - Endure"))
        itempool.append(world.create_item("Class Guardian - Kluke - Boost Max HP +50%"))
        itempool.append(world.create_item("Class Guardian - Kluke - Total Guard"))
        itempool.append(world.create_item("Class Guardian - Kluke - Berserker"))
        itempool.append(world.create_item("Class Guardian - Marumaro - Guard"))
        itempool.append(world.create_item("Class Guardian - Marumaro - Magic Defense Up"))
        itempool.append(world.create_item("Class Guardian - Marumaro - Boost Max HP +25%"))
        itempool.append(world.create_item("Class Guardian - Marumaro - Sentinel Shield"))
        itempool.append(world.create_item("Class Guardian - Marumaro - Caution"))
        itempool.append(world.create_item("Class Guardian - Marumaro - Charged Defense"))
        itempool.append(world.create_item("Class Guardian - Marumaro - Vigilance"))
        itempool.append(world.create_item("Class Guardian - Marumaro - Endure"))
        itempool.append(world.create_item("Class Guardian - Marumaro - Boost Max HP +50%"))
        itempool.append(world.create_item("Class Guardian - Marumaro - Total Guard"))
        itempool.append(world.create_item("Class Guardian - Marumaro - Berserker"))
        itempool.append(world.create_item("Class Guardian - Zola - Guard"))
        itempool.append(world.create_item("Class Guardian - Zola - Magic Defense Up"))
        itempool.append(world.create_item("Class Guardian - Zola - Boost Max HP +25%"))
        itempool.append(world.create_item("Class Guardian - Zola - Sentinel Shield"))
        itempool.append(world.create_item("Class Guardian - Zola - Caution"))
        itempool.append(world.create_item("Class Guardian - Zola - Charged Defense"))
        itempool.append(world.create_item("Class Guardian - Zola - Vigilance"))
        itempool.append(world.create_item("Class Guardian - Zola - Endure"))
        itempool.append(world.create_item("Class Guardian - Zola - Boost Max HP +50%"))
        itempool.append(world.create_item("Class Guardian - Zola - Total Guard"))
        itempool.append(world.create_item("Class Guardian - Zola - Berserker"))
        itempool.append(world.create_item("Class Assassin - Shu - Steal"))
        itempool.append(world.create_item("Class Assassin - Shu - Security"))
        itempool.append(world.create_item("Class Assassin - Shu - Stun Bomb"))
        itempool.append(world.create_item("Class Assassin - Shu - Negotiate"))
        itempool.append(world.create_item("Class Assassin - Shu - Ninja Swiftness"))
        itempool.append(world.create_item("Class Assassin - Shu - Stealth"))
        itempool.append(world.create_item("Class Assassin - Shu - Surprise"))
        itempool.append(world.create_item("Class Assassin - Shu - Loot"))
        itempool.append(world.create_item("Class Assassin - Shu - Long-Range Attack"))
        itempool.append(world.create_item("Class Assassin - Shu - Control"))
        itempool.append(world.create_item("Class Assassin - Shu - Treasure Hunt"))
        itempool.append(world.create_item("Class Assassin - Shu - Double Strike"))
        itempool.append(world.create_item("Class Assassin - Jiro - Steal"))
        itempool.append(world.create_item("Class Assassin - Jiro - Security"))
        itempool.append(world.create_item("Class Assassin - Jiro - Stun Bomb"))
        itempool.append(world.create_item("Class Assassin - Jiro - Negotiate"))
        itempool.append(world.create_item("Class Assassin - Jiro - Ninja Swiftness"))
        itempool.append(world.create_item("Class Assassin - Jiro - Stealth"))
        itempool.append(world.create_item("Class Assassin - Jiro - Surprise"))
        itempool.append(world.create_item("Class Assassin - Jiro - Loot"))
        itempool.append(world.create_item("Class Assassin - Jiro - Long-Range Attack"))
        itempool.append(world.create_item("Class Assassin - Jiro - Control"))
        itempool.append(world.create_item("Class Assassin - Jiro - Treasure Hunt"))
        itempool.append(world.create_item("Class Assassin - Jiro - Double Strike"))
        itempool.append(world.create_item("Class Assassin - Kluke - Steal"))
        itempool.append(world.create_item("Class Assassin - Kluke - Security"))
        itempool.append(world.create_item("Class Assassin - Kluke - Stun Bomb"))
        itempool.append(world.create_item("Class Assassin - Kluke - Negotiate"))
        itempool.append(world.create_item("Class Assassin - Kluke - Ninja Swiftness"))
        itempool.append(world.create_item("Class Assassin - Kluke - Stealth"))
        itempool.append(world.create_item("Class Assassin - Kluke - Surprise"))
        itempool.append(world.create_item("Class Assassin - Kluke - Loot"))
        itempool.append(world.create_item("Class Assassin - Kluke - Long-Range Attack"))
        itempool.append(world.create_item("Class Assassin - Kluke - Control"))
        itempool.append(world.create_item("Class Assassin - Kluke - Treasure Hunt"))
        itempool.append(world.create_item("Class Assassin - Kluke - Double Strike"))
        itempool.append(world.create_item("Class Assassin - Marumaro - Steal"))
        itempool.append(world.create_item("Class Assassin - Marumaro - Security"))
        itempool.append(world.create_item("Class Assassin - Marumaro - Stun Bomb"))
        itempool.append(world.create_item("Class Assassin - Marumaro - Negotiate"))
        itempool.append(world.create_item("Class Assassin - Marumaro - Ninja Swiftness"))
        itempool.append(world.create_item("Class Assassin - Marumaro - Stealth"))
        itempool.append(world.create_item("Class Assassin - Marumaro - Surprise"))
        itempool.append(world.create_item("Class Assassin - Marumaro - Loot"))
        itempool.append(world.create_item("Class Assassin - Marumaro - Long-Range Attack"))
        itempool.append(world.create_item("Class Assassin - Marumaro - Control"))
        itempool.append(world.create_item("Class Assassin - Marumaro - Treasure Hunt"))
        itempool.append(world.create_item("Class Assassin - Marumaro - Double Strike"))
        itempool.append(world.create_item("Class Assassin - Zola - Steal"))
        itempool.append(world.create_item("Class Assassin - Zola - Security"))
        itempool.append(world.create_item("Class Assassin - Zola - Stun Bomb"))
        itempool.append(world.create_item("Class Assassin - Zola - Negotiate"))
        itempool.append(world.create_item("Class Assassin - Zola - Ninja Swiftness"))
        itempool.append(world.create_item("Class Assassin - Zola - Stealth"))
        itempool.append(world.create_item("Class Assassin - Zola - Surprise"))
        itempool.append(world.create_item("Class Assassin - Zola - Loot"))
        itempool.append(world.create_item("Class Assassin - Zola - Long-Range Attack"))
        itempool.append(world.create_item("Class Assassin - Zola - Control"))
        itempool.append(world.create_item("Class Assassin - Zola - Treasure Hunt"))
        itempool.append(world.create_item("Class Assassin - Zola - Double Strike"))
        itempool.append(world.create_item("Class Generalist - Shu - Accessory +1"))
        itempool.append(world.create_item("Class Generalist - Shu - Skill +2"))
        itempool.append(world.create_item("Class Generalist - Shu - Skill +3"))
        itempool.append(world.create_item("Class Generalist - Shu - Skill +4"))
        itempool.append(world.create_item("Class Generalist - Shu - Accessory +2"))
        itempool.append(world.create_item("Class Generalist - Shu - Skill +5"))
        itempool.append(world.create_item("Class Generalist - Shu - Skill +6"))
        itempool.append(world.create_item("Class Generalist - Shu - Skill +7"))
        itempool.append(world.create_item("Class Generalist - Shu - Accessory +3"))
        itempool.append(world.create_item("Class Generalist - Shu - Skill +8"))
        itempool.append(world.create_item("Class Generalist - Jiro - Accessory +1"))
        itempool.append(world.create_item("Class Generalist - Jiro - Skill +2"))
        itempool.append(world.create_item("Class Generalist - Jiro - Skill +3"))
        itempool.append(world.create_item("Class Generalist - Jiro - Skill +4"))
        itempool.append(world.create_item("Class Generalist - Jiro - Accessory +2"))
        itempool.append(world.create_item("Class Generalist - Jiro - Skill +5"))
        itempool.append(world.create_item("Class Generalist - Jiro - Skill +6"))
        itempool.append(world.create_item("Class Generalist - Jiro - Skill +7"))
        itempool.append(world.create_item("Class Generalist - Jiro - Accessory +3"))
        itempool.append(world.create_item("Class Generalist - Jiro - Skill +8"))
        itempool.append(world.create_item("Class Generalist - Kluke - Accessory +1"))
        itempool.append(world.create_item("Class Generalist - Kluke - Skill +2"))
        itempool.append(world.create_item("Class Generalist - Kluke - Skill +3"))
        itempool.append(world.create_item("Class Generalist - Kluke - Skill +4"))
        itempool.append(world.create_item("Class Generalist - Kluke - Accessory +2"))
        itempool.append(world.create_item("Class Generalist - Kluke - Skill +5"))
        itempool.append(world.create_item("Class Generalist - Kluke - Skill +6"))
        itempool.append(world.create_item("Class Generalist - Kluke - Skill +7"))
        itempool.append(world.create_item("Class Generalist - Kluke - Accessory +3"))
        itempool.append(world.create_item("Class Generalist - Kluke - Skill +8"))
        itempool.append(world.create_item("Class Generalist - Marumaro - Accessory +1"))
        itempool.append(world.create_item("Class Generalist - Marumaro - Skill +2"))
        itempool.append(world.create_item("Class Generalist - Marumaro - Skill +3"))
        itempool.append(world.create_item("Class Generalist - Marumaro - Skill +4"))
        itempool.append(world.create_item("Class Generalist - Marumaro - Accessory +2"))
        itempool.append(world.create_item("Class Generalist - Marumaro - Skill +5"))
        itempool.append(world.create_item("Class Generalist - Marumaro - Skill +6"))
        itempool.append(world.create_item("Class Generalist - Marumaro - Skill +7"))
        itempool.append(world.create_item("Class Generalist - Marumaro - Accessory +3"))
        itempool.append(world.create_item("Class Generalist - Marumaro - Skill +8"))
        itempool.append(world.create_item("Class Generalist - Zola - Accessory +1"))
        itempool.append(world.create_item("Class Generalist - Zola - Skill +2"))
        itempool.append(world.create_item("Class Generalist - Zola - Skill +3"))
        itempool.append(world.create_item("Class Generalist - Zola - Skill +4"))
        itempool.append(world.create_item("Class Generalist - Zola - Accessory +2"))
        itempool.append(world.create_item("Class Generalist - Zola - Skill +5"))
        itempool.append(world.create_item("Class Generalist - Zola - Skill +6"))
        itempool.append(world.create_item("Class Generalist - Zola - Skill +7"))
        itempool.append(world.create_item("Class Generalist - Zola - Accessory +3"))
        itempool.append(world.create_item("Class Generalist - Zola - Skill +8"))

    number_of_items = len(itempool)
    number_of_unfilled_locations = len(world.multiworld.get_unfilled_locations(world.player))
    needed_number_of_filler_items = number_of_unfilled_locations - number_of_items
    itempool += [world.create_filler() for _ in range(needed_number_of_filler_items)]
    
    world.multiworld.itempool += itempool
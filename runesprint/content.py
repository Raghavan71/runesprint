"""Static content tables used by the quest generator.

Keeping data separate from logic makes it easy for a designer to add themes
or tweak tiers without touching generator code.
"""

MIN_DIFFICULTY = 1
MAX_DIFFICULTY = 5

# difficulty -> (tier name, reward)
TIERS = {
    1: ("Novice", "a handful of copper coins"),
    2: ("Apprentice", "a pouch of silver and a minor charm"),
    3: ("Adept", "an enchanted trinket and 250 gold"),
    4: ("Veteran", "a rare artifact and 800 gold"),
    5: ("Legendary", "a unique relic and a title worthy of song"),
}

THEME_CONTENT = {
    "adventure": {
        "places": ["the Whispering Canyon", "the Sunken Ridge", "Stormwatch Pass",
                   "the Emberleaf Jungle", "the Glass Dunes", "Skyfall Cliffs"],
        "goals": ["Recover the lost expedition map from {place}",
                  "Guide a stranded caravan safely through {place}",
                  "Chart an unexplored route across {place}",
                  "Retrieve a stolen compass hidden in {place}"],
        "foes": ["rival treasure hunters", "territorial wyverns",
                 "a pack of cliff-stalking wolves", "collapsing terrain"],
        "twists": ["the map turns out to be deliberately wrong",
                   "your guide is secretly working for the rivals",
                   "a sudden storm erases the trail"],
    },
    "mystery": {
        "places": ["the Hollow Manor", "Lantern Row", "the Clockmaker's Quarter",
                   "the Ashgrove Library", "Mirewater Docks", "the Velvet Theatre"],
        "goals": ["Uncover who vandalised the archives of {place}",
                  "Find the missing heir last seen near {place}",
                  "Decode the cipher left behind at {place}",
                  "Identify the forger operating out of {place}"],
        "foes": ["evasive witnesses", "a cunning false-trail setter",
                 "a silent watcher in the shadows", "tampered evidence"],
        "twists": ["the victim is not who everyone thinks",
                   "the culprit has been helping you all along",
                   "two clues directly contradict each other"],
    },
    "fantasy": {
        "places": ["the Moonlit Grove", "Dragonspine Peak", "the Crystal Warrens",
                   "Aerendell Keep", "the Fae Crossing", "the Ironroot Forest"],
        "goals": ["Seal the rift that has opened inside {place}",
                  "Escort an ancient spirit to the heart of {place}",
                  "Reclaim the shattered rune-stone from {place}",
                  "Break the curse withering the lands around {place}"],
        "foes": ["feral sprites", "a stone-skinned guardian",
                 "a hedge-witch with a grudge", "restless forest spirits"],
        "twists": ["the curse is actually a protective ward",
                   "the spirit asks for a terrible bargain",
                   "the rune-stone is split across three owners"],
    },
    "horror": {
        "places": ["the Bellfall Asylum", "Gravemoor Chapel", "the Sallow Cellars",
                   "Duskwood Hamlet", "the Drowned Cathedral", "Crowhaven Farm"],
        "goals": ["Survive a night inside {place} and recover the missing journal",
                  "Lay the restless dead of {place} to rest",
                  "Rescue the villager trapped beneath {place}",
                  "Silence the whispering that echoes from {place}"],
        "foes": ["flickering apparitions", "something that mimics voices",
                 "ravenous ghouls", "walls that shift when unobserved"],
        "twists": ["the rescued villager is the source of the haunting",
                   "the lights only stay on while someone is singing",
                   "the journal is written in your own handwriting"],
    },
    "sci-fi": {
        "places": ["Station Helix-9", "the Ceres Relay", "the Nebula Docks",
                   "Outpost Kepler", "the derelict freighter Marrow", "Orbital Garden 4"],
        "goals": ["Restore power to the dead reactor on {place}",
                  "Recover the black-box data from {place}",
                  "Shut down the rogue maintenance AI aboard {place}",
                  "Smuggle a stranded crew out of {place}"],
        "foes": ["malfunctioning security drones", "a cutthroat salvage crew",
                 "hull breaches venting atmosphere", "an AI that locks every door"],
        "twists": ["the distress signal was recorded decades ago",
                   "the rogue AI is protecting the crew from something worse",
                   "the station's logs have been rewritten"],
    },   
    "pirate": {
        "places": ["Skullcap Cove", "the Kraken's Reef", "Port Marrow",
                   "Blackwater Bay", "the Drowned Galleon", "Cutlass Island"],
        "goals": ["Steal the captain's logbook from the fortress at {place}",
                  "Dig up the buried chest marked on the map at {place}",
                  "Free the imprisoned navigator held at {place}",
                  "Win back the stolen flagship anchored at {place}"],
        "foes": ["a navy patrol", "mutinous deckhands",
                 "a ghost-ship crew", "rival smugglers"],
        "twists": ["the treasure map is a forgery",
                   "your first mate sold your route to the navy",
                   "the chest is cursed to sink any ship that carries it"],
    },
}

TITLE_PREFIXES = ["Echoes of", "The Trial of", "Shadows over", "The Call of",
                  "Secrets of", "The Reckoning at", "Whispers from"]

# NOTE: uses renpy
# --- 1. GAME STATE VARIABLES ---
default has_key = False
default rug_moved = False
default door_unlocked = False
default status_text = "The hallway smells like damp rot. A heavy oak door blocks the exit."

# --- 2. THE ROOM SCREEN (Hotspots & HUD) ---
screen hallway_screen():
    # Show open or closed door background depending on state
    if door_unlocked:
        add "hallway_open.png"
    else:
        add "hallway.png"

    # HOTSPOT 1: The Rug (Clickable coordinates: x, y, width, height)
    button:
        xpos 350 ypos 520 xsize 260 ysize 110
        action Call("inspect_rug")

    # HOTSPOT 2: The Locked Door
    button:
        xpos 540 ypos 160 xsize 200 ysize 340
        action Call("inspect_door")

    # Simple bottom status bar for creepy inner monologue
    frame:
        xalign 0.5 ypos 630 xsize 900 ysize 70
        background "#000000cc"
        text "[status_text]" size 22 color "#d8d8d8" xalign 0.5 yalign 0.5

    # Simple top-right inventory box
    if has_key:
        frame:
            xpos 1120 ypos 20 xsize 140 ysize 70
            background "#1a1a1acc"
            text "Rusty Key" size 18 color "#c9a86a" xalign 0.5 yalign 0.5

# --- 3. INTERACTION LOGIC ---
label start:
    # Enter the interactive room loop
    call screen hallway_screen
    return

label inspect_rug:
    if not rug_moved:
        $ rug_moved = True
        $ has_key = True
        play sound "audio/creak.ogg"
        $ status_text = "You kick aside the mouldy rug. A cold iron key lies underneath."
    else:
        $ status_text = "Just stained floorboards."
    jump hallway_screen

label inspect_door:
    if not has_key:
        play sound "audio/creak.ogg"
        $ status_text = "Locked tight. The keyhole is crusted with dried rust."
        jump hallway_screen

    elif has_key and not door_unlocked:
        $ door_unlocked = True
        play sound "audio/creak.ogg"
        $ status_text = "The key turns with a sickening snap. The door creaks open..."
        jump hallway_screen

    else:
        # Door is open -> trigger jump scare and end scene
        jump door_scare

label door_scare:
    play sound "audio/sting.ogg"
    show scare_face.png at truecenter
    with vpunch  # Built-in screen shake!
    pause 0.6
    hide scare_face.png
    "Something lunged from the dark."
    return

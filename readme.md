A backpack for your Ren'Py game: a grid of slots the player can open, look through and rearrange, with items of different sizes. Made with Ren'Py 8.2.

![The bag open, with an item's details beside it](screenshot.png)

## installation:

* Drop the `game/inventory/` folder into your own game/ folder.
* That's the whole thing: the code, the images and the sounds all live in there.

A bag icon shows up in the top right as soon as the game starts. No setup call needed.

Heads up: it takes the name `inventory`, so your game can't have its own variable called `inventory`.

First tell it what items exist. Once, anywhere, in an `init python:` block:

    init python:
        inventory.define_item("powerbank", "A powerbank", "A powerful powerbank that can charge my phone quite a few times.")

Then you can add items to your inventory with:

    $ inventory.bag.add("powerbank")

It should respect history.
Then, you can easily check if an item is available:

    if inventory.bag.has("cookie"):
        e "It would appear you have one or more cookies in your inventory."
    else:
        e "It would appear you have NO cookies in your inventory."

And remove an item:

    $ inventory.bag.remove("rock")

If you don't want the bag on screen yet (e.g. before the character actually has a bag, or during a cutscene), hide it and bring it back whenever:

    $ inventory.bag.enabled = False
    $ inventory.bag.enabled = True

That's it. The `game/script.rpy` that comes with this is a small demo that does all of the above.

## Features:

- A diablo-inspired inventory system
- Supports items of various sizes
- Supports detailed item info
- Adding/removing items respecting game state/history (saves and rollback)
- Checking availability of items/Dynamic menu options based on items
- Sounds!
- A "New" marker and a counter on the bag for items the player hasn't looked at yet

## Available functions

**inventory.define_item(id,name,description(,details="Something",sound="file.ogg",size=(2,1)))**

    Declares an item. The images should be located at game/inventory/images/items_big/id.png and game/inventory/images/items_small/id.png. By default the grid is 64 by 64 pixels. That tells you how big the small images should be. The game will detect the size of your inventory object by this image (128 by 64 pixels is two slots wide and one high), unless you pass size yourself.
    If you define a sound like "banana.ogg", the game will expect game/inventory/audio/banana.ogg to exist. It plays when the player puts the item down. Without one, the item gets the bag's normal drop sound.
    details is the extra text you see when examining the item.
    If your game is translated, wrap the texts in _() like any other Ren'Py text.

**inventory.bag.add(id(,notify=False))**

    Adds an item to inventory. With notify=True the player gets a notification and the item is marked as new.
    Returns False if the bag is full, so you can do something about it.

**inventory.bag.remove(id(,notify=True))**

    Removes an item from your inventory. Returns False if there wasn't one.

**inventory.bag.has(id)**

    Returns true if found, false if not. Can be used for conditional dialogue, or for conditional menu items.

**inventory.bag.count(id)**

    How many of them you're carrying.

**inventory.bag.clear()**

    Empties the bag.

**inventory.bag.open()**, **inventory.bag.close()**, **inventory.bag.toggle()**

    Opens and closes the bag for the player.

**inventory.bag.enabled = True/False**

    Shows or hides the backpack toggle icon (e.g. during cutscenes, or before the character has a bag).

If you use conditional menu items and want the unavailable ones shown greyed out instead of hidden, that's Ren'Py's own setting: `define config.menu_include_disabled = True`.

## Settings

You can change these with a `define` in your own script:

    define inventory.width = 6
    define inventory.height = 4

**inventory.width**, **inventory.height**

    The bag's size in slots. 5 by 8 by default.

**inventory.slot_size**

    A slot's size in pixels, 64 by default. The slot pictures are scaled to it, item pictures aren't.

**inventory.icon_path**, **inventory.image_path**

    Where the small and big item pictures are found, with {id} where the item's id goes.

**inventory.image_dir**, **inventory.audio_dir**

    The folders with the bag's own pictures and the sounds.

**inventory.open_sound**, **inventory.close_sound**, **inventory.grab_sound**, **inventory.drop_sound**

    The bag's sounds: a file in the audio folder, or a full path.

**inventory.added_message**, **inventory.removed_message**, **inventory.full_message**

    The notification texts, with [item] where the item's name goes.

**inventory.stack_notifications**

    Ren'Py normally shows one notification at a time. Set this to True if you want them stacked (three cookies, three notifications). That changes notifications for your whole game, which is why it's off by default.
    If you never want it, you can delete multi_notify.rpy, LICENSE-multi-notify.txt and images/notify.png from game/inventory/.

Colours and positions are in the styles at the bottom of `game/inventory/inventory_screens.rpy`. It's laid out for a 1920x1080 game.

## Uses

* A modified version of https://github.com/RenpyRemix/multi-notify (MIT, see `game/inventory/LICENSE-multi-notify.txt`)
* Some assets from my visual novel End of the Line for demo purposes

## Credits and license

The code is mine too, and it's under the MIT license (see `LICENSE`, or `game/inventory/LICENSE.txt`): do what you like with it, just keep the license file with it. The art and the sounds have their own terms:

The art (the bag, the slots and all the item pictures in `game/inventory/images/`) was drawn by me, Cachecat (https://github.com/avokicchi).

You can use it in your own games, commercial ones too, and change it, as long as you credit me: it's under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Something like "Inventory art by Cachecat" in your credits is plenty. The demo's bedroom (`game/images/backgrounds/bedroom.jpg`) is under the same license, and was generated with PixelLab.

The sounds in `game/inventory/audio/` are from freesound.org, converted to .ogg:

* bag_open.ogg: ["OpenBag.wav"](https://freesound.org/people/TriqyStudio/sounds/467604/) by TriqyStudio, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). If you keep this sound in your game, you have to credit TriqyStudio too.
* bag_close.ogg: ["Inventory Close"](https://freesound.org/people/Fission9/sounds/568991/) by Fission9, CC0
* item_grab.ogg: ["Generic Game Pick Up"](https://freesound.org/people/IENBA/sounds/831642/) by IENBA, CC0
* item_drop.ogg: ["Item Dropped Onto Wooden Table"](https://freesound.org/people/DustyWind/sounds/700987/) by DustyWind, CC0

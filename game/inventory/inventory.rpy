## Grid inventory for Ren'Py: the items, the bag, and where each item sits in it.
## The screens are in inventory_screens.rpy; README.md says how to use it.
##
## Everything here lives in the "inventory" store, so from a game it's
## inventory.define_item(...), inventory.bag.add(...) and so on.

init -10 python in inventory:

    from store import NoRollback

    ## ---- Settings ---------------------------------------------------------
    ## Change any of these from your own game with a define, for example:
    ##     define inventory.slot_size = 48

    # The size of the default bag, in slots, and of one slot, in pixels.
    width = 5
    height = 8
    slot_size = 64

    # Where an item's pictures are found: {id} is the item's id. The icon is
    # what sits in the grid, the image is the large picture.
    icon_path = "inventory/images/items_small/{id}.png"
    image_path = "inventory/images/items_big/{id}.png"

    # The folders of the bag's own pictures and of the sounds.
    image_dir = "inventory/images/"
    audio_dir = "inventory/audio/"

    # Sounds: a file name in audio_dir, or a full path (anything with a "/").
    # None is silence.
    open_sound = "bag_open.ogg"
    close_sound = "bag_close.ogg"
    grab_sound = "item_grab.ogg"
    drop_sound = "item_drop.ogg"

    # Notifications: [item] is the item's name.
    added_message = _("{color=#ffc83a}[item]{/color} added to my bag.")
    removed_message = _("{color=#ffc83a}[item]{/color} removed from my bag.")
    full_message = _("{color=#ffc83a}[item]{/color} doesn't fit in my bag: there's no room.")

    # True to show notifications stacked, several at once (multi_notify.rpy),
    # in place of Ren'Py's own one-at-a-time notify screen. This changes
    # every renpy.notify() in the game, so it's off unless asked for.
    stack_notifications = False


    ## ---- Items ------------------------------------------------------------

    # Every kind of item the game knows, by id. Filled by define_item().
    items = {}

    class Item(NoRollback):
        """One kind of item. Made once, at init time, and never saved: a bag
        only remembers ids."""

        def __init__(self, id, name, description, details="", size=None, sound=None, icon=None, image=None):
            self.id = id
            self.name = name
            self.description = description
            self.details = details
            self.sound = sound
            self._size = size
            self._icon = icon
            self._image = image

        @property
        def icon(self):
            return self._icon or icon_path.format(id=self.id)

        @property
        def image(self):
            return self._image or image_path.format(id=self.id)

        @property
        def size(self):
            # (width, height) in slots. Unless given, it's worked out from
            # the icon, the first time it's needed.
            if self._size is None:
                w, h = renpy.image_size(self.icon)
                self._size = (max(1, int(round(w / float(slot_size)))), max(1, int(round(h / float(slot_size)))))
            return self._size

    def define_item(id, name, description, details="", size=None, sound=None, icon=None, image=None):
        """Declares a kind of item. Call it at init time (init python:).

        `name`, `description`, `details`
            Text shown to the player. Wrap them in _() to make them
            translatable.
        `size`
            (width, height) in slots. Left out, it's the icon's size
            divided by inventory.slot_size.
        `sound`
            Played when the item is put down in the bag.
        `icon`, `image`
            The small and large pictures, if they aren't at
            inventory.icon_path and inventory.image_path.
        """
        items[id] = Item(id, name, description, details, size, sound, icon, image)
        return items[id]

    def ui_image(name):
        return image_dir + name

    def sound_path(name):
        return name if "/" in name else audio_dir + name

    def play(name):
        if name:
            renpy.play(sound_path(name), channel="sound")

    def tell(message, item):
        renpy.notify(renpy.translate_string(message).replace("[item]", renpy.translate_string(item.name)))


    ## ---- The bag ----------------------------------------------------------

    class Entry(object):
        """An item sitting in a bag: which item, and its top left slot."""

        def __init__(self, id, x, y, unseen=False):
            self.id = id
            self.x = x
            self.y = y
            self.unseen = unseen

        @property
        def item(self):
            return items[self.id]

        def covers(self, x, y):
            w, h = self.item.size
            return self.x <= x < self.x + w and self.y <= y < self.y + h

    class Inventory(object):
        """A grid of slots holding items of different sizes."""

        def __init__(self, width, height, enabled=True):
            self.width = width
            self.height = height
            self.enabled = enabled      # False hides the bag and its button
            self.is_open = False
            self.entries = []
            self.selected = None        # the Entry the player has picked up

        # -- What's in it --

        def find(self, id):
            """The first Entry of this item, or None."""
            for e in self.entries:
                if e.id == id:
                    return e
            return None

        def has(self, id):
            return self.find(id) is not None

        def count(self, id):
            return len([e for e in self.entries if e.id == id])

        def at(self, x, y):
            """The Entry covering a slot, or None."""
            for e in self.entries:
                if e.covers(x, y):
                    return e
            return None

        @property
        def unseen_count(self):
            return len([e for e in self.entries if e.unseen])

        def fits(self, id, x, y, ignore=None):
            """Whether this item could sit with its top left at (x, y).
            `ignore` is an Entry to leave out, for moving an item across
            its own slots."""
            w, h = items[id].size
            if x < 0 or y < 0 or x + w > self.width or y + h > self.height:
                return False
            for e in self.entries:
                if e is ignore:
                    continue
                ew, eh = e.item.size
                if x < e.x + ew and e.x < x + w and y < e.y + eh and e.y < y + h:
                    return False
            return True

        def find_free(self, id):
            """The first (x, y) where this item fits, or None."""
            for y in range(self.height):
                for x in range(self.width):
                    if self.fits(id, x, y):
                        return (x, y)
            return None

        # -- Changing it --

        def add(self, id, notify=False):
            """Puts an item in the first free place. Returns False, adding
            nothing, if there's no room. With `notify` the player is told
            and the item is marked as new."""
            item = items[id]
            spot = self.find_free(id)
            if spot is None:
                if notify:
                    tell(full_message, item)
                return False
            self.entries.append(Entry(id, spot[0], spot[1], unseen=notify))
            if notify:
                tell(added_message, item)
            return True

        def remove(self, id, notify=True):
            """Takes one of this item out. Returns False if there wasn't one."""
            e = self.find(id)
            if e is None:
                return False
            self.entries.remove(e)
            if self.selected is e:
                self.selected = None
            if notify:
                tell(removed_message, e.item)
            return True

        def move(self, entry, x, y):
            """Moves an item so its top left is at (x, y), if it fits there."""
            if not self.fits(entry.id, x, y, ignore=entry):
                return False
            entry.x = x
            entry.y = y
            if self.selected is entry:
                self.selected = None
            play(entry.item.sound or drop_sound)
            return True

        def clear(self):
            self.entries = []
            self.selected = None

        # -- What the screens call --

        def click(self, x, y):
            """A click on a slot: picks up the item there, or puts the one
            being held down with its top left in that slot."""
            e = self.at(x, y)
            held = self.selected
            if held is None:
                if e is not None:
                    self.select(e)
            elif e is held and (x, y) == (held.x, held.y):
                self.selected = None
            elif e is not None and e is not held:
                self.select(e)
            else:
                self.move(held, x, y)

        def select(self, entry):
            self.selected = entry
            entry.unseen = False
            play(grab_sound)

        def deselect(self):
            self.selected = None

        def open(self):
            if not self.is_open:
                self.is_open = True
                play(open_sound)

        def close(self):
            if self.is_open:
                self.is_open = False
                self.selected = None
                play(close_sound)

        def toggle(self):
            if self.is_open:
                self.close()
            else:
                self.open()


## The bag the screens show. It's saved, loaded and rolled back with the game.
default inventory.bag = inventory.Inventory(inventory.width, inventory.height)

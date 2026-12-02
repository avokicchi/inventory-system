# A demonstration of the inventory in game/inventory/. Nothing in this file is
# part of the library: it shows how a game uses it.

define e = Character("Chip")
image scene_bedroom = "images/backgrounds/bedroom.jpg"

# Several notifications at once, where Ren'Py shows one at a time.
define inventory.stack_notifications = True

init python:
    gui.choice_button_text_idle_color = '#ffffff'
    gui.choice_button_text_hover_color = "#ffffff"
    gui.choice_button_text_insensitive_color = '#000000'

    # Every item the game has, declared once. Its size in slots comes from
    # its icon, inventory/images/items_small/<id>.png.
    inventory.define_item("rock", _("A stone"), _("A stone, from the river of my hometown."),
        details=_("But I figured I should bring something from home along."))
    inventory.define_item("sandwich", _("A sandwich"), _("A delicious sandwich, packed with all kinds of condiments."),
        details=_("It's got tomato, cheese, lettuce, ham, and honey-mustard mayo."))
    inventory.define_item("powerbank", _("A powerbank"), _("A powerful powerbank that can charge my phone quite a few times."))
    inventory.define_item("waterbottle", _("A waterbottle"), _("A waterbottle with delicious fresh water."),
        details=_("It's got no electrolytes, but it's got what plants crave."))
    inventory.define_item("toothbrush", _("A toothbrush and toothpaste"), _("A toothbrush and a tube of toothpaste. Gotta stay fresh."))
    inventory.define_item("phone", _("My phone"), _("My trusty phone. My whole life is in this thing."),
        details=_("I know, I usually keep it in my paws. What if I miss a notification, or the latest news?"))
    inventory.define_item("medicine", _("A few bottles of painkillers and sleeping pills"), _("A few bottles of painkillers and sleeping pills."),
        details=_("Advil, Tylenol, and other junk I grabbed off my desk before leaving."))
    inventory.define_item("wallet", _("My wallet"), _("My wallet, with some cash and stuff."))
    inventory.define_item("keychain", _("My keychain"), _("My keychain, with a few keys."),
        details=_("It has a bunch of useless keys for drawers and cabinets in my room at home. I brought it to attach my new apartment key to it when I get home, of course."))
    inventory.define_item("clothespile", _("A pile of clothing"), _("A bunch of clothes. I should have brought more."),
        details=_("Colorful stuff, right? I love it."))
    inventory.define_item("cookie", _("A cookie"), _("A chocolate chip cookie, baked to perfection by my mom."),
        details=_("These are my favourite. I feel bad about eating them, because then I'll have one less!"))


label start:

    # What the player sets out with, added without a word.
    python:
        for i in ("rock", "sandwich", "sandwich", "powerbank", "powerbank", "waterbottle", "waterbottle",
                "toothbrush", "phone", "medicine", "wallet", "keychain", "clothespile"):
            inventory.bag.add(i)

    scene scene_bedroom

    e "This is the inventory demo."

    if inventory.bag.has("cookie"):
        e "It would appear you have one or more cookies in your inventory."
    else:
        e "It would appear you have NO cookies in your inventory."

    e "With that in mind, let's show a menu with conditional items."

    call give_away

    # With notify, the player is told and the item is marked as new.
    $ inventory.bag.add("cookie", notify=True)
    $ inventory.bag.add("cookie", notify=True)
    $ inventory.bag.add("cookie", notify=True)

    e "Cookies have been added to your inventory."

    if inventory.bag.has("cookie"):
        e "It would appear you have [inventory.bag.count('cookie')] cookies in your inventory."
    else:
        e "It would appear you have NO cookies in your inventory."

    e "With that in mind, let's show the menu with conditional items, AGAIN, see if it is different now."

    call give_away

    e "There's not much to see here. So long and thanks for all the fish!"

    return


label give_away:

    menu:

        "What will you give away?"

        "Your precious stone" if inventory.bag.has("rock"):
            $ inventory.bag.remove("rock")
            "Looks like you have a stone. I removed it from your inventory."

        "A sandwich" if inventory.bag.has("sandwich"):
            $ inventory.bag.remove("sandwich")
            "Looks like you have the sandwich. I removed it from your inventory."

        "A powerbank" if inventory.bag.has("powerbank"):
            $ inventory.bag.remove("powerbank")
            "Looks like you have a powerbank. I removed it from your inventory."

        "A cookie" if inventory.bag.has("cookie"):
            $ inventory.bag.remove("cookie")
            "Looks like you have a cookie. I removed it from your inventory."

    return

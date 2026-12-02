## The bag's screens: the button that opens it, the grid with the selected
## item's panel, and the full-screen view of one item. The styles are at the
## bottom. The first two are overlay screens, always there during the game;
## inventory.bag.enabled = False hides them.

init python:
    config.overlay_screens.append("inventory_button")
    config.overlay_screens.append("inventory_bag")


## ---- Transforms -----------------------------------------------------------

transform inventory_item_selected:
    matrixcolor BrightnessMatrix(0.7)

transform inventory_new_tag:
    rotate 15

transform inventory_bag_appear:
    on appear:
        alpha 1.0 yoffset 0
    on show:
        alpha 0.0 yoffset 50
        parallel:
            ease 0.5 alpha 1.0
        parallel:
            easein_back 0.5 yoffset 0
    on hide:
        parallel:
            ease 0.5 alpha 0.0
        parallel:
            easeout_back 0.5 yoffset 50

transform inventory_examine_appear:
    on show:
        alpha 0.0
        ease 0.5 alpha 1.0
    on hide:
        ease 0.5 alpha 0.0


## ---- The bag button -------------------------------------------------------

screen inventory_button(inv=None):

    zorder 26

    $ inv = inv or inventory.bag

    if inv.enabled:

        fixed:
            style "inventory_button_area"

            imagebutton:
                idle inventory.ui_image("bag_open.png" if inv.is_open else "bag.png")
                action Function(inv.toggle)
                xysize (200, 200)

            if inv.unseen_count:
                add inventory.ui_image("notification.png") zoom 0.2 xoffset 50 yoffset 210
                text str(inv.unseen_count) style "inventory_badge_text"


## ---- The grid and the selected item's panel -------------------------------

screen inventory_bag(inv=None):

    zorder 25

    $ inv = inv or inventory.bag
    $ size = inventory.slot_size

    showif inv.enabled and inv.is_open:

        fixed:
            at inventory_bag_appear
            style "inventory_bag"
            xysize (size * inv.width, size * inv.height)

            add inventory.ui_image("bag_cutaway_framed.png") pos (-235, -136)

            for y in range(inv.height):
                for x in range(inv.width):
                    add inventory.ui_image("slot_filled.png" if inv.at(x, y) else "slot.png"):
                        pos (x * size, y * size)
                        xysize (size, size)

            for entry in inv.entries:
                if entry is inv.selected:
                    add entry.item.icon at inventory_item_selected pos (entry.x * size, entry.y * size)
                else:
                    add entry.item.icon pos (entry.x * size, entry.y * size)
                if entry.unseen:
                    text _("New") style "inventory_new_text" at inventory_new_tag pos (entry.x * size, entry.y * size - 10)

            # Every slot takes its own clicks, so the game knows which part
            # of a large item was pressed.
            for y in range(inv.height):
                for x in range(inv.width):
                    button:
                        style "inventory_slot"
                        pos (x * size, y * size)
                        xysize (size, size)
                        action Function(inv.click, x, y)

    if inv.enabled and inv.is_open and inv.selected:

        $ item = inv.selected.item

        frame:
            style "inventory_panel"
            xoffset -(size * inv.width + 32)

            vbox:
                xfill True

                text _("Selected item:") style "inventory_panel_caption"
                add item.image xysize (386, 386)
                text "[item.name!t]" style "inventory_panel_name"
                frame:
                    background None
                    text "[item.description!t]" style "inventory_panel_text"
                hbox:
                    xalign 0.5
                    spacing 10
                    button:
                        style "inventory_panel_button"
                        background "#55f"
                        text _("Examine")
                        action Show("inventory_examine", item=item)
                    button:
                        style "inventory_panel_button"
                        background "#444"
                        text _("Close")
                        action Function(inv.deselect)


## ---- One item, full screen ------------------------------------------------

screen inventory_examine(item):

    zorder 50
    modal True

    frame:
        at inventory_examine_appear
        style "inventory_examine"

        viewport:
            draggable True
            mousewheel True

            hbox:
                add item.image
                vbox:
                    text "[item.description!t]" yoffset 20
                    if item.details:
                        text _("{b}Other details:{/b}") yoffset 50
                        text "[item.details!t]" yoffset 50

        button:
            align (0.97, 0.03)
            background "#55f"
            text _("Close")
            action Hide("inventory_examine")


## ---- Styles ---------------------------------------------------------------

style inventory_button_area:
    xalign 1.0
    xoffset -56
    xysize (200, 200)

style inventory_badge_text is text:
    xalign 0.5
    xoffset -24
    yoffset 222
    size 22
    color "#333"

style inventory_bag:
    xalign 1.0
    xoffset -32
    ypos 386

style inventory_slot is empty

style inventory_new_text is text:
    size 16
    color "#ffc83a"
    bold True
    outlines [(absolute(1), "#000", absolute(0), absolute(0))]

style inventory_panel is frame:
    xalign 1.0
    ypos 32
    xsize 386
    ypadding 20

style inventory_panel_caption is text:
    xalign 0.5
    size 20
    color "#888"

style inventory_panel_name is text:
    xalign 0.5
    size 22
    color "#ffc83a"

style inventory_panel_text is text:
    xalign 0.5
    size 20

style inventory_panel_button is button:
    yoffset 10

style inventory_examine is empty:
    background "#333"
    xfill True
    yfill True

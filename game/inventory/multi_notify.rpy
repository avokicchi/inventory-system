## Stacked notifications: several on screen at once, each fading by itself.
## Adapted from https://github.com/RenpyRemix/multi-notify (MIT licence, see
## LICENSE-multi-notify.txt), with its names prefixed.
##
## Optional. It only takes over renpy.notify() when the game says
##     define inventory.stack_notifications = True
## and the inventory works without this file.

# The messages on screen, as (text, time added)
default multi_notify_messages = []

# How long the whole of multi_notify_appear takes
define multi_notify_duration = 4.0

init python:

    import time

    def multi_notify_add(msg=None):

        if not msg:
            return

        global multi_notify_messages

        add_time = time.time()

        # Just in case multiple notifications are added really really
        # fast, this gives them minorly different time values so they
        # do not steal displayables meant for other notifications
        if multi_notify_messages and multi_notify_messages[-1][1] >= add_time:
            add_time = multi_notify_messages[-1][1] + 0.01

        # Those that have faded are dropped, so the list (which is saved) stays short
        multi_notify_messages = [k for k in multi_notify_messages if k[1] > add_time - multi_notify_duration] + [(msg, add_time)]

        renpy.show_screen("multi_notify_container")
        renpy.restart_interaction()

    def multi_notify_finish(trans, st, at):

        max_start = time.time() - multi_notify_duration

        if not [k for k in multi_notify_messages if k[1] > max_start]:

            # If the notification list is now empty, hide the screen
            renpy.hide_screen("multi_notify_container")
            renpy.restart_interaction()

        return None

# After every define, so a game's own file can set the switch
init 100 python:
    if inventory.stack_notifications:
        config.notify = multi_notify_add


style multi_notify_item_frame:
    background Frame("inventory/images/notify.png", 10, 10)
    padding (16, 8, 32, 8)
    minimum (20, 20)

style multi_notify_item_text:
    xsize None
    align (0.5, 0.5)
    color "#FFF"
    size 20


transform multi_notify_appear():
    alpha 0.5
    ease 0.4 alpha 1.0
    pause 3.2
    ease 0.4 alpha 0.0
    function multi_notify_finish


screen multi_notify_item(msg):

    style_prefix "multi_notify_item"

    frame:
        at multi_notify_appear
        text msg


screen multi_notify_container():

    fixed:

        pos (5, 50)

        vbox:

            xmaximum 350
            spacing 5

            # We index on the time the notification was added as that
            # is unique. Using index helps manage the ATL nicely
            for msg_info index msg_info[1] in multi_notify_messages:

                if msg_info[1] > time.time() - multi_notify_duration:

                    use multi_notify_item(msg_info[0])

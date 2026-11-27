"""Ocimum: what the Applets, Desklets and Extensions pages say about a spice that
doesn't load, and what they ask an agent (TulsiOS ADR 0042).

Spices are written for Linux Mint. On TulsiOS most run, but one that needs a program
installed with apt or dnf can't: TulsiOS installs software the Nix way. So instead
of "report the issue to its developer", the page suggests letting an agent make it
work the TulsiOS way, and hands it the spice's name and purpose.
"""

import gettext


def _(text):
    return gettext.dgettext("cinnamon", text)


# (one, an one, many)
NOUNS = {
    "applet": (_("applet"), _("an applet"), _("applets")),
    "desklet": (_("desklet"), _("a desklet"), _("desklets")),
    "extension": (_("extension"), _("an extension"), _("extensions")),
}


def _nouns(kind):
    return NOUNS.get(kind, (kind, kind, kind + "s"))


def row_tooltip(kind, name):
    """The error icon's tooltip on the spice's row."""
    return _("%(name)s didn't load. It may be made for Linux Mint and need software "
             "installed with apt or dnf, which TulsiOS doesn't use. See the note above "
             "the list.") % {"name": name}


def infobar_text(kind, names):
    """The note above the list, for the spices that didn't load."""
    one, a_one, many = _nouns(kind)
    listed = ", ".join(f"“{n}”" for n in names)
    if len(names) == 1:
        return _("%(listed)s didn't load. %(Many)s from Cinnamon Spices are made for Linux "
                 "Mint, and some need software installed with apt or dnf, which TulsiOS "
                 "doesn't use. An agent can make it work the TulsiOS way: install what it "
                 "needs with Nix, or write you %(a_one)s of your own that does the same.") % {
            "listed": listed, "Many": many.capitalize(), "a_one": a_one}
    return _("%(listed)s didn't load. %(Many)s from Cinnamon Spices are made for Linux "
             "Mint, and some need software installed with apt or dnf, which TulsiOS "
             "doesn't use. An agent can make them work the TulsiOS way: install what they "
             "need with Nix, or write you %(many)s of your own that do the same.") % {
        "listed": listed, "Many": many.capitalize(), "many": many}


def agent_request(kind, spices):
    """What the Assistant is asked: spices is [(name, uuid, description)]."""
    one, a_one, many = _nouns(kind)
    what = "\n".join(
        f"- “{name}” ({uuid}): {description.strip() or 'no description'}"
        for name, uuid, description in spices
    )
    folder = f"~/.local/share/cinnamon/{many}"
    if len(spices) == 1:
        head = f"This Cinnamon {one} from Cinnamon Spices doesn't load on my Ocimum Desktop (TulsiOS):"
        it, them, own = "it", "it", f"{a_one} of my own"
        does = "does"
    else:
        head = f"These Cinnamon {many} from Cinnamon Spices don't load on my Ocimum Desktop (TulsiOS):"
        it, them, own = "they", "them", f"{many} of my own"
        does = "do"
    return (
        f"{head}\n{what}\n\n"
        f"{'It is' if len(spices) == 1 else 'They are'} in {folder}. Spices are made for "
        f"Linux Mint and sometimes need programs installed with apt or dnf, which TulsiOS "
        f"doesn't have. Please find out why {it} {'fails' if len(spices) == 1 else 'fail'}, "
        f"and make {them} work the TulsiOS way: install any program needed declaratively "
        f"(the Software Center or `tulsi config`, not apt or dnf), or write me {own} in "
        f"{folder} that {does} the same. Tell me what you will change before you change it."
    )

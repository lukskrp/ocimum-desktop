# Ocimum Desktop

Ocimum Desktop is the desktop of [TulsiOS](https://github.com/lukskrp/tulsipkgs): a hard fork
of [Cinnamon](https://github.com/linuxmint/cinnamon), named after *Ocimum*, the basil genus.
Cinnamon is the base; Ocimum takes its own direction from here and does not track
upstream releases.

## Branches

| Branch | Contents |
|---|---|
| `master` | Mirror of upstream `linuxmint/cinnamon` `master`, for reference |
| `ocimum` | **Ocimum Desktop.** Forked from Cinnamon 6.8.0 |

tulsipkgs builds `cinnamon` from `ocimum` and the rest of the suite at the 6.8 releases it
was forked from (muffin 6.8.1, nemo 6.8.3, xapp 3.4.0, …).

## Toolkit

Ocimum's GUI toolkit is GTK 3 through TulsiOS's forks, GTK3-O and
[OTK](https://github.com/lukskrp/OTK), running natively on Wayland via GTK 3's Wayland
backend. One small exception: Cinnamon 6.8's per-monitor wallpaper daemon
(`cinnamon-background-daemon`) uses GTK 4 + `gtk4-layer-shell` for zero-copy dmabuf
Wayland layer-shell wallpaper crossfades (`bg-wayland.c`).

## Display server

Ocimum Desktop runs natively on Wayland (`cinnamon-wayland`, backed by Muffin 6.8.1 and
XWayland for legacy X11 clients). `-Dwayland=true` is the default.

## Ocimum changes so far

- Session names: "Ocimum Desktop" (session ids unchanged)
- Native Wayland session (`cinnamon-wayland`) enabled by default with `bg-wayland.c` layer-shell wallpaper daemon
- System Info shows "Ocimum Desktop <version> (based on Cinnamon)"
- Basil-leaf logo (`ocimum-symbolic`, `ocimum`)
- TulsiOS start button for the menu: `tulsi-start` (full colour, the default, works on
  light and dark panels) and `tulsi-start-white` (for dark panels); true vector
  SVGs, traced from the 1601 px artwork, so they stay sharp at any size
- Default wallpaper "Tulsi Leaf" (`backgrounds/ocimum/tulsios-leaf.png`), listed in
  System Settings → Backgrounds through `cinnamon-background-properties/ocimum.xml`;
  the Backgrounds page reads those lists from every XDG system data dir, not only
  `/usr/share`
- Panel defaults: the Panel Launchers applet starts Files, the browser and Velocitty
  (as upstream 6.8; TulsiOS ships Linux Mint 27's apps, ADR 0068); the window list pins
  the Software Center and the Assistant, so nothing shows twice
- Favorites: Clockenstein's Calendar instead of GNOME Calendar (as upstream's
  `1846d86`)
- The calendar server falls back to Clockenstein when `calendar-backend` is `eds` but
  Evolution Data Server isn't installed (TulsiOS doesn't install it)

Theme, wallpaper and keyboard shortcuts are TulsiOS defaults, set by its NixOS modules,
not here.

## Taking changes from Cinnamon

Upstream changes are picked deliberately, not merged wholesale:

```sh
git fetch https://github.com/linuxmint/cinnamon.git master
git cherry-pick <commit>…
```

After pushing to `ocimum`, update the pinned revision and hash in tulsipkgs
(`pkgs/by-name/ci/cinnamon/package.nix`).

## License

GPL-2.0-or-later, like Cinnamon (see COPYING).

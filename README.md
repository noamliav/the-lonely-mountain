<div align="center">

# The Lonely Mountain

**A painted peak at dusk behind your Hermes Desktop workspace — alive with mist, stars, town lights, ravens, and a dragon that crosses the sky and breathes fire.**

One animated theme pack for Hermes Desktop with **Dusk over the Mountain** (dark) and **Old Map** (light), plus a matching animated pet: the **Lonely Mountain Whelp**, a bearded mountain warden riding his battle boar.

<sub>FOR <a href="https://github.com/NousResearch/hermes-agent">HERMES DESKTOP</a> · VERSION 1.1.0 · MIT</sub>

</div>

![The Lonely Mountain theme: a painted peak over a lake at twilight with mist, stars and town lights](assets/banner.jpg)

## What you get

- **A full-bleed painted backdrop** embedded in the plugin as a WebP data URI — the theme makes **zero network requests**, so it works offline and behind any firewall. It is painted by the theme's own CSS, behind the app.
- **Living atmosphere:** slow drift of the painting, a breathing sunset glow on the horizon and alpenglow on the peak, twinkling stars, drifting valley mist and the lights of the lakeside town (all theme CSS), and fireflies and embers in the foreground that part around your cursor (drawn in the chat overlay).
- **Ravens** that cross the sky every so often, and a **dragon** that wakes on its own every minute or two — or on demand — flies across the open sky and breathes fire. Click the peak on the landing screen to wake it; inside a chat use the command palette. Inside a chat they turn faint over the text column and stay solid in the side margins.
- **Composer life:** typing releases rising embers from the top edge of the message box; sending a message bursts them.
- **Two palettes:** *Dusk over the Mountain* (indigo sky, amber horizon, snow-white peak) in dark mode and *Old Map* (warm parchment, ink, forge copper) in light mode. Both are accent-retint-safe, so `/skin lonely-mountain-accent-<hex>` keeps working.
- **Command palette entries:** toggle the ambient animation, toggle ravens and the dragon, cycle backdrop dimming, wake the dragon, send a flock of ravens.
- **An optional pet:** the `lonely_mountain_pet` tool copies the bundled spritesheet into your agent's own pets directory (and tells you the one-line command to adopt it).

## Install

```sh
hermes plugins install https://github.com/noamliav/the-lonely-mountain
```

Then switch to it:

```text
/skin lonely-mountain
```

The desktop half loads from `~/.hermes/desktop-plugins/lonely-mountain/`; the app scans that folder at startup. **Reload the window** (`Ctrl/Cmd + Shift + R`) after the first install if the theme is not listed yet.

Prefer only one of the two palettes? Your system light/dark setting picks it automatically.

## Adopt the pet

Ask your agent to install the bundled pet, or call the tool yourself:

```text
Use the lonely_mountain_pet tool with action="install"
```

Then make it active:

```sh
hermes pets select lonely_whelp
hermes pets doctor        # optional health check
```

The pet is a 8×9 sprite atlas covering every Hermes animation state (`idle`, `running-right`, `running-left`, `waving`, `jumping`, `failed`, `waiting`, `running`, `review`). Nothing is copied until you ask for it, and an existing pet of the same name is never overwritten unless you pass `force`.

## Accessibility and cost

- Honors `prefers-reduced-motion: reduce` (ambient animation stops, the painting stays).
- Pauses the overlay animation when the window is hidden or unfocused, and after a minute of no input. The backdrop animation is compositor-only CSS.
- The creatures and embers run at 30 fps on a single `<canvas>` inside the chat overlay, and the work is bounded.
- No telemetry, no credentials, no environment variables, no Python dependencies.

## Uninstall

```sh
hermes plugins uninstall lonely-mountain     # removes the package
hermes pets remove lonely_whelp             # optional: remove the pet
```

## Credits and licence

Theme artwork, plugin code and the pet atlas are original work for this package, released under the **MIT** licence. The painting is AI-generated art; the dragon wingbeat strip and the fire plate were produced for this theme and are embedded as WebP data URIs.

The theme is an original fantasy landscape. Any resemblance to a certain well-known mountain is affectionate.

Built against the Hermes Desktop plugin SDK (`THEMES_AREA`, `CHAT_OVERLAY_AREA`, `PALETTE_AREA`, `ctx.storage`, `ctx.onDispose`). Reviewed with `hermes plugins validate`.

## What changed in 1.1.0

The desktop half now stays on SDK-owned surfaces. It no longer adds elements to the app document, no longer queries the composer or the empty-chat markup, and no longer watches the document for changes.

- The backdrop moved into the theme's `customCSS` (root and body pseudo-elements, scoped to the theme selector).
- The creatures, fireflies and composer embers moved into the SDK's chat overlay (`CHAT_OVERLAY_AREA`), which supplies the composer position, the busy state and the landing state. That layer sits above the transcript and is shared with other plugins, so the theme does not restack it. Inside a chat its canvas fades over the text column (width taken from the composer) and stays solid in the margins.
- The dimming level and the landing screen are applied by re-registering the theme, not by reading the page.
- On a Desktop that predates the chat overlay the plugin still paints the full backdrop; only the moving creatures and embers are skipped.
- Not carried over: the pointer parallax of the painting, clicking anywhere on the landing screen to send ravens, clicking the peak inside an open chat (use the command palette for both), and the frosted blur behind the sidebar and the composer (it needed the app's own markup; the sidebar keeps its translucent veil and the composer keeps a soft forge glow along its top edge).

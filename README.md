<img src="app/icon.png" width="96" alt="">

# TikTok (for astraOS)

TikTok on [astraOS](https://github.com/tnuproject/astraos), in windows drawn in Lyra with **Bubble Motion**, the
springs of astraOS. No browser is needed to look around; for your own account there is the official site.

> **Not affiliated with TikTok.** This is an unofficial app. TikTok neither made, approves nor
> supports it. TikTok and its logo are trademarks of TikTok Pte. Ltd. or its affiliates; they are used here only to say which service the app shows.

## What it does

- A feed made of the hashtags and profiles you choose, one film after the other: wheel, arrow keys or swipe.
- Profiles with their newest films, hashtags, a list of the profiles you follow **in this app**, films you kept.
- The films play in the app, with the keys for play and pause and the player in the Control Center.
- "Official site" opens www.tiktok.com in a window of this app, for signing in, liking, commenting and posting.

## What it cannot do, and why

TikTok has no interface that gives other programs the "For you" feed, likes or comments of a person. The native part
reads the pages that TikTok offers for embedding in other sites; they hold about ten films for a profile or a hashtag.
Everything that needs an account happens on the official site. Following and keeping in this app stay on this computer.

The app does not store films, adds no blocker to the official site and gets around no protection.

## What it is made with

- `app/src` is the app, in Lyra. `app/bin/engine.py` (Python, nothing but its own library) reads the pages for embedding.
- **[mpv](https://mpv.io)** of astraOS plays the films.
- **[Firefox](https://www.mozilla.org/firefox/)** by Mozilla (Mozilla Public License 2.0) shows the official site. It
  is the one that astraOS brings along, unchanged and not part of this package. Firefox is a trademark of the Mozilla Foundation.

## On phones

On a phone with astraOS it is an app of its own in Lyra (`app/phone/src`): a feed as large as the screen, one video after the
other under the finger, with hashtags, profiles, likes and what one keeps, all on the phone and without an account. It reads
the same pages that TikTok makes for other sites as the app for computers does (`app/phone/src/line.lyra` does what
`app/bin/engine.py` does there) and plays the videos with the player of the phone. It shows no page of TikTok; the official
site, with For You, comments and the account, opens in the browser.

Since 2.3 there are two feeds (Following, For you), a wall of videos under Discover with hashtags above it, a search that
remembers, the videos one watched, and a menu when a finger stays on a video: speed, share, only the video, do not show this
account. A finger on the line below goes to another place in the video. Comments, LIVE, messages and uploads need an account
and are only on the official site.

## Building

    bash pack.sh OUT.apkg KEY

makes the package with the tool `apkg` of astraOS. There is nothing to compile.

## Licence

GNU GPL, version 3 or later. The icon belongs to TikTok and is not covered by it.

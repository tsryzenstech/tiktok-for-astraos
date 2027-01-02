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
other under the finger. **Without an account** it shows the hashtags and profiles you choose, and any video, photo post,
profile or hashtag whose address somebody sends you; what you like and keep stays on the phone then.

**With your account** you sign in on TikTok's own page, inside the app; the app never sees the password. A quiet page of
TikTok then asks its own server, as it does for its own buttons (`app/phone/page.js`), and the app draws the answers:

- For you, Following; likes, favourites, reposts, following somebody; comments with answers, likes and emoji.
- Profiles with banner, story ring, text, the link in the bio, videos, reposts and likes; search for videos and people.
- Inbox: who liked, commented, mentioned or followed.
- **Make a video**: film in several pieces or take films and photos, cut them, sixteen looks, text and stickers, a song of
  yours, one to three times as fast; the phone puts it together (`app/phone/src/make.lyra`).

What opens as **TikTok's own page within the app**: messages and their stickers, and posting, where the finished video is put
into the page for uploading. What only TikTok's own app has: notes with a thought, and its newest effects and music library.

TikTok's terms do not provide for other apps. It may want to see that you are a person, and it may limit an account; the app
shows its page then and answers nothing for you. How the page asks its server was read from public projects and tried
with answers of that shape, **not with a real account**: tell us if something is silent.

## Links

`tiktok.com`, `vm.tiktok.com` and `vt.tiktok.com` open in this app when pressed in another one (on phones, and on computers from the version of astraOS after 27.3 on).
On computers TikTok hands a program only the newest videos of a profile; any other opens as its own page in this app's window.

## Building

    bash pack.sh OUT.apkg KEY

makes the package with the tool `apkg` of astraOS. There is nothing to compile.

## Licence

GNU GPL, version 3 or later. The icon belongs to TikTok and is not covered by it.

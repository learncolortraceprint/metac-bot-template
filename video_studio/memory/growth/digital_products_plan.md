# WaaW Shorts: selling our own books through Shorts (plan, 2026-12-08)

## Where we stand (measured 2026-12-08)
- Channel: 86 subscribers, 86,886 views, 158 videos. About 83k of those views came in the last 30 days.
- Audience: parents aged 25-44 watching with or for their kids. The channel is NOT Made for Kids, and that must not change: Made for Kids turns off YouTube Shopping and comments.
- Products:
  - Etsy shop LearnColorTracePrint (printables). Its ProfitTree data was last synced 2026-11-22.
  - 3 Amazon KDP books under the publisher name LearnColorTracePrint Press: Kindergarten Workbook, Winter Activity Book and Large Print Password Logbook.
- YouTube search demand for "activity book for kids" and similar phrases is tiny (under 750 searches a month each). People will not search YouTube for our books. Puzzle viewers have to be turned into buyers.

## Done
1. Every WaaW description ends with the Etsy link plus a localized Amazon link. The Amazon link uses the publisher filter, so only our books show.
   - Applies to batch 10 and later uploads.
   - The 137 older videos are being updated now.
2. Both links are stored in `memory/channels/waaw-shorts.yaml`, so every future batch gets them automatically.

## Owner tasks in YouTube Studio (about 5 minutes; I can't do these through the API)
1. **Channel links:** Customization → Profile → Links. Add "Printable puzzle books" (Etsy) and "Activity books on Amazon" (publisher link). Links show on the channel header and are clickable on mobile.
2. **Shorts "Related video":** in each new Short's details, link the related video to a future long-form "printable preview". This is the only clickable spot inside a Short.
3. **Pin a comment** on the 5 best-performing Shorts with this text: "More puzzles like this in our printable books 👉 link in description". vidIQ can post comments but cannot pin them.

## Content that sells honestly (no fake urgency, no "1%" hooks, no music)
| Format | What it is | Call to action |
|---|---|---|
| **Book-page puzzle** (main) | A real puzzle page from our Winter or Kindergarten book, shown as an 8 s Short. Same format as Number Hunt, which already works. | End card: "This puzzle is from our printable book. Link in description." |
| **Flip-through** | A 10-12 s look through the pages of one book, no voiceover, page-turn SFX only. | Title names the book. Use 1-2 per month. |
| **Free printable lead magnet** | One free page on Etsy (a $0 listing, or a freebie download linked from the shop). | "Print this puzzle free". This builds a buyer list. |
| **Answer reveal comment** | Pinned comment says "Answer in 3 s… full book of 50 like this →". | Description link |

To make book-page Shorts, I need the interior pages. Export 10-20 pages as PNG or PDF from the KDP or Etsy source files and drop them in the session. The renderer can then animate them at 0 credits.

## Milestones
- **500 subscribers + 3M Shorts views in 90 days:** opens expanded YPP and YouTube Shopping. Then connect the Etsy store (own products) and tag the books directly in Shorts. Current pace is about 80k views/month, so views are the bottleneck, not subscribers.
- **Until then:** description links, channel links, pinned comments and book-page Shorts.

## How we track it
- Etsy: ProfitTree `orders_report` and `listing_report` weekly. Compare before and after 2026-12-08, when the links went in. Etsy stats → Traffic sources → "youtube.com" shows link clicks.
- Amazon: KDP reports (owner dashboard). Amazon gives no click attribution without an Associates tag. Optional: join Amazon Associates and use a tagged link to measure clicks. Needs owner sign-up and disclosure; ask before doing it.
- YouTube: vidIQ `video_stats` on book-page Shorts against Number Hunt (views and subscribers gained).

## Next steps queued
1. Owner sends book interior pages → batch 11 includes 4 book-page Shorts (EN/ES first).
2. Add a book CTA to the Number Hunt end card. This is a renderer change, 0 credits, starting with batch 11.
3. Weekly check: Etsy traffic from youtube.com plus Shorts views.

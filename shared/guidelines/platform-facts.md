# Platform Facts

What WhatsApp surfaces actually are, stated plainly so skills
design for the real platform. Where a limit depends on account
type or region, the skill says so instead of inventing a number.

## The surfaces

- **Private chat.** One-to-one, end-to-end encrypted. The trust
  account every other surface borrows from. A block here ends
  everything.
- **Broadcast list.** One message delivered as individual chats to
  a list (up to 256 recipients per list in the app). It only
  reaches contacts who saved your number. Recipients reply
  privately; they do not see each other.
- **Channel.** One-way updates followers choose to follow, shown
  in the Updates tab, outside the chat list. Followers cannot
  reply in the channel; reactions and polls are the feedback.
- **Status.** Photos, video and text visible for 24 hours to
  contacts who saved your number. No notification is sent.
  Replies land in private chat.
- **Group.** Many-to-many chat where every message can buzz every
  phone. Admins control membership and who can send.
- **Community.** An umbrella over related groups with one
  announcement group only admins post in.
- **Catalog.** The product shelf inside the Business profile,
  shared into chats as items or collections.
- **Labels.** Coloured tags on chats and contacts in the Business
  app, used to organise and to build broadcast lists.

## Consent and policy shape

- Marketing requires opt-in. Service replies to a customer who
  wrote first are a different category from promotional sends.
- On the API, businesses message inside a customer service window
  after the customer writes, and use approved template messages
  outside it. Template categories (utility, marketing,
  authentication) carry different rules and costs.
- Blocks and spam reports are enforcement signals. Repeated
  complaints restrict or ban the number, often without detail.
- Unofficial bulk-sender tools and harvested numbers are the
  fastest route to a ban. This toolkit never designs around them.

## Formatting that exists

- *Bold*, _italic_, ~strikethrough~ and monospace with single
  characters. Lists and quotes render in current apps.
- Media captions are limited to 1,024 characters.
- Long text is technically possible and practically unreadable in
  chat. This toolkit scores against a 4,096-character ceiling as
  a quality gate, not as a platform limit.

## What skills must never assume

- That a contact saved your number, saw a Status, or read a
  message. Blue ticks are a setting, not a fact.
- That a follower count, view count or reply rate is healthy.
  No public benchmark exists for your niche; compare your rows
  to each other.
- That policy details are identical across app and API, or across
  regions. Check the current WhatsApp Business policy before
  scaling sends.

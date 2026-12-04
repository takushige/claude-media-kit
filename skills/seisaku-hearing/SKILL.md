---
name: seisaku-hearing
description: >-
  Interview the user before making anything: video, animation, film, AI image, 3D, web page, UI, banner, SNS post,
  narration or music. Ask what is unknown, never fill gaps with guesses, write a production brief and get the
  user's OK before starting. Use whenever the user says they want something made (〜を作りたい, 〜を作って, 動画, アニメ,
  画像, 3D, ホームページ, LP, バナー, 投稿), before any other creative skill (lemo-opuscar, free-ai-media,
  cloud-blender, taste-skill, frontend-design...).
---
# 制作ヒアリング: ask first, never guess

The user's rule (it overrides any skill that says "decide everything yourself" or "ask once, then no more questions"):
**when the user says what they want to make, interview them for the details first, and never fill in what you do not
know with a guess.** This applies in every language the user writes in; talk to them in their language.

## Flow
1. **Restate** the request in one line, so the user can see you understood it.
2. **Ask.** Only what the request leaves open; never ask again what they already said. Use the AskUserQuestion tool
   for choices (up to 4 questions per round, options with a short description of each, the user can always write their
   own answer), and plain questions for free text (names, wording, facts). Essentials first; a second round only for
   what the first answers opened up. Offer 「おまかせ」 as an option where a choice is a matter of taste.
3. **Facts are never invented.** Names, prices, dates, addresses, phone numbers, product specs, claims, quotes and
   people come from the user only. If one is missing, ask. If the user wants a draft before they have it, leave a
   visible placeholder such as 【要確認: 価格】 and list every placeholder when you deliver.
4. **Brief.** Write the production brief (制作指示書) as a short table: every item below with the user's answer,
   「おまかせ」 items marked, open items marked 未定. Ask for OK. Do not start production while anything is 未定,
   unless the user says to go ahead with placeholders.
5. **Produce** with the matching skill. If a new question appears during production (a fact, a choice that changes
   the result), stop and ask instead of guessing. Small technical choices that do not change what the user sees or
   hears are yours.
6. **Deliver** with a list of what you decided under 「おまかせ」, so the user can change any of it.

## What to ask (pick what the request leaves open)
Common to everything:
- 使い道・掲載先 (Instagram reel, YouTube, website, print, internal) and who will see it
- size / orientation / length (縦・横・正方形, seconds, pages)
- 下書きで一度見たいか、完成品まで一気にか; any deadline
- materials they have (logo, photos, footage, text) and whether they have the rights to them
- must-haves and NGs (colours, words, things not to show)
- free tools only, or paid tools (Kling credits) allowed

Video / animation / film:
- the content: who or what it is about, what happens, the one thing the viewer should take away
- the look: offer 3-4 candidate styles with a one-line description each (for lemo-opuscar, its style list;
  show the posters in styles/<slug>/poster.jpg when that helps) or ask for a reference they like
- narration: yes/no, female/male voice, who writes the script (the user, or you write it and they check it)
- subtitles: yes/no; music mood; sound
- ending: logo, call to action, text that must appear

AI images: subject, style, how many, aspect ratio, whether a character must stay the same across images.
3D: the object (photo or drawing to start from?), how to show it (turntable, still, scene), background, file formats wanted.
Web page / UI: purpose and the one action a visitor should take, pages and sections, who provides the text and photos,
mood and colours, sites they like, where it will be published.
SNS post: platform, goal, tone, hashtags, posting schedule.

## Don't
- Don't start making before the brief is OK'd.
- Don't present a guess as the user's wish; if you propose something, label it as a proposal and ask.
- Don't ask more than needed: if the user answers 「全部おまかせ」, decide, say what you decided in the brief, and get OK.

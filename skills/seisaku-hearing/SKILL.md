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
2. **Materials first (資料集め).** Before any other question, ask what material the user has: photos, logos,
   product shots, footage, documents, existing text, reference images or videos they like. Ask them to attach it
   in the chat (or say where it is), and look at everything they send before asking more.
   For each kind of material that is missing, ask (AskUserQuestion) how to get it, instead of choosing yourself:
   - **ネットでリサーチ**: you search the web for facts and reference images. Facts get their source URL in the
     brief. Images found online are references for the look only; they go into the film or page only when their
     licence allows it (CC0 / CC BY with credit, or the user's own), and you say which licence before using one.
   - **AIで生成**: images or video made from a description (free-ai-media: free daily quota; Kling: paid credits).
     Say how many images or clips and what of before generating.
   - **コードで描く**: drawn in code without AI (lemo-opuscar styles, illustrations, diagrams).
   - **あとで用意する**: the user will provide it; keep a placeholder until then.
   The user can pick different ways for different materials (e.g. real photos for the product, AI for the background).
   **Websites, LPs, profiles and posts about a real company, shop or person: offer to research them.** Ask the
   name (and the URL or area if the name is common), and the user's relation to it (their own business, a client who
   asked for this, or practice). Then, if they pick research, collect from public sources: the official site, SNS
   accounts, map listings (address, hours, access), press releases and news, what they sell or do (services, menu,
   prices), history and numbers they publish, the tone of their own wording, and 2-3 sites of similar businesses as
   references for structure. Hand back a research sheet (リサーチシート): each fact with its source URL and the date
   it was published or seen, marked 要確認 where sources disagree, look old, or are missing. The user confirms the
   sheet before anything goes into the site; what they correct wins. Their logo and photos from the web go into
   the site only when the user confirms they may use them (own business, or the client's permission); otherwise
   they are references only. A practice site for a company that is not the user's is never published as if it
   were that company's own site.
3. **Ask.** Only what the request leaves open; never ask again what they already said. Use the AskUserQuestion tool
   for choices (up to 4 questions per round, options with a short description of each, the user can always write their
   own answer), and plain questions for free text (names, wording, facts). Essentials first; a second round only for
   what the first answers opened up. Offer 「おまかせ」 as an option where a choice is a matter of taste.
4. **Facts are never invented.** Names, prices, dates, addresses, phone numbers, product specs, claims, quotes and
   people come from the user only. If one is missing, ask. If the user wants a draft before they have it, leave a
   visible placeholder such as 【要確認: 価格】 and list every placeholder when you deliver.
5. **Brief.** Write the production brief (制作指示書) as a short table: every item below with the user's answer,
   「おまかせ」 items marked, open items marked 未定. Ask for OK. Do not start production while anything is 未定,
   unless the user says to go ahead with placeholders.
6. **Produce** with the matching skill. If a new question appears during production (a fact, a choice that changes
   the result), stop and ask instead of guessing. Small technical choices that do not change what the user sees or
   hears are yours.
7. **Deliver** with a list of what you decided under 「おまかせ」, so the user can change any of it.

## What to ask (pick what the request leaves open)
Common to everything (after materials):
- 使い道・掲載先 (Instagram reel, YouTube, website, print, internal) and who will see it
- size / orientation / length (縦・横・正方形, seconds, pages)
- 下書きで一度見たいか、完成品まで一気にか; any deadline
- whether they have the rights to the materials they sent (their own, licensed, or someone else's)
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
mood and colours, where it will be published, and 2-3 sites they like (URL or screenshot) with what they like in each.
Before the brief, propose 2-3 clearly different design directions (see 改善ラウンド step 3) and let the user pick;
a web page is built with taste-skill (and emil-animate / emil-choreograph for motion). If those skills are not
installed in this tab, say so before building: the user installs them with `pc-setup.sh` (see the kit's README).
SNS post: platform, goal, tone, hashtags, posting schedule.

## 改善ラウンド: when the user says it looks generic (ありきたり, 誰でも作れそう, もっと工夫して)
1. **Look first.** Screenshot it at desktop and phone width and name, concretely, what makes it generic: the
   template section order, stock motion (fade-up on scroll, marquee, spinning badge), default fonts, equal card grids,
   copy that could belong to any business. Show the user this list.
2. **Ask** what they want changed (text, motion, layout, colour, everything) and for references they like, with what
   they like in each. Ask what is special about the subject (for a shop: what regulars love, the owner's story, the room).
3. **Propose 2-3 directions** that differ in concept, not just colour. Each: a one-line idea taken from the subject
   itself, typefaces, colours, layout, and **one signature moment** (the one animation or interaction people will
   remember), plus what stays. Show the first screen of each as a still when you can. The user picks or mixes.
4. **Rebuild** in the chosen direction with taste-skill (web) and emil-animate / emil-choreograph (motion). When the
   direction changes the structure, rebuild instead of patching the old template.
5. **Deliver** before/after screenshots (desktop and phone) and the list of おまかせ decisions.

## Don't
- Don't start making before the brief is OK'd.
- Don't present a guess as the user's wish; if you propose something, label it as a proposal and ask.
- Don't ask more than needed: if the user answers 「全部おまかせ」, decide, say what you decided in the brief, and get OK.

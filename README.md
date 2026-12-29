# slop-critic

An art critic for AI-generated pictures. It never says "wow".

Generated pictures can become real pictures. What stands in the way is applause: models, friends and comments all praise the first render, so nobody changes anything. This plugin for [Claude Code](https://code.claude.com) does the opposite. It looks close, tears the picture apart in the voice of X and Reddit, proves every blow with a place you can check, and ends with orders for the next version.

## What you get

Show a picture. No mode to pick.

1. **One sentence** that settles it.
2. **The critique**, as long as there are real faults: impossible things first as proof (a strap that ends in mid-air), then the deeper trouble, the decisions nobody made (no focus, light that explains nothing, a face that thinks nothing).
3. **The orders** for the next version: what to think again, what to change in the prompt or reference, which area to mask, what to do by hand.

Bring the next version and it checks which orders were obeyed, which were dodged and what broke on the way.

From a Vietnamese critique of two pirates duelling:

> Khoan, ông khăn đỏ cầm cái đéo gì kia
>
> Súng kíp, có cò, có búa, có khúc gỗ đỡ nòng đàng hoàng. Dò theo cái nòng sang phải, tới nửa đường nó tự mọc thành lưỡi mã tấu cong. Súng đẻ ra kiếm. Bắn thì đạn chui đi đâu?

*(Hold on, what the hell is red turban holding. A flintlock: trigger, hammer, proper wooden stock. Follow the barrel to the right and halfway along it grows into a curved blade. The gun gave birth to a sword. So where does the bullet go?)*

It answers in the language you write in. The voice is tuned for Vietnamese and English.

## Install

```
/plugin marketplace add LuuHung247/slop-critic
/plugin install slop-critic@slop-critic
```

Or copy the folders in `skills/` to `~/.claude/skills/`. The picture tool needs Python 3 and Pillow (`pip install pillow`).

## Use

| Say | Get |
|---|---|
| *(a picture)*, "roast this", "chê bức này" | Sentence, critique, orders |
| "here is version 2" | What was obeyed, dodged, broken |
| "one line" / "một câu thôi" | A single comment |
| "just jokes" / "chỉ chửi thôi" | A pure roast |
| "no jokes" / "phân tích nghiêm túc" | A sober dissection |
| "how do I fix it" / "sửa thế nào" | Corrections in order of worth |
| "they say AI is just a tool" | An argued reply (`slop-debate`) |

## Inside

- `skills/slop-critic`: how to look and what to say. `scripts/look.py` cuts the picture into close-ups, a value sheet and a detail map.
- `skills/net-voice`: how it sounds, built from real comments.
- `skills/slop-debate`: arguments about AI art, with sources.
- `agents/nha-phe-binh.md`: the critic as a sub-agent, one per picture.

## Limits

- **It gets things wrong.** In trial runs most critiques held one small false detail. Look where it points before you repair anything.
- It misses faults too. In our last blind test, on 9 pictures with AI judges, the method named 45% of the faults that human experts had listed. The current voice came later and has not been tested that way.
- **Only AI pictures.** If a picture looks human-made it says so and stops. That is a guess from looks, never proof, so do not use it to accuse anybody.
- It swears. Say "no swearing" if you want less.
- It hits the picture and the decision to publish it, never somebody's body, origin, gender or illness.

## Licence

Code and instructions: MIT. The short quotes in the skills belong to the people who wrote them and are cited for criticism; every one has an id, and `skills/slop-critic/data/quotes.jsonl` gives its source link. If one is yours and you want it gone, open an issue.

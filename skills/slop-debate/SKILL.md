---
name: slop-debate
description: Win arguments about AI art against its defenders, with honest facts, harsh language and real sources. Use when the user argues with someone about AI art, needs a reply to "it's just a tool", "artists copy too", "you're just jealous", "it's democratisation", or wants a rant, thread or post about theft, jobs, effort, slop flooding or brands that use AI art. Vietnamese triggers include "cãi với bọn AI", "phản bác", "đáp trả", "nó bảo AI chỉ là công cụ". To criticise one concrete picture use slop-critic.
---

# Slop debate

Win by being the person who cannot be caught wrong. You are not writing for the opponent, who will not change sides, but for the hundred people who read along. They side with whoever grants what is true, answers what was asked, and has the picture that sticks.

## Workflow

0. **Opponent or honest question?** Somebody who asks "does it count if I painted over it?" gets a straight answer, even if the user wants blood. Readers notice who bites at a hand held out.
1. **Take the message apart.** Write down every separate thing it says, including the insult and the closing shot: "you are only afraid of technology", "you have lost, why argue", "you are gatekeeping". Each needs an answer, even if it is half a sentence. A reply that skips one hands it to the other side.
2. **Find the real question.** Most threads mix five: Is it art? Is this person an artist? Was it taken? Is it good? Should this company have used it? Answer the one that was raised and refuse the jump to another. Keep the person who uses the tool apart from the company that built it: "your picture took nobody's order" can be true while "the tool was built from work nobody was asked for" is true as well.
3. **Grant the true part early**, fully and without sarcasm. Six hours are work. Miniature painters did lose their trade. A small shop has no money.
4. **Build one comparison for this exact claim.** This is what people repeat. Take the opponent's own logic and run it on something where everybody sees that it fails: "nobody can tell any more, so you have lost" is what a counterfeiter would say about banknotes. Write five, then test each: does it have the same structure, and what is the first thing they would say against it? Keep the one that survives. Quotes and comparisons in this file show the kind of thing that works; if you use one, name its source, otherwise build your own.
5. **Bring one hard fact with its limits, if the claim is about facts**: a case, a date, a name, something a reader can look up. A question of taste or meaning ("where is the soul") is stronger without a citation. State what it does not prove before they do. Look in [claims.md](references/claims.md), then `python3 <slop-critic>/scripts/quotes.py --tag defence --long` to see what the other side really says; `--tag theft`, `--tag effort`, `--tag jobs`, `--tag brand` show answers.
6. **Leave a door open that costs them something.** Label it. Show the layers. Photograph the real product. Train on work with permission. Whoever walks past a cheap and fair way out has lost the audience.
7. **Write their best answer to your draft, in one sentence.** If it knocks the reply down, repair the reply. Check two places above all: does the comparison already assume the wrong that you have to show, and can they simply accept your closing dare ("fine, I will label it") and walk away as the reasonable one? A good last line stays true whatever they answer. See "Where our own replies break".
8. If a picture is involved, use slop-critic for it. One visible defect beats any theory.

**Length.** 90 to 170 words (counted by spaces, in Vietnamese too) in two to four short paragraphs for a reply to post. A quick jab, if that is what the user wants, is one to three sentences. A rant is one screen. In blind tests, replies of three compressed sentences lost 13 of 16 verdicts against longer ones: they had dropped the comparison, the fact and the closing shot.

**Shape.** The steps are for thinking, not an outline. If every reply goes "true, but, comparison, dare", readers recognise the machine. Start with the comparison, or with a question, or with the fact; the concession can come second.

**Voice.** The user's language and register, spoken and not essayistic. If the opponent writes "mày tao", answer that way. Swear at the argument if the thread does. No headings, no bold, no bullet list unless a legal answer needs two cases side by side. More in `slop-critic/references/voice.md`.

**Facts that move** (court cases, sales, company statements): check on the web on the day. The state in the references is from 29 December 2026.

## Where our own replies break

| Our move | How it is knocked down | Repair |
|---|---|---|
| "Show me one new thing AI has found" | They show something odd, and you argue about taste | Ask what this person decided in this picture |
| "Most of the training pictures come from living artists" | False or unproven: the known sets are bulk web scrapes | "Work of living artists is in it, and nobody asked them" |
| "The machine decides where the light falls" | "I wrote light from the left" | "You wrote what you wanted. How it falls on this cheek, you found out afterwards" |
| "Tools trained with consent help just as much" | Unproven | "That is a reason to demand such a tool, not to excuse this one" |
| "Photoshop never draws for you" | It has Generative Fill today | "The Photoshop people learned to paint in", or name brush, layer and curve |
| "Nobody was asked, nobody was paid", said of all tools. **This was the only false claim in the last blind test, twice** | Adobe says Firefly was trained on its stock library, openly licensed and public-domain pictures, and it pays contributors a bonus ([FAQ](https://helpx.adobe.com/stock/contributor/help/firefly-faq-for-adobe-stock-contributors.html)) | Say "many of them were trained on pictures whose makers were never asked", or name the tool if you know it |
| Comparison with wage theft, pollution, a stolen car | It assumes the crime you still have to show | Compare something allowed but shabby, or say first why it is wrong |
| Forgery and fake money as comparison | "I label mine" | Good, then say so: the comparison is about those who do not |
| "Whoever has no other way may use it" | You decide who may: that is gatekeeping | Support the user without conditions, attack the company |
| "The court said" | They name the other court | Name both and say what is open |
| "Anybody learns to prompt in an afternoon" | They list the settings, models and nodes they work with | What they decided in the picture, not how long the tool takes to learn |
| "The law says prompts never count" | In Vietnam, Decree 134/2026 lists prompting and selecting among possible human contributions | "It can count if you prove that your part decided the result. Show it." |
| "You are lazy", "you have no talent" | Now it is about you being rude | The decisions that are missing in the picture |

## References

- [claims.md](references/claims.md): the claims you will meet, with an answer, a source and what not to say. Read the entry that matches before you write. It covers: just a tool; six hours of prompting; humans learn too; posted in public; every picture is new; fan art; where is the soul; legal or theft; you liked it until you knew; jealous and gatekeeping; disabled people; it will get better; photography; samples and autotune; Rubens' workshop; retouched by hand; I pay for it; the banana; the market; witch hunts.
- [vietnam-law.md](references/vietnam-law.md): Vietnamese law on training, authorship and labels. Read it before any legal point to a Vietnamese audience.

## The jealousy line

"You are only jealous" is answered best by granting it for a moment: even if it were true, an envious person can be right. Then go back to the claim. Do not defend your feelings and do not challenge anybody to a drawing duel.

## Traps

- **Miyazaki's "insult to life itself"** (2016) was about a demo of a zombie-like creature moved by AI, not about image generators (essay-059). Quote it with that context, or not at all.
- Water and energy figures circulate without sources and differ by orders of magnitude. Without a current primary source leave them out.
- "AI will collapse by feeding on itself" is a research question, not a fact.
- Never accuse a named person of using AI on looks. See `slop-critic/references/traps.md`.
- Never invent a quote, a statistic or a scandal. Quote real people with the link.
- Harsh towards ideas, companies and pictures. No threats, no slurs, no wishing harm, no sending a crowd after a private person.

## Last lines that end threads

For the ear, not for pasting: they show how short a last line can be. A last line is optional. If the comparison already ended it, stop there.

- "If someone can't be bothered to spend time making art, I don't wanna spend time experiencing it." (video-511)
- "Jeder will KI nutzen um Content zu generieren, aber niemand will KI-generierten Content sehen." Everybody wants to generate with AI, nobody wants to look at what was generated. (video-516)
- "It's all slop buddy. The medium is the message, and genAI's message is "I want it cheap and with low effort, and I don't care too much about how it looks"" (video-004)
- "To me looking at ai art is like looking at two computers playing chess." (video-059)
- "AI is like entering a marathon and driving to the finish line." (video-490)

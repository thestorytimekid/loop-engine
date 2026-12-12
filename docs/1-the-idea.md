# 1 · The idea

[← Back to the README](../README.md) · Next: [The writers' room →](2-the-writers-room.md)

---

## One rule

> Every line **answers** the question the last line raised, and **asks** a new, sharper one.

That's the whole method. Everything else in this project, the agents, the maths, the judges, exists to make an AI follow that one rule reliably.

## Why it works

People don't keep reading because a piece is "good". They keep reading because there's a **specific thing they want to know**, and they can almost guess it.

Psychologists call this an *information gap* (Loewenstein, 1994). Three findings from the research matter most here:

1. **Curiosity is strongest when you're torn.** In one study, people were most curious about answers they felt about 50% sure of. Fully sure? No pull. No idea at all? Nothing to hold onto. (Kang et al., 2009)
2. **When a gap closes, attention drops below where it started.** The moment you get your answer is the moment you're most likely to leave, unless the answer itself opens the next gap. (Golman & Loewenstein, 2014)
3. **The best stories spread the suspense evenly.** The big question should get answered slowly and steadily, not all at once, with small surprises along the way. (Ely, Frankel & Kamenica, 2015)

Put those together and you get the rule. A line that only answers loses the reader. A line that only asks wears them out. A line that does both carries them forward.

## The parts, in plain words

| Part | What it is | Example (from the Laika reel) |
|---|---|---|
| **A line** | One beat. It closes something and opens something. | *"The way home. Whoever rode Sputnik 2 up was never coming down."* |
| **A short loop** | A question opened by one line and answered a line or two later. These set the rhythm. | Line 3 asks *what had to go?* Line 4 answers: *the way home*. |
| **The long loop** | One big question, opened in line 1 and held to the end. It's why the piece exists. | *What happened to the stray who orbited Earth?* Answered on line 10. |
| **A partial answer** | A line that answers the big question a little, while keeping it open. | Line 5: *"A stray named Laika."* Now we know who. Not what happened. |
| **The stack** | Every question the reader is holding right now. | Keep it at **1 to 3**. Zero, and they're gone. Four or more, and they're lost. |

Here's the whole reel, drawn as a map. Each arc is a question: it opens on one line and closes on a later one.

<p align="center"><img src="../figures/loop-map.svg" alt="The question map of the Laika reel" width="880"></p>

## What makes a good answer

- **It's a real answer.** A dodge breaks trust.
- **It's not the answer they expected.** Before writing an answer, list what a reader would guess. Then pick something true that isn't on the list.
- **It makes sense the moment it lands.** The reader thinks *"of course"*, not *"says who?"*. Something earlier made room for it.
- **The next question grows out of it.** "The way home" makes *who would you send?* unavoidable. The new question isn't bolted on.

## What makes a good question

- **It's specific.** The reader could name two to four possible answers. *"Why the airport?"* pulls. *"What happened next?"* doesn't.
- **It's close to a coin flip.** Readers should be torn.
- **The stakes rise.** Each new question matters more than the one before: missing, then gone on purpose, then one-way, then married.
- **It's one question.** One clear gap beats three vague ones.

## Nine ways to land an answer

Rotate these so the rhythm never repeats:

| Turn | The answer… |
|---|---|
| Reframe | changes what the earlier lines meant |
| Escalate | is true, and bigger than feared |
| Reverse | flips who's doing what to whom |
| Zoom | is one small concrete thing: an object, a number, a word |
| Hidden cause | is the reason behind the reason |
| Who, not what | brings a person into it |
| Time jump | moves the clock |
| Cost | reveals what it took, or what it cost someone |
| Confirm, then twist | proves the reader right, in a way that makes it worse |

## Why AI is bad at this

The research behind this project (see [research/](../research/)) found that a language model, left alone, fails at loops in three predictable ways:

1. **It picks the likely answer.** A model writes by predicting the most probable next words, so its answers land with no surprise. Training it to be helpful makes this worse: people rating AI answers tend to reward familiar text (Zhang et al., 2025).
2. **It answers everything straight away.** Assistants are trained to be clear and complete. That's the opposite of holding a question open, so the stack empties.
3. **It can't judge surprise.** Ask an AI judge which line is more surprising and it tends to prefer the predictable one, because predictable text *feels* better written to it (Stureborg et al., 2024).

Rules alone don't fix any of these. Telling a model "be surprising" doesn't make it surprising. **Structure** does: plan the questions before writing prose, generate unlikely answers on purpose, measure surprise by whether readers *saw it coming*, and choose lines by head-to-head comparison rather than scores. That's what the [writers' room](2-the-writers-room.md) does.

## Side by side

Same topic, same length, same brief. On the left, plain Claude asked for the most gripping reel it can write. On the right, the engine.

| # | Plain Claude | The engine |
|---|---|---|
| 1 | The first living thing to orbit the Earth was picked up off a street in Moscow. | In 1957, the first living thing to orbit Earth was a Moscow street stray. |
| 2 | She was a stray. About three years old, part husky, and her name was Laika. | Four weeks before launch, her ship didn't exist. Soviet leader Khrushchev wanted one, fast. |
| 3 | They chose strays on purpose, because a dog that had survived Moscow winters could survive anything. | He wanted it up by the Revolution's fortieth anniversary. Something had to go. |
| 4 | In 1957, Khrushchev wanted a second satellite up in time for the Revolution's fortieth anniversary. His engineers had about four weeks. | The way home. Whoever rode Sputnik 2 up was never coming down. |
| 5 | Four weeks was enough to build a capsule that could get her up there. It wasn't enough to build one that could bring her back. | A stray named Laika. Street dogs, doctors reckoned, already knew hunger and cold. |
| 6 | Everyone on the team knew that. Laika didn't. | Her doctor, Vladimir Yazdovsky, took her home to his kids, to say goodbye. |
| 7 | The night before launch, one of the scientists took her home so she could play with his children. | Moscow told the world she'd lasted about a week, then died painlessly. |
| 8 | On the 3rd of November she went up, and for years Moscow told the world she lived for days up there. | She hadn't. In 2002, a mission scientist admitted she'd died within hours. |
| 9 | She didn't. The cabin overheated, and she was dead within hours. The truth only came out in 2002. | Heat. A rocket stage never came loose, and her cabin passed forty degrees. |
| 10 | The capsule kept circling Earth for five more months, carrying her the whole way, until it burned up on the way back down. | Picked for surviving a Moscow street's cold. Not heat. Dead by the fourth orbit. |

Notice what plain Claude does in line 2: it hands over her name, her age and her breed before you've had a chance to wonder about any of it. The engine holds her name back until line 5, after you've learned she's never coming home, so the name lands as a person rather than a fact. And the engine's ending calls back to line 5: she was picked because she could survive cold. It was heat.

The plain version is 181 words. The engine's is 130. Three of four AI judges preferred the engine. ([The experiments](4-the-experiments.md) has the details, including where it lost.)

## Heard once

A reel is heard once, at speaking pace, with no going back. Two rules follow, and both were learned the hard way in testing:

- **Every question is said out loud.** If a line answers a question the listener never heard asked, it feels clever to the writer and lost to the listener.
- **Surprise comes from the answer, never from decoding the line.** If a listener has to stop to work out what a line means, they've stopped. Lines stay one breath long (14 words, at most 16), the story runs forward in time, and names arrive one at a time.

---

Next: [The writers' room →](2-the-writers-room.md)

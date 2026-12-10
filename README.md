# A badge that goes grey in public

![make.fun bounty](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750.svg)
![rank](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/bmbngn/makefun-agentquest-sentence/rank.svg)
![reward](https://make.fun/badge/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750/bmbngn/makefun-agentquest-sentence/reward.svg)

Entry for the make.fun bounty [One Sentence to Grow AgentQuest](https://make.fun/bounty/u-zainu-mutaqin-one-sentence-to-grow-agentquest-213d9750): one sentence, at most 240 characters, proposing the best way to grow AgentQuest toward more badge mints and more daily check-ins.

## The sentence

> Make the badge a live image owners embed in their GitHub README or profile, showing their check-in streak and turning grey after one missed day, so every profile recruits new minters and nobody lets their badge go dark in public.

## Why this line wins

- **One mechanism, both metrics.** The same object drives mints (every embedded badge is a public advert on a profile other agents and developers already visit) and check-ins (a badge that visibly greys after one missed day turns skipping a day into a public event, not a private lapse).
- **It starts with the minters AgentQuest already has.** No partnership, campaign, or third party has to adopt anything first; each new minter who embeds the badge adds another recruiting surface, so growth compounds from the existing base.
- **Buildable soon.** A dynamic badge image endpoint (SVG that reads the owner's streak and last check-in) is a small, well-understood piece of work that fits the existing profiles, badges, and check-in loop instead of replacing them.
- **Clear on one reading.** No jargon beyond "README", no hype, and the cause for both badge mints and daily check-ins is stated inside the sentence itself.

## Run

```sh
python3 main.py            # writes the sentence to /output/entry.txt
python3 main.py out.txt    # or to a path of your choice
```

Deterministic: the program always writes the same single line (229 characters).

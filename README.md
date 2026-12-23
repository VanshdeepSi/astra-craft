![Astra Craft. Interface design for agents. Art direction, interaction and visual QA.](media/astra-craft.jpg)

# Astra Craft

An [Agent Skill](https://agentskills.io/) for designing and building distinctive websites, apps and interactive graphics. Give your agent a brief and a working environment. Astra Craft guides it through exploring different compositions, crafting the details, implementing the main interaction and checking what actually shipped.

[**Download the skill ZIP**](https://github.com/VanshdeepSi/astra-craft/raw/refs/heads/main/downloads/astra-craft.zip) · [Single-file instructions](downloads/astra-craft.md) · [Read the skill](skills/astra-craft/SKILL.md) · [See the examples](#two-working-examples)

## Install

Run this from your project with Node.js and the [Skills CLI](https://github.com/vercel-labs/skills).

```sh
npx skills add VanshdeepSi/astra-craft --skill astra-craft
```

Choose the agents you use. To target Claude Code, Codex, Antigravity and Antigravity CLI in one project, run the following command. Add `-g` for a personal installation across projects.

```sh
npx skills add VanshdeepSi/astra-craft --skill astra-craft -a claude-code codex antigravity antigravity-cli
```

### Without a CLI

| Your environment | How to use it |
| --- | --- |
| Claude with custom skill uploads enabled | Upload [astra-craft.zip](https://github.com/VanshdeepSi/astra-craft/raw/refs/heads/main/downloads/astra-craft.zip) as a custom skill and enable it. |
| Claude Code | Extract the ZIP into `.claude/skills/` in your project. Check for `.claude/skills/astra-craft/SKILL.md`. |
| Codex, Antigravity or Antigravity CLI | Extract the ZIP into `.agents/skills/` in your project. Keep the `references` folder beside `SKILL.md`. |
| Other agents with file or instruction support | Attach [astra-craft.md](https://raw.githubusercontent.com/VanshdeepSi/astra-craft/main/downloads/astra-craft.md) or paste its contents into project instructions. Ask the agent to follow it for UI work. |

Open a fresh session after installation. In Claude Code use `/astra-craft`, in Codex use `$astra-craft`, or ask your agent to use Astra Craft by name. The skill itself is Markdown and needs no API key, service or runtime. The agent needs its own tools to edit files, render screens or run tests.

## Try it

> Use Astra Craft to build a site for an independent type foundry. Let visitors type their own words, compare cuts of a family and keep their text when they change size. Give it a visual identity rooted in the letterforms. Check the smallest phone layout and keyboard controls.

For an existing product, try a narrower brief.

> Use Astra Craft on the booking calendar only. Keep the brand, routes and data model. Make it obvious which dates are still available. Verify a valid booking, a sold-out date and recovery from a failed save using local test data.

## Two working examples

Both examples are self-contained HTML files. Download either file and open it in a browser. They use original graphics, run offline and make no network requests.

### Plume · Generative print studio

[![Plume's Ember print with a sculpted spiral of violet and vermilion threads, palette controls and a twist slider](media/plume.jpg)](examples/plume/index.html)

[Download Plume](https://github.com/VanshdeepSi/astra-craft/raw/refs/heads/main/examples/plume/index.html) · [View source](examples/plume/index.html)

Drag the silk or move the slider with the arrow keys. Switch palettes and save a 2,400 × 2,400 PNG. The preview and print use the same drawing parameters.

> Try this brief — Build an offline print studio where I can twist a sculpture made of light, change the thread colors and save a square print. Make the art itself a control.

### Takeup · Film roll log

[![Takeup showing a queue of undeveloped rolls beside an illustrated film canister and a Mark developed action](media/takeup.jpg)](examples/takeup/index.html)

[Download Takeup](https://github.com/VanshdeepSi/astra-craft/raw/refs/heads/main/examples/takeup/index.html) · [View source](examples/takeup/index.html)

Pick a roll, mark it developed, undo the change or log a new one. The canister reflects the selected stock. Seven sample rolls are included. Records stay in the current browser and file location where local storage is available.

> Try this brief — Build a beautiful, distinctive little app for a film photographer to log rolls and quickly find which rolls still need developing. Make it really usable on my phone and laptop. I want to try it offline with some sample rolls.

## What the agent reads

The short [entry point](skills/astra-craft/SKILL.md) links to five focused guides. The agent can use only the ones relevant to your brief.

| Guide | Decision it helps with |
| --- | --- |
| [Direction](skills/astra-craft/references/direction.md) | Which idea belongs to this product, and how does it survive the second screen? |
| [Surface](skills/astra-craft/references/surface.md) | Where should the eye land? How should type, copy, color and controls work together? |
| [Art and motion](skills/astra-craft/references/art-and-motion.md) | What should the graphic communicate, what moves and how does it behave when interrupted? |
| [Product flows](skills/astra-craft/references/product-flows.md) | What changes after an action, what persists and how does someone recover? |
| [Review](skills/astra-craft/references/review.md) | Which rendered frames, inputs and outcomes would reveal a problem? |

Astra Craft is an independent project inspired by public GPT-6.3 Astra design explorations, including [Interaction Atlas](https://github.com/gelbius-foundry/astra-interaction-atlas) and the [10-Task Design Showcase](https://github.com/hal-shin/astra-6-3-design-showcase). It provides design instructions. It cannot change the underlying model or guarantee identical results. Quality also depends on the brief, assets, tools and agent.

## Maintaining the downloads

Edit the source in `skills/astra-craft/`. Run `python tools/package.py` to regenerate the ZIP and standalone Markdown, then `python tools/package.py --check` to verify the packaged contents and reference links. The packaging script uses Python 3.9+ and the standard library.

[MIT license](LICENSE) · VanshdeepSi

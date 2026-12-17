# <img src='icon.png' card_color='#22a7f0' width='50' height='50' style='vertical-align:bottom'/> Your first OpenVoiceOS skill

A skill teaches a voice assistant something new. This one is the smallest
there is: say **"hello from my skill"** and it answers. Make it yours, change
the sentences, and watch [Emkay](https://emkay.ai) – OpenVoiceOS in the
browser – answer the new ones a second after you save.

**👉 The friendly guide: <https://dev.emkay.ai>**

It is a complete, working skill – install it and it answers – and the
example to start your own from: *Use this template*, or *Emkay: New skill*
in VS Code, which gives it your names.

## Three ways to start

| | What you need | How |
|---|---|---|
| **In the browser** | nothing | Open [vscode.dev](https://vscode.dev), add the *Emkay Code* extension, open an empty folder and run **Emkay: New skill** ([the guide](https://dev.emkay.ai)). |
| **GitHub Codespaces** | a GitHub account | **Use this template** → *Create a new repository*, then **Code → Codespaces → Create codespace**. You get VS Code with a text-only OpenVoiceOS and [ovos-tui-client](https://github.com/andlo/ovos-tui-client) running. |
| **On your PC** | VS Code and Docker | Make your repository from the template, clone it and *Reopen in Container* – the same workshop as Codespaces. |

When you make a repository from this template, a small workflow renames
the skill after your repository (`you/coffee-facts` becomes
`ovos-skill-coffee-facts`, skill id `ovos-skill-coffee-facts.you`) and
then removes itself.

## What is in a skill

```
ovos_skill_hello_example/
  __init__.py              the code: what happens when an intent is heard
  locale/
    en-US/
      hello.intent         the sentences you can say, one per line
      hello.dialog         what the skill answers (one line is picked)
      skill.json           name, description and examples, for the skill store
    da-DK/ de-DE/ …        the same in Danish, German, … – all twelve of Emkay's
                           languages; add any language as a folder
test/end2end/
  golden_utterances_<lang>.jsonl  sentences that must reach this skill, per language
tests/test_skill.py        quick checks (pytest)
pyproject.toml             the package: name, dependencies, the skill id
```

## The face and the screen

The skill shows its answer on Emkay's screen and puts a happy face on for a
moment – two short bits in `__init__.py` to make your own:

- **The face:** `ovos.face.expression` with a name – `happy`, `sad`,
  `surprised`, `laughing`, `proud`, `wink`, `singing`, `thinking`, `sleepy`,
  `look-up` … – and how many seconds. Several in a row:
  `{"steps": [{"name": "look-up", "seconds": 0.5}, {"name": "wink"}]}`.
- **A page:** `self.gui["page"]` is a small tree of blocks in JSON –
  `heading`, `text`, `big`, `image`, `list`, `button`, `row` – shown with
  `self.gui.show_page("SYSTEM_page")`. It is data, not code
  ([ovos-page/1](https://github.com/emkay-voice/ovos-gui-web/blob/main/docs/PAGES.md)).
  A screen that doesn't know pages shows the title and the text.

In VS Code, type `emkay-face` or `emkay-page` for the blocks from
[Emkay Blocks](https://blocks.emkay.ai) as code.

## Try it

- **Emkay Code (VS Code):** *Emkay: Run the skill in Emkay* (Ctrl+Alt+E) opens
  Emkay next to your code and loads the skill; type under Emkay to talk to
  it. Every save loads it again. *Emkay: Test the skill* sends the golden
  utterances and shows ✓ / ✗ in the Testing view.
- **ovos-tui-client (Codespaces, Dev Container):** run `ovos-tui` in the
  terminal, type to talk, `Ctrl+P` → *Test* runs the same golden
  utterances against a full OpenVoiceOS. After changing the skill:
  `bash .devcontainer/ovos.sh restart`.
- **pytest:** `pytest -q` – no OpenVoiceOS needed.
- **The debugger (Codespaces, Dev Container):** set a breakpoint in the
  skill, *Run and Debug* (F5) → **Debug the skill in OpenVoiceOS**, and say
  a sentence in `ovos-tui`: it stops at the breakpoint. **Debug the tests**
  does the same for pytest.

The golden utterances are judged by
[ovos-routing-judge](https://pypi.org/project/ovos-routing-judge/) in
all three places, so a sentence that passes in Emkay passes in
ovos-tui-client and in the [Emkay store](https://store.emkay.ai)'s
checks too.

## Show it

**[▶ Try it in Emkay](https://app.emkay.ai/?setup=https://raw.githubusercontent.com/emkay-voice/ovos-skill-hello-example/main/.emkay/profile.json)**
– the link opens Emkay with this skill straight from this repository. What
that Emkay is – the skill from GitHub, a language, an age for the teachers,
a pinned version – is in [`.emkay/profile.json`](.emkay/profile.json); Emkay
Code starts its Emkay with the same file (*Emkay: Start with a profile…*).
Emkay asks before it starts one from a link, and says that the skill comes
from GitHub and isn't tested by the store.

To show your skill in [See my skill](https://dev.emkay.ai/#gallery) on
dev.emkay.ai – ready or not – add the topic `emkay-skill` to your repository
(the ⚙ next to *About* on its page). Others can then try it in their Emkay,
or edit it in their own copy (a fork) and send you a pull request. Remove the
topic, or make the repository private, to take it away again.

## When it works

Nobody approves a skill by hand: it gets into the
[Emkay store](https://store.emkay.ai) by itself, in steps, usually within a
day or two.

1. **Make it findable.** On your repository's page, the ⚙ next to *About* →
   *Topics*: `ovos` and `openvoiceos`.
   [OVOS Klondike Mercantile](https://andlo.github.io/ovos-klondike-mercantile/)
   searches GitHub for those every few hours.
2. **Publish it.** Once, on pypi.org: *Publishing* → *Add a new pending
   publisher* (this repository, workflow `publish.yml`, environment `pypi`).
   Then *Releases* → *Draft a new release* → a tag like `v0.1.0` → *Publish*,
   and [`publish.yml`](.github/workflows/publish.yml) puts it on PyPI. With an
   entry point, a PyPI package and a release, Klondike calls it *Looks
   Complete*.
3. **The store tests it.** Each night the store installs new skills in a real
   Emkay, says the example phrases from `locale/en-US/skill.json` and checks
   that *your* skill answered. Then it is listed as *Works in Emkay*, or left
   out with the reason (say, a library that does not work in a browser). A new
   version on PyPI is tested again.

Anyone can also `pip install` it on their OpenVoiceOS, or install it straight
from GitHub in Emkay. More on writing skills:
[the OpenVoiceOS technical manual](https://openvoiceos.github.io/ovos-technical-manual/).

## License

Apache-2.0

# labsight

![labsight: a hand-drawn maze with a red thread leading to an eye at its centre](docs/banner.png)

A [Claude Code](https://code.claude.com/docs/en/overview) skill that writes hands-on labs for technical topics, such as cloud, DevOps, networking and programming, then checks whether you understood them.

[![Step 2 of the sample guide in dark mode. It asks you to predict a result before running a command, and a pop-up explains the If-Modified-Since header inside the code block.](docs/sample-guide.png)](examples/http-304/GUIDE.md)

**[Read the sample guide](examples/http-304/GUIDE.md)**: a 30-minute lab on how browsers avoid downloading the same file twice. Claude wrote it with this skill, and every command in it was run to get the output it shows. The screenshot is its [HTML copy](examples/http-304/GUIDE.html); download that file and open it to try the pop-ups.

## Why I made it

Step-by-step guides got things working for me, but I came away knowing what to click, not what each setting does or why it breaks. So these guides give exact steps and make you think along the way:

- **Predict** the result before you run the command.
- **Break it** on purpose, read the error, then put it back.
- **Explain it back** in your own words. The answers stay folded until you want them.
- **Less help as you go.** Later steps give you the goal and leave the settings for you to fill in.

The reasons for each part, with sources and how strong the evidence is, are in the [research notes](references/research-notes.md).

## Install

You need [Claude Code](https://code.claude.com/docs/en/overview) and git. Run this in your terminal:

```
claude plugin install labsight --marketplace josh-uudal/labsight
```

Start a new Claude Code session afterwards. To update, run both of these, then start a new session:

```
claude plugin marketplace update labsight
claude plugin update labsight@labsight
```

If your Claude Code is older than 2.1.292, run these two instead:

```
claude plugin marketplace add josh-uudal/labsight
claude plugin install labsight@labsight
```

<details>
<summary>Install with git clone instead</summary>

Use this if you want to edit the skill yourself. Pick one way to install, not both.

PowerShell, macOS or Linux:

```
git clone https://github.com/josh-uudal/labsight "$HOME/.claude/skills/labsight"
```

Windows Command Prompt (cmd):

```
git clone https://github.com/josh-uudal/labsight "%USERPROFILE%\.claude\skills\labsight"
```

To update, run `git pull` in that folder.

</details>

**Where it works:** any computer running Claude Code, in the terminal or the desktop app. Cloud sessions, including ones you start from the web or your phone, don't read what's installed on your computer. For those, add the skill to your claude.ai account or to the project's `.claude/skills/`. Labs work best on your own computer, because the guide checks the machine it runs on.

Two extras need Python and one package each:

| For | Install |
|---|---|
| HTML copies | `python -m pip install markdown-it-py` |
| PDF reports | `python -m pip install reportlab` |

## Use

Ask in plain words ("teach me how DNS works"), or use the command:

```
/labsight nginx level=under-the-hood
/labsight check
```

It asks how deep you want to go, looks at what's installed on your machine, reads the current docs, then writes the guide.

| Option | What it does |
|---|---|
| `level=overview` | What the tool is, when to pick it, the main options |
| `level=working` | What each setting controls and how the pieces connect (the default) |
| `level=under-the-hood` | One layer below the tool, doing by hand what it normally does for you |
| `deep=<topics>` | Go under the hood on those parts only |
| `html` | Also build the copy with pop-up definitions |
| `check` | Grade the answers in your `notes.md` and tell you plainly what's wrong |
| `report` | Write a PDF of what went wrong in this phase and what to learn from it |

The rest of the options and their defaults are at the top of [SKILL.md](SKILL.md).

**Longer projects:** the skill keeps a roadmap, and questions you got wrong come back in the next guide's warm-up.

**Your own settings:** put them in `~/.claude/labsight/personal.md` (on Windows, `%USERPROFILE%\.claude\labsight\personal.md`). It's outside the skill's folder, so updates won't touch it. If you cloned the repo, a `personal.md` in the skill's folder works too. Both parts are optional:

```markdown
**Options:** level=under-the-hood, html=on

| Project | Folder | What's there |
|---|---|---|
| Home server | `~/labs/homelab` | Roadmap in `docs/homelab-roadmap.md` |
```

## Limits

- It's built for things you can run, configure and break. It isn't meant for subjects like history or maths.
- Guides for your own use contain real values, such as account IDs and folder paths. The skill is told to take them out before a guide goes public, but check it yourself before you share one.
- Claude writes the guides, so they can be wrong. Each one lists its sources and the date they were checked.
- I've only tested it on Windows. PDF reports use Segoe UI there and Helvetica on other systems.

## Licence

[MIT](LICENSE)

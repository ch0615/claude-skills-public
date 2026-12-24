# Two Claude Code skills I use

I'm a product manager who runs a lot of daily life on scheduled agents. These are the two
[Claude Code](https://claude.com/claude-code) skills from that setup I'd hand to someone else.
Both are plain markdown, with no build step.

| Skill | Use it when | What you get |
|---|---|---|
| [`product-leader-review`](skills/product-leader-review) | You have a PRD, strategy doc, roadmap or rough idea | A verdict and a few ranked findings, each tied to your doc |
| [`automation-review`](skills/automation-review) | You're about to schedule a recurring job, or your Mac is crawling | The lightest runtime that can do the job, and a pre-flight checklist |

`automation-review` exists because two of my scheduled agents once leaked over a hundred sessions
and locked up a 16 GB Mac. Neither job needed an AI model at all.

## Install

```bash
git clone https://github.com/ch0615/claude-skills-public.git
cd claude-skills-public
mkdir -p ~/.claude/skills
cp -R skills/* ~/.claude/skills/
```

This covers Claude Code sessions on your own machine, including Desktop scheduled tasks. To use a
skill in one project only, copy its folder into `<your-project>/.claude/skills/`.

Cowork and cloud sessions, including cloud scheduled tasks, don't read `~/.claude/skills/`. For
those, add the skill to your claude.ai account. For cloud sessions you can instead commit it to the
repository's `.claude/skills/`. See
[Claude Code's skills docs](https://code.claude.com/docs/en/skills).

## Looking for the starter templates?

The sample router, health, finance and note-rendering skills now ship with the free starter kit at
[starter.kelvin-chen.com](https://starter.kelvin-chen.com), alongside `automation-review`.

## Keeping private things out

These skills began in a private setup. CI fails the build if it finds an email address, a phone
number, a home-folder path or an iCloud path. If you adapt this, keep your own list of private
terms in a repository secret named `PRIVATE_TERMS`, not in the workflow file, where everyone can
read it. GitHub doesn't pass secrets to pull requests from forks, so check those by hand.

## License

MIT. See [LICENSE](LICENSE).

# Installing the rhel10-docs skill

The repository ships an assistant skill, `skills/rhel10-docs/`, that makes
your coding agent answer RHEL 10 questions from official Red Hat
documentation only, with a citation on every claim. The skill folder
carries `SKILL.md`, a generated index of the whole RHEL 10 docs tree
(`references/`), and the script that rebuilds it (`tools/`). The index
files are read from this checkout, so the install method matters.

First, get the repo:

```sh
git clone https://github.com/eugeneteo/ict257.git
cd ict257
```

## Why the install methods differ

Tools that support the [Agent Skills](https://agentskills.io) format
(`SKILL.md` folders) read the skill from a skills directory, so a **symlink**
into this checkout is the right install: a later `git pull` here updates
the skill and its docs index everywhere at once, and the stage 1 index
paths inside `SKILL.md` resolve.

**Do not copy the folder.** A copy (`cp -r`) freezes the skill at today's
state, so doc changes and fixes never reach it, and the copied
`SKILL.md` points its stage 1 index at paths inside *this* checkout,
which still works only while this checkout remains on disk. Copying only
makes sense if you will delete this checkout and accept a skill without
the local index (it then falls back to web search alone). We recommend
against it; keep this checkout and symlink instead.

- **Claude Code**: skills directory `~/.claude/skills/` (or per-project
  `.claude/skills/`).
- **Antigravity (agy)**: skills directory `~/.gemini/config/skills/`.
- **GitHub Copilot**: skills directory `.github/skills/` inside each
  repository (repo-level is the reliable location; support across Copilot
  CLI, code review, the cloud agent, and VS Code agent mode since
  December 2025).

Codex CLI has **no skills directory**; it reads instructions from
`AGENTS.md`, so there the skill is loaded by pointing an `AGENTS.md` entry
at the `SKILL.md` file path.

---

## Claude Code

```sh
mkdir -p ~/.claude/skills
ln -s "$(pwd)/skills/rhel10-docs" ~/.claude/skills/rhel10-docs
```

Restart Claude Code (or start a new session) and verify with the `/skills`
command; `rhel10-docs` should be listed.

To install for one project only, symlink into that project's
`.claude/skills/` instead of `~/.claude/skills/`:

```sh
ln -s /absolute/path/to/ict257/skills/rhel10-docs <your-project>/.claude/skills/rhel10-docs
```

---

## Antigravity (agy)

```sh
mkdir -p ~/.gemini/config/skills
ln -s "$(pwd)/skills/rhel10-docs" ~/.gemini/config/skills/rhel10-docs
```

Restart agy and confirm the skill appears in its skill list (or invoke it
with a sample prompt below).

---

## GitHub Copilot

Copilot loads skills from `.github/skills/` in each repository. Symlink
this checkout into every project where you want the skill:

```sh
cd <your-project>
mkdir -p .github/skills
ln -s /absolute/path/to/ict257/skills/rhel10-docs .github/skills/rhel10-docs
```

Commit the symlink and it works for every collaborator automatically, but
only if their checkout sits at the same absolute path as yours. If it does
not, the symlink is broken on their machine; each collaborator then
re-creates it with the command above, using their own clone path. Do not
fall back to copying the folder; a copy freezes the skill and loses the
docs index (see the warning above). Always symlink.

VS Code and GitHub Copilot CLI both honor `.github/skills/`.

---

## Codex

Codex CLI does not use a skills directory; it reads instructions from
`AGENTS.md`. Two options:

**Option A: per-project (recommended for coursework).** In each project
where you want the skill, add a line to the project's `AGENTS.md`:

```markdown
## RHEL 10 documentation search
When I ask about RHEL 10, Red Hat docs, or docs.redhat.com, follow the
rules in <ABSOLUTE_PATH_TO_ict257>/skills/rhel10-docs/SKILL.md:
search only docs.redhat.com RHEL 10 documentation and cite every claim.
```

**Option B: global.** Append the same block to `~/.codex/AGENTS.md` so
it applies in every Codex session.

---

## Renaming the skill

You can rename the skill to whatever you like, for example `redhat-docs`
or `my-rhel10`. Rename **both** the installed directory (the symlink for
Claude Code, Antigravity and Copilot installs) and the `name:` line at
the top of `SKILL.md`, and keep the two identical:

```sh
mv ~/.claude/skills/rhel10-docs ~/.claude/skills/redhat-docs
```

```yaml
---
name: redhat-docs
---
```

Notes by install type:

- **Claude Code / Antigravity / Copilot**: the skill is invoked and listed
  by the `name:` field, so that is the line that matters. Rename the
  symlink (not this checkout's directory), and keep the symlink name
  matching the `name:` line.
- **Codex**: you point at the file, so change the heading in your
  `AGENTS.md` block, and the path if you moved the file. Nothing inside
  `SKILL.md` needs to change for Codex, but renaming both anyway keeps
  the skill consistent wherever you install it.

Avoid spaces and uppercase in the name; letters, digits, and hyphens are
safe everywhere.

---

## Verify the install

In any tool, ask:

> Check Red Hat docs: what replaced iptables in RHEL 10?

A correct install produces an answer that (a) names the RHEL 10
replacement, and (b) includes a link to the exact docs.redhat.com page.
If the tool answers from general knowledge with no citation, the skill
is not loaded; recheck the paths above.

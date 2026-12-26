---
name: rhel10-docs
description: "Search official Red Hat documentation for Red Hat Enterprise Linux 10 (RHEL 10), answering with exact citations from docs.redhat.com. Use when the prompt involves triggers such as \"check Red Hat docs\", \"RHEL 10 docs\", \"what do Red Hat docs say\", \"look up RHEL documentation\", \"is X supported in RHEL 10\", \"what replaced X in RHEL 10\", \"docs.redhat.com\", \"official guidance on RHEL\".
---

# RHEL 10 documentation search

Answer questions about Red Hat Enterprise Linux 10 using only official Red
Hat documentation, with a citation for every claim.

## Scope

- Search **only** `https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/`.
- RHEL 8 and RHEL 9 documentation is out of scope. If a user asks about those
  versions, say so and answer from the RHEL 10 page only.
- Never answer from generic Linux knowledge (Debian, Ubuntu, Arch wikis) when
  a Red Hat page can answer it.

## How to search (two-stage)

1. **Stage 1 - consult the local index first.** This repo carries a
   generated map of the whole RHEL 10 docs tree (3547 pages):
   - `skills/rhel10-docs/references/structure.md` - every page: category, title, slug
   - `skills/rhel10-docs/references/toc.json` - the same, machine-readable
   - `alt-index/keywords.md` - term -> page slugs (zero singletons)
   - `alt-index/ideas.md` - topic clusters grouped by docs category

   Grep these to locate the exact page slug for the question
   (for example `grep -i selinux alt-index/keywords.md`). Absence from the
   index never means absence from the docs; fall through to stage 2.
2. **Stage 2 - fetch the located page.** Web fetch tools are often refused
   with 403 by the CDN. When that happens, fetch with plain `curl` and
   **no custom User-Agent**: spoofed browser agents are rejected, while
   curl's own agent is served the full server-rendered page.

   ```bash
   curl -s "https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/<page-slug>" -o /tmp/page.html
   ```

3. Red Hat pages are 1-3 MB of HTML including site navigation. Never
   paste a full page into your answer. Strip the tags and locate the
   relevant section by its heading, quoting only that:

   ```bash
   python3 -I -c "
   import re, html
   t = open('/tmp/page.html').read()
   t = html.unescape(re.sub(r'<[^>]+>', ' ', t))
   t = re.sub(r'\s+', ' ', t)
   i = t.find('<heading text>')
   print(t[i:i+1500])
   "
   ```

4. Page URLs follow `/en/documentation/red_hat_enterprise_linux/10/<slug>`,
   for example `secure-using_and_configuring_firewalld`. Old-style
   `/html/...` URLs redirect. Prefer the specific guide's page over
   search-result summaries.

## Maintaining the index

The index is static. Rebuild it whenever Red Hat revises the docs, and
cite the underlying page, never the index, as the source of a claim:

```bash
python3 skills/rhel10-docs/tools/build_structure.py
python3 ~/code/skills-plumbing/tools/check_alt_index.py --alt-index alt-index
```

## Answering rules

- **Cite everything.** Every factual claim, package name, parameter, path,
  or limit carries an inline markdown link to the exact doc page or anchor.
- **Quote syntax verbatim.** Commands, config keys, and file paths (for
  example `/etc/dnf/dnf.conf`, `systemctl`, `nft`) must match the docs
  character-for-character.
- **Preview is not GA.** If a feature is marked Technology Preview or
  Developer Preview, label it as preview in the answer.
- **Silence is "not documented".** If the RHEL 10 documentation does not
  cover a feature or command, say it is not documented. Do not guess.

## Sample prompts

1. /rhel10-docs What is the difference between `systemctl mask` and `systemctl disable`?
2. /rhel10-docs How do I set a static IPv4 address and DNS server with `nmcli`, and which connection file does it write?
3. /rhel10-docs How do I make the journal persist across reboots, and which file sets the size limit?
4. /rhel10-docs How do I change an SELinux port label so a service can bind to a non-default port, and how do I verify the change survives a reboot?
5. /rhel10-docs How do I add a new partition to a volume group and extend an XFS logical volume without unmounting it, and how do I confirm the growth took effect?
6. /rhel10-docs I removed the wrong logical volume and wiped its volume group by mistake. How do I restore the LVM metadata from the automatic backup, recreate the volume group and logical volumes, reactivate them, remount the file systems, and verify the setup survives a reboot?
7. /rhel10-docs What replaced iptables, and how do I open a port for a service with `firewall-cmd` so the rule is permanent rather than runtime only?
8. /rhel10-docs How do I boot the system into the rescue target and reset the root password from there?

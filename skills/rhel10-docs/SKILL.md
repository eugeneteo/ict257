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

1. **Stage 1 - consult the local index first.** The ict257 checkout
   carries a generated map of the whole RHEL 10 docs tree:
   - `<ict257-repo>/skills/rhel10-docs/references/structure.md` - every page: category, title, slug
   - `<ict257-repo>/skills/rhel10-docs/references/toc.json` - the same, machine-readable
   - `<ict257-repo>/alt-index/keywords.md` - term -> page slugs (zero singletons)
   - `<ict257-repo>/alt-index/ideas.md` - topic clusters grouped by docs category

   These paths resolve inside the ict257 checkout (a symlinked install
   reads this checkout directly). If the skill folder was copied outside
   the checkout, skip stage 1 and use the host's web search instead.
   Grep the index to locate the exact page slug for the question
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
- **Only cite what you fetched.** Never invent, guess, or recall a page
  title, slug, URL, or section heading from memory. Every citation must
  point to a page you fetched and read in this session, and the claim must
  come from that page's text. If the fetch failed, say so instead of citing.
- **If you do not know, say so.** If the fetched pages do not answer the
  question, reply "this is not documented in the RHEL 10 documentation"
  and stop. Never fill gaps from general Linux knowledge, other distros'
  behaviour, or your training memory - even if you are confident. A
  confident guess is a confabulation.
- **Ground every command.** Quote commands, config keys, and file paths
  (for example `/etc/dnf/dnf.conf`, `systemctl`, `nft`) verbatim from the
  fetched page text, character for character. Never reconstruct syntax.
- **Preview is not GA.** If a feature is marked Technology Preview or
  Developer Preview, label it as preview in the answer.
- **Silence is "not documented".** If the RHEL 10 documentation does not
  cover a feature or command, say it is not documented. Do not guess.
- **The index is an address book, never a source.** Cite the fetched
  docs page, never `structure.md`, `toc.json`, or `alt-index/`.

## Sample prompts

1. /rhel10-docs How do I start and stop a systemd unit, and how do I check the status of a system service?
2. /rhel10-docs How do I set a static IPv4 address and DNS server with `nmcli`, and which connection file does it write?
3. /rhel10-docs How do I configure persistent logging with the journald RHEL system role?
4. /rhel10-docs How do I manage SELinux network port labels with the `selinux` RHEL system role?
5. /rhel10-docs A web service on my server fails to start and bind to port 8080. Walk me through the diagnosis: read the AVC denial from the audit log with `ausearch`, decide whether SELinux caused it, apply the correct SELinux port label so the service can bind, and verify the fix survives a reboot?
6. /rhel10-docs How do I add a new partition to a volume group and extend an XFS logical volume without unmounting it, and how do I confirm the growth took effect?
7. /rhel10-docs I removed the wrong logical volume and wiped its volume group by mistake. How do I restore the LVM metadata from the automatic backup, recreate the volume group and logical volumes, reactivate them, remount the file systems, and verify the setup survives a reboot?
8. /rhel10-docs What replaced iptables, and how do I open a port for a service with `firewall-cmd` so the rule is permanent rather than runtime only?
9. /rhel10-docs My server fails to boot to the graphical target. When and how should I use rescue mode, emergency mode, or a changed default target? Show me `systemctl rescue`, switching targets with `systemctl isolate`, and setting the default target for the next boots. Which of these asks for the root password when the system boots into it?
10. /rhel10-docs Review the course curriculum in this repository against the RHEL 10 documentation: which topics are not covered in the RHCSA course?

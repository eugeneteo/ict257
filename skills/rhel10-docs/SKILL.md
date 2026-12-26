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

## How to search

1. Use the host's web search to find the page on `docs.redhat.com`. Web
   fetch tools are often refused with 403 by the CDN. When that happens,
   fetch with plain `curl` and **no custom User-Agent**: spoofed browser
   agents are rejected, while curl's own agent is served the full
   server-rendered page.

   ```bash
   curl -s "https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/<page-slug>" -o /tmp/page.html
   ```

2. Red Hat pages are 1-3 MB of HTML including site navigation. Never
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

3. Page URLs follow `/en/documentation/red_hat_enterprise_linux/10/<slug>`,
   for example `secure-using_and_configuring_firewalld`. Old-style
   `/html/...` URLs redirect. Prefer the specific guide's page over
   search-result summaries.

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

1. /rhel10-docs What replaced iptables, and which service owns the rules now?
2. /rhel10-docs How do I add a new partition to a volume group and extend an XFS logical volume without unmounting it, and how do I confirm the growth took effect?
3. /rhel10-docs How do I make the journal persist across reboots, and which file sets the size limit?
4. /rhel10-docs How do I change an SELinux port label so a service can bind to a non-default port, and how do I verify the change survives a reboot?
5. /rhel10-docs How do I boot the system into the rescue target and reset the root password from there?
6. /rhel10-docs What is the difference between `systemctl mask` and `systemctl disable`?
7. /rhel10-docs How do I open a port for a service with `firewall-cmd`, and how do I prove the rule is permanent rather than runtime only?
8. /rhel10-docs How do I set a static IPv4 address and DNS server with `nmcli`, and which connection file does it write?
9. /rhel10-docs How do I run a rootless Podman container that starts at boot under a regular user?
10. /rhel10-docs How do I build a bootable RHEL 10 image with image mode and install it with `bootc`?

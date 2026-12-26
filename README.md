# ICT257: Red Hat System Administration

Use these materials to prepare for the ICT257 Red Hat System Administration course at Singapore University of Social Sciences (SUSS). The course teaches Red Hat Enterprise Linux 10 and covers the RHCSA (EX200) exam objectives.

## Contents

| Path | What is in it |
| --- | --- |
| [`objectives.md`](objectives.md) | RHCSA (EX200) exam objectives with stable IDs |
| [`coverage.md`](coverage.md) | How RH124 and RH134 cover each objective |
| [`lessons.md`](lessons.md) | Fourteen weeks of teaching, ending with a revision walkthrough, followed by the exam |
| [`examples/`](examples/) | Teaching examples and lab exercises for specific chapters |
| [`skills/rhel10-docs/`](skills/rhel10-docs/) | A skill that makes your AI assistant answer RHEL 10 questions from Red Hat docs only. See [`INSTALL.md`](skills/rhel10-docs/INSTALL.md) to install it in Claude Code, Antigravity, Codex, or GitHub Copilot. Example prompts are in [Ask your AI assistant](#ask-your-ai-assistant) |
| [`pairings.md`](pairings.md) | Commands to pair and forms that survive a reboot |
| [`readings.md`](readings.md) | Readings for each week with exam tips |
| [`resources.md`](resources.md) | Resources for preparing beyond the courseware |
| [`planner/`](planner/) | A study planner with revision dates |
| [`exam-day.md`](exam-day.md) | What the exam environment is like on the day |
| [`practice.md`](practice.md) | **Optional** practice challenges with [`hints.md`](hints.md) |

## Ask your AI assistant

The [`skills/rhel10-docs/`](skills/rhel10-docs/) skill makes your AI assistant answer RHEL 10 questions from official Red Hat documentation only, with a citation for every claim. See [`INSTALL.md`](skills/rhel10-docs/INSTALL.md) to install it. Ask it things like:

1. "Check Red Hat docs — what replaced iptables in RHEL 10, and which service owns the rules?" (week 12, RHCSA 8.4/10.1)
2. "Per Red Hat docs, how do I add a new partition to a volume group and extend an XFS logical volume without unmounting it on RHEL 10?" (week 11, RHCSA 5.3/6.4)
3. "Per Red Hat docs, how do I make the journal persist across reboots on RHEL 10, and which file sets the size limit?" (week 9, RHCSA 4.8)
4. "Per Red Hat docs, how do I change an SELinux port label so a service can bind to a non-default port, and make it survive a reboot?" (week 10, RHCSA 10.7)
5. "Per Red Hat docs, how do I boot a RHEL 10 system into the rescue target and reset the root password from there?" (week 12, RHCSA 4.2/4.3)
6. "Check Red Hat docs — what is the difference between `systemctl mask` and `systemctl disable` on RHEL 10?" (week 6, RHCSA 7.2)
7. "Per Red Hat docs, how do I open a port for a service with `firewall-cmd` so the change survives reboot?" (week 12, RHCSA 8.4/10.1)
8. "Per Red Hat docs, how do I set a static IPv4 address and DNS server with `nmcli`, and which connection file does it write?" (week 7, RHCSA 8.1/8.2)
9. "Per Red Hat docs, how do I run a rootless Podman container that starts at boot under a regular user?" (week 14, RH134 chapter 17)
10. "Find official Red Hat documentation for building a bootable RHEL 10 image with image mode and installing it with `bootc`." (week 14, RH134 chapter 18)

The exam has no internet and no AI. Use these to learn, not to rehearse for the day.


## Get the material

Clone the repository to download all course materials:

```bash
git clone https://github.com/eugeneteo/ict257.git
cd ict257
```

Update your copy periodically to receive changes:

```bash
git pull
```

## Add your own notes

Store your personal notes in `my-notes/`. Git ignores this folder, so your notes stay local and `git pull` never overwrites them.

Do not edit the provided files. If you edit a file that also receives an update, `git pull` stops to protect your changes.

## Use semester snapshots

Git tags mark semester snapshots. To list all available tags:

```bash
git tag --list
```

To view the repository state at a specific tag:

```bash
git checkout TAG
```

To return to the current version:

```bash
git switch main
```



The [`skills/rhel10-docs/`](skills/rhel10-docs/) skill makes your AI assistant answer RHEL 10 questions from official Red Hat documentation only, with a citation for every claim. See [`INSTALL.md`](skills/rhel10-docs/INSTALL.md) to install it. Ask it things like:

1. "Check Red Hat docs — what replaced iptables in RHEL 10, and which service owns the rules?" (week 12, RHCSA 8.4/10.1)
2. "Per Red Hat docs, how do I add a new partition to a volume group and extend an XFS logical volume without unmounting it on RHEL 10?" (week 11, RHCSA 5.3/6.4)
3. "Per Red Hat docs, how do I make the journal persist across reboots on RHEL 10, and which file sets the size limit?" (week 9, RHCSA 4.8)
4. "Per Red Hat docs, how do I change an SELinux port label so a service can bind to a non-default port, and make it survive a reboot?" (week 10, RHCSA 10.7)
5. "Per Red Hat docs, how do I boot a RHEL 10 system into the rescue target and reset the root password from there?" (week 12, RHCSA 4.2/4.3)
6. "Check Red Hat docs — what is the difference between `systemctl mask` and `systemctl disable` on RHEL 10?" (week 6, RHCSA 7.2)
7. "Per Red Hat docs, how do I open a port for a service with `firewall-cmd` so the change survives reboot?" (week 12, RHCSA 8.4/10.1)
8. "Per Red Hat docs, how do I set a static IPv4 address and DNS server with `nmcli`, and which connection file does it write?" (week 7, RHCSA 8.1/8.2)
9. "Per Red Hat docs, how do I run a rootless Podman container that starts at boot under a regular user?" (week 14, RH134 chapter 17)
10. "Find official Red Hat documentation for building a bootable RHEL 10 image with image mode and installing it with `bootc`." (week 14, RH134 chapter 18)

The exam has no internet and no AI. Use these to learn, not to rehearse for the day.

## License

The writing in this repository is licensed under [CC BY-SA 4.0](LICENSE). You may use, modify, and share it as long as you provide attribution and share any derivative works under the same licence. The [`skills/rhel10-docs/`](skills/rhel10-docs/) skill is an exception. Its GPL-3.0 license text lives at [`skills/rhel10-docs/LICENSE`](skills/rhel10-docs/LICENSE), and that license also covers the repository's scripts (`.githooks/` and `planner/build.py`).

Red Hat's exam objectives and quoted text belong to Red Hat and appear here with attribution and links to the source. Red Hat, RHCSA, and the certification names are Red Hat trademarks.

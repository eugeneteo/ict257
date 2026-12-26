# ICT257: Red Hat System Administration

Use these materials to prepare for the ICT257 Red Hat System Administration course at Singapore University of Social Sciences (SUSS). The course teaches Red Hat Enterprise Linux 10 and covers the RHCSA (EX200) exam objectives.

## Contents

| Path | What is in it |
| --- | --- |
| [`objectives.md`](objectives.md) | RHCSA (EX200) exam objectives with stable IDs |
| [`coverage.md`](coverage.md) | How RH124 and RH134 cover each objective |
| [`lessons.md`](lessons.md) | Fourteen weeks of teaching, ending with a revision walkthrough, followed by the exam |
| [`examples/`](examples/) | Teaching examples and lab exercises for specific chapters, including [sample answers](examples/ai-answer-sample.md) produced with the AI skill |
| [`skills/rhel10-docs/`](skills/rhel10-docs/) | A skill that makes your AI assistant answer RHEL 10 questions from Red Hat docs only. See [`INSTALL.md`](skills/rhel10-docs/INSTALL.md) to install it in Claude Code, Antigravity, Codex, or GitHub Copilot. Example prompts are in [Ask your AI assistant](#ask-your-ai-assistant) |
| [`pairings.md`](pairings.md) | Commands to pair and forms that survive a reboot |
| [`readings.md`](readings.md) | Readings for each week with exam tips |
| [`resources.md`](resources.md) | Resources for preparing beyond the courseware |
| [`planner/`](planner/) | A study planner with revision dates |
| [`exam-day.md`](exam-day.md) | What the exam environment is like on the day |
| [`practice.md`](practice.md) | **Optional** practice challenges with [`hints.md`](hints.md) |

## Ask your AI assistant

The [`skills/rhel10-docs/`](skills/rhel10-docs/) skill makes your AI assistant answer RHEL 10 questions from official Red Hat documentation only, with a citation for every claim. See [`INSTALL.md`](skills/rhel10-docs/INSTALL.md) to install it. Install it first, then start each prompt with `/rhel10-docs` as in the table. Copy the whole prompt. To see the answer format before you install, read [three sample answers](examples/ai-answer-sample.md): a storage recovery drill, a curriculum review, and a boot repair walkthrough. The rows follow the teaching weeks. The Week column tells you when to try each one, and the Practises column names the exam objective it serves; the last row is optional.

| Example Prompt | Week | Practises |
| --- | --- | --- |
| /rhel10-docs How do I start and stop a systemd unit, and how do I check the status of a system service? | 6 | RHCSA 7.2 |
| /rhel10-docs How do I set a static IPv4 address and DNS server with `nmcli`, and which connection file does it write? | 7 | RHCSA 8.1/8.2 |
| /rhel10-docs How do I configure persistent logging with the journald RHEL system role? | 9 | RHCSA 4.8 |
| /rhel10-docs How do I manage SELinux network port labels with the `selinux` RHEL system role, and how do I verify the port label survives a reboot? | 10 | RHCSA 10.7 |
| /rhel10-docs A web service on my server fails to start and bind to port 8080. Walk me through the diagnosis: read the AVC denial from the audit log with `ausearch`, decide whether SELinux caused it, apply the correct SELinux port label so the service can bind, and verify the fix survives a reboot? | 10 | RHCSA 10.4/10.5/10.7, 4.7 |
| /rhel10-docs How do I add a new partition to a volume group and extend an XFS logical volume without unmounting it, and how do I confirm the growth took effect? | 11 | RHCSA 5.3/6.4 |
| [/rhel10-docs I removed the wrong logical volume and wiped its volume group by mistake. How do I restore the LVM metadata from the automatic backup, recreate the volume group and logical volumes, reactivate them, remount the file systems, and verify the setup survives a reboot?](examples/ai-answer-sample.md) | 11 | RHCSA 5.3/6.4 |
| /rhel10-docs What replaced iptables, and how do I open a port for a service with `firewall-cmd` so the rule is permanent rather than runtime only? | 12 | RHCSA 8.4/10.1 |
| [/rhel10-docs My server fails to boot to the graphical target. When and how should I use rescue mode, emergency mode, or a changed default target? Show me `systemctl rescue`, switching targets with `systemctl isolate`, and setting the default target for the next boots. Which of these asks for the root password when the system boots into it?](examples/ai-answer-sample-2.md) | 12 | RHCSA 4.2/4.3, 7.3 |
| [/rhel10-docs Review this course against the RHEL 10 documentation: which topics are not covered in the RHCSA course?](examples/ai-answer-sample-3.md) | any (optional) | curriculum review |

**The exam has no internet and no AI.** Use these to learn the material while you study. You will not have them on the day.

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

## License

The writing in this repository is licensed under [CC BY-SA 4.0](LICENSE). You may use, modify, and share it as long as you provide attribution and share any derivative works under the same licence. The [`skills/rhel10-docs/`](skills/rhel10-docs/) skill is an exception. Its GPL-3.0 licence text lives at [`skills/rhel10-docs/LICENSE`](skills/rhel10-docs/LICENSE), and that license also covers the repository's scripts (`.githooks/` and `planner/build.py`).

Red Hat's exam objectives and quoted text belong to Red Hat and appear here with attribution and links to the source. Red Hat, RHCSA, and the certification names are Red Hat trademarks.

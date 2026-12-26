# A second sample: rescue, emergency, and targets

A sample answer produced with the [`skills/rhel10-docs/`](../skills/rhel10-docs/) skill,
captured in December 2025. Your answer will differ in wording; the format
does not: every claim cites an official Red Hat page fetched during the
session, and commands are quoted verbatim.

The prompt (row 9 of the [README table](../README.md#ask-your-ai-assistant)):

> /rhel10-docs My RHEL 10 server fails to boot to the graphical target. When and how should I use rescue mode, emergency mode, or a changed default target? Show me `systemctl rescue`, switching targets with `systemctl isolate`, and setting the default target for the next boots.

The answer:

## When to use which

- **Rescue mode** is the repair environment: "To troubleshoot or repair
  the system, you can boot into the rescue mode to enter a single-user
  environment. This happens when the system fails to reach a later target
  and the existing booting process fails." In rescue mode, "the system
  mounts local file systems and starts required services. It does not
  activate network interfaces." ([Boot to rescue mode](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/administer-booting_to_rescue_mode))
- **Targets and the emergency shell**: "By selecting or changing systemd
  targets, you define and control selective services and units starting
  during the boot process. You can also view the current default, switch
  targets, or access the emergency shell prompt as needed."
  ([Temporarily change the current target](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/administer-changing_the_current_target))
- **The default target** decides what the machine boots into; "during the
  boot process, the system initializes the default `systemd` target to
  which `default.target` points", and that link lives at
  `/etc/systemd/system/default.target`. ([Change the default target for
  booting a system](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/administer-changing_the_default_target_to_boot_into))

If the graphical target is the thing that fails, the docs' own flow is:
drop to a lower target to repair, then set the good default back before
rebooting.

## How to enter rescue mode

```bash
# systemctl rescue
```

which broadcasts "The system is going down to rescue mode NOW!" and, per
the docs, "is similar to `systemctl isolate rescue.target`"
([Boot to rescue mode](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/administer-booting_to_rescue_mode)).

## How to switch targets in the current session

```bash
$ systemctl list-units --type target
# systemctl isolate <name>.target
```

for example `# systemctl isolate multi-user.target`
([Temporarily change the current target](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/administer-changing_the_current_target)).

## How to change what the next boots use

```bash
# systemctl get-default
# systemctl set-default <name>.target
# systemctl set-default multi-user.target
```

which reports `Removed /etc/systemd/system/default.target` and `Created
symlink /etc/systemd/system/default.target -> /usr/lib/systemd/system/multi-user.target`.
Optionally switch immediately with `# systemctl isolate default.target`,
then verify with `# systemctl get-default` and reboot
([Change the default target for booting a system](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/administer-changing_the_default_target_to_boot_into)).

**A note on "single-user mode" from older material:** in these RHEL 10
pages, the single-user environment is rescue mode itself. For one-off
boot-entry changes the documented tool is `grubby` - for example
`# grubby --update-kernel=/boot/vmlinuz-$(uname -r) --args="<NEW_PARAMETER>"`
([Change kernel command-line parameters for a single boot
entry](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/administer-changing_kernel_command_line_parameters_for_a_single_boot_entry)).

Sources: [Boot to rescue
mode](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/administer-booting_to_rescue_mode)
· [Temporarily change the current
target](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/administer-changing_the_current_target)
· [Change the default target for booting a
system](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/administer-changing_the_default_target_to_boot_into)
· [Change kernel command-line parameters for a single boot
entry](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/administer-changing_kernel_command_line_parameters_for_a_single_boot_entry)

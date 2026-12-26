# What an answer from the skill looks like

A sample answer produced with the [`skills/rhel10-docs/`](../skills/rhel10-docs/) skill,
captured in December 2025. Your answer will differ in wording and in the
sections it quotes; the format does not change: every claim carries a
citation to an official Red Hat page, and commands are quoted verbatim.

The prompt was the volume group recovery drill from the
[README](../README.md#ask-your-ai-assistant):

> /rhel10-docs I removed the wrong logical volume and wiped its volume group by mistake. How do I restore the LVM metadata from the automatic backup, recreate the volume group and logical volumes, reactivate them, remount the file systems, and verify the setup survives a reboot?

The answer:

## 0. Warning first

Red Hat is explicit that this is dangerous territory: "These instructions
should be used with extreme caution. Use them only if you are familiar
with the implications of each command, the current layout of the volumes,
the layout that you need to achieve, and the contents of the backup
metadata file. These commands have the potential to corrupt data."
([Repairing a disk with damaged LVM headers and metadata using the pvcreate
and the vgcfgrestore commands](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/storage-repairing_a_disk_with_damaged_lvm_headers_and_metadata_using_the_pvcreate_and_the_vgcfgrestore_commands))

## 1. Collect what you need

The procedure requires four pieces of information ([source](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/storage-repairing_a_disk_with_damaged_lvm_headers_and_metadata_using_the_pvcreate_and_the_vgcfgrestore_commands)):

- The UUID of the lost PV: run `# pvs -o+uuid`
- `metadata-file`: the most recent metadata backup for the VG, which LVM
  keeps automatically at `/etc/lvm/backup/<vg-name>`
- `<vg-name>` and the `<disk>` (for example `/dev/sdb`). The docs warn:
  "Be certain this is the correct disk, or seek help, otherwise following
  these steps may lead to data loss."

## 2. Recreate the PV headers

```bash
# pvcreate --restorefile <metadata-file> --uuid <UUID> <disk>
```

Optionally verify the headers: `# pvck --dump headers <disk>`.

## 3. Restore the VG metadata and reactivate

```bash
# vgcfgrestore --file <metadata-file> <vg-name>
```

Optionally verify: `# pvck --dump metadata <disk>`.

Then activate the logical volumes
([Activate logical volumes](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/storage-activating_logical_volumes)):

```bash
# lvs -o lv_name,vg_name,lv_path
# lvchange --activate y VolumeGroupName/LogicalVolumeName
```

and confirm each one: "Verify that the LV is active:
`# lvdisplay VolumeGroupName/LogicalVolumeName`" (check the `LV Status`
line in its output).

## 4. Remount and verify

- Check the volume group as a whole: the recovery page's "Results" section
  says "To verify that the new physical volume is intact and the volume
  group is functioning correctly, check the output of the following
  command: `# vgs`".
- Remount the file systems from `/etc/fstab` with `# mount -a`.

Sources: [Repairing a disk with damaged LVM headers and metadata using the
pvcreate and the vgcfgrestore commands](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/storage-repairing_a_disk_with_damaged_lvm_headers_and_metadata_using_the_pvcreate_and_the_vgcfgrestore_commands)
· [Activate logical volumes](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/storage-activating_logical_volumes)
· [Mounting a file system](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/storage-mounting_a_file-system_system-design-guide)

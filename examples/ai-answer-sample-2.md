# A second sample: using the skill for curriculum review

A sample answer produced with the [`skills/rhel10-docs/`](../skills/rhel10-docs/) skill,
captured in December 2025. The prompt here is not one of the drills in the
[README](../README.md#ask-your-ai-assistant); it shows the skill reviewing
this course itself against the documentation. Your answer will differ in
wording; the format does not: every claim cites an official Red Hat page,
and every cited page was fetched during the session.

The prompt:

> /rhel10-docs review the ICT257 curriculum in this repo versus RHEL 10 documentation, what topics are not covered in the RHCSA course?

The answer:

## Scope of the course

Per `coverage.md` in the repository, ICT257 covers the full RHCSA (EX200)
objective set: essential tools, software management (RPM/Flatpak), shell
scripts, running systems (boot, targets, processes, tuning, journals,
services), local storage (partitions, LVM, file systems, NFS, autofs),
networking (`nmcli`, firewalld), users/groups/sudo, and security (SELinux
modes/contexts/booleans, SSH keys). The [Configure an Ethernet
connection](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/network-configuring_an_ethernet_connection)
page and the [Migrate from iptables to
nftables](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/secure-migrating_from_iptables_to_nftables)
guide illustrate the level: single-host administration tasks.

## Topics in the RHEL 10 documentation the course does not cover

The docs tree spans 16 categories (3,547 pages); the course touches mainly
Storage, Network, Administer (services/boot), and a slice of Secure.
Everything below has no RHCSA objective and no teaching week:

**Deploy - containers and virtualization (624 pages, none taught)**

- Container tools: [Overview of Skopeo, Buildah, and Podman in a
  container](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/deploy-overview_of_skopeo_buildah_and_podman_in_a_container)
  - the exam removed containers; the course teaches them only as optional
  practice challenges
- Image mode / bootc - the [bootc container virtualization
  kit](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/install-overview_of_the_bootc_container_virtualization_kit)
- Virtualization: [Overview of virtualization features support in RHEL
  10](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/deploy-overview_of_virtualization_features_support_in_rhel_10)

**Administer - server roles and clustering (626 pages, mostly untaught)**

- Web infrastructure: [Configuring the Apache HTTP web
  server](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/administer-configuring_apache_http_web_server)
- Databases (MariaDB, PostgreSQL), mail (Postfix/Dovecot), printing (CUPS)
- High availability: [Overview of the High Availability
  Add-On](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/administer-overview_of_high_availability)
  (Pacemaker)
- Management tooling: [Get started with the RHEL web
  console](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/administer-getting_started_with_the_rhel_web_console),
  and RHEL System Roles (Ansible automation), which appear in the docs as
  the preferred way to automate nearly everything the course does by hand

**Secure - beyond SELinux and firewalld (258 pages, the course covers a
fraction)**

- System-wide crypto policies: [Manage system-wide cryptographic
  policies](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/secure-manage_system_wide_cryptographic_policies)
- FIPS mode: [Federal Information Processing Standards 140 and FIPS
  mode](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/secure-federal_information_processing_standards_140_and_fips_mode)
- The Audit daemon, USBGuard intrusion prevention
  ([secure-usbguard](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/secure-usbguard)),
  NBDE, and smart cards

**Integrate and Upgrade (36 pages, untaught)**

- Identity Management / IdM domain join and SSSD, for example configuring
  SSO for the [RHEL web console in the IdM
  domain](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/administer-configuring_sso_authentication_for_the_rhel_web_console_in_the_idm_domain)
- In-place upgrades: [Upgrade to RHEL 10 by using Ansible
  roles](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/upgrade-upgrading_to_rhel_10_by_using_ansible_roles)

**Observe, Optimize, Develop (448 pages, thin coverage)**

- The course teaches `tuned` profiles (RHCSA-4.6) but not Performance
  Co-Pilot, Grafana, or system-role-based metrics: [Configuring Performance
  Co-Pilot by using the metrics RHEL system
  role](https://docs.redhat.com/en/documentation/red_hat_enterprise_linux/10/administer-configuring_performance_co_pilot_by_using_the_metrics_rhel_system_role)
- Kernel tuning, `tuna`, IRQ balancing (Optimize); RPM packaging and
  gcc-toolset (Develop)

**Two honest caveats:** `coverage.md` itself records two internal gaps -
RHCSA-1.11 (the `info` command and `/usr/share/doc`) and RHCSA-6.1
(creating VFAT file systems) are objectives the courseware only partially
teaches. And these topic clusters are not RHCSA exam objectives; they are
the next steps the documentation maps out beyond the exam, which is what
[`resources.md`](../resources.md) is for.

Sources: every page above was fetched with HTTP 200 from docs.redhat.com
during the session; the category counts come from the repository's docs
index, used only as an address book.

<h1 align="center">Kaustubh Darade</h1>

<p align="center">
  Developer in Pune. Python on Linux, mostly packaging and storage tooling.
</p>

<p align="center">
  <img alt="Python" src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white">
  <img alt="Fedora" src="https://img.shields.io/badge/Fedora-51A2DA?style=for-the-badge&logo=fedora&logoColor=white">
  <img alt="Ansible" src="https://img.shields.io/badge/Ansible-EE0000?style=for-the-badge&logo=ansible&logoColor=white">
  <img alt="Ceph" src="https://img.shields.io/badge/Ceph-EF5C55?style=for-the-badge&logo=ceph&logoColor=white">
  <img alt="Git" src="https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white">
</p>

just a person who got into oss after having great experience with fedora after switching from windows to linux

## What I'm working on

| Status | Project | Change |
| --- | --- | --- |
| ![](https://img.shields.io/github/pulls/detail/state/ceph/ceph/75491?label=) | [ceph/ceph#75491](https://github.com/ceph/ceph/pull/75491) | `ceph-volume raw list` no longer loses every OSD when `show-label` crashes on one of them. |
| ![](https://img.shields.io/github/pulls/detail/state/ceph/ceph/75243?label=) | [ceph/ceph#75243](https://github.com/ceph/ceph/pull/75243) | `ceph-volume raw prepare --no-mon-dmcrypt-key`, so monitors don't keep a copy of a dm-crypt key that lives in an external KMS. Also fixes a few older raw prepare and activate bugs. |
| ![](https://img.shields.io/github/pulls/detail/state/packit/ogr/1025?label=) | [packit/ogr#1025](https://github.com/packit/ogr/pull/1025) | `GitlabProject.who_can_merge_pr()` returned everyone with Developer access, even where only Maintainers can merge. It now reads branch protection. Fixes #952. |
| ![](https://img.shields.io/github/pulls/detail/state/packit/packit/2768?label=) | [packit/packit#2768](https://github.com/packit/packit/pull/2768) | PRs that Packit opens in Fedora dist-git now say whether merging will trigger a Koji build and a Bodhi update. |
| ![](https://img.shields.io/github/pulls/detail/state/packit/packit-service/3232?label=) | [packit/packit-service#3232](https://github.com/packit/packit-service/pull/3232) | Follow-up to #2768 that passes the full package config to `PackitAPI`. |
| ![](https://img.shields.io/github/pulls/detail/state/packit/deployment/721?label=) | [packit/deployment#721](https://github.com/packit/deployment/pull/721) | Replaces black with ruff and drops the prettier hook that kept failing CI. Fixes #677. |

## Merged

| Status | Project | Change |
| --- | --- | --- |
| ![](https://img.shields.io/badge/-merged-8250df) | [freexian-team/debusine!3553](https://salsa.debian.org/freexian-team/debusine/-/merge_requests/3553) | `debian_pipeline` now rejects a `debian:upload` that also contains binary packages, and lists the binary architectures it found, instead of silently rebuilding them. Source-only uploads behave as before. Closes #969. |
| ![](https://img.shields.io/github/pulls/detail/state/packit/packit/2771?label=) | [packit/packit#2771](https://github.com/packit/packit/pull/2771) | `Status.get_downstream_prs()` crashed with a `TypeError` on Forgejo projects, whose `get_pr_list()` returns an iterable instead of a list. Fixed with `itertools.islice`, plus four tests. Closes #2764. |

The status badges update on their own. [All my PRs](https://github.com/search?q=author%3AKaustubh18111+type%3Apr&type=pullrequests) are on GitHub search if you want the full list.

## Tools

Python, Django, pre-commit and ruff, Ansible, Koji and Bodhi, the GitHub and GitLab APIs.

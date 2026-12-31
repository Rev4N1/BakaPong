# BakaPong

Rooted kernel for the **Nothing Phone (2)** (Pong) on **LineageOS**, with [BakaSU](https://github.com/Baka-SU/BakaSU) root and [SUSFS](https://gitlab.com/simonpunk/susfs4ksu) hiding built in. Built entirely by GitHub Actions from the [LineageOS kernel source](https://github.com/LineageOS/android_kernel_nothing_sm8475).

## Features

- **[BakaSU](https://github.com/Baka-SU/BakaSU)**: kernel-level root (formerly ReSukiSU).
- **[SUSFS](https://gitlab.com/simonpunk/susfs4ksu)**: hides root from banking apps, games and integrity checks.
- **[AmneziaWG](https://docs.amnezia.org/documentation/amnezia-wg/)** (optional, off by default, not included in prebuilt releases): WireGuard with disguised packets, built into the kernel next to WireGuard when `amneziawg_support=true`. In the AmneziaWG app, *Settings → Use kernel module* (needs root) then runs tunnels in the kernel instead of userspace. Use [erophey7's fork](https://github.com/erophey7/amneziawg-android/releases/latest) for this: the official app fails with "Required tools unavailable" when a tunnel starts in kernel mode ([amneziawg-android#22](https://github.com/amnezia-vpn/amneziawg-android/issues/22), fixed in [#89](https://github.com/amnezia-vpn/amneziawg-android/pull/89), not merged yet).
- **[Droidspaces](https://github.com/ravindu644/DroidSpaces)**: run Linux distro containers (Ubuntu, Debian, Arch, NixOS…) directly on the phone. Off by default (enable `droidspaces_support`; kernels 5.4+), using the [Droidspaces-OSS](https://github.com/ravindu644/Droidspaces-OSS) GKI procedure so prebuilt vendor modules keep loading.
- **[BaseBandGuard](https://github.com/vc-teahouse/Baseband-guard)** (optional, off by default): stops apps and modules from touching critical partitions. It may bootloop together with BakaSU/SUSFS.

## Install

1. Download the zip for your LineageOS version from [Releases](../../releases):

   | Zip | LineageOS | Droidspaces |
   |---|---|---|
   | `BakaPong-LineageOS-23.2.zip` | 23.2 (Android 16) | |
   | `BakaPong-LineageOS-24.zip` | 24 (Android 17) | |
   | `BakaPong-LineageOS-24-DS.zip` | 24 (Android 17) | ✓ |

   All of them have BakaSU and SUSFS. The Droidspaces variant is built for the newest LineageOS only.
2. Boot into recovery (TWRP / OrangeFox).
3. Flash the zip and reboot.
4. Install the [BakaSU Manager](https://bakasu.org) to manage root.

> **Warning:** Back up your boot image first. The bootloader must be unlocked. Use at your own risk.

## Keep root after a LineageOS OTA

An OTA installs LineageOS's stock kernel into the other slot, so root is gone after the reboot. To keep it, flash BakaPong into that slot before rebooting:

1. Install the update in **Settings → System → Updater**, but don't reboot yet.
2. In BakaSU Manager, open **Install**, switch to the **Flash AnyKernel3** tab, tap **Flash AnyKernel3** and pick the BakaPong zip. In **Select Flash Slot**, choose the slot that is **not** preselected (the preselected one is the current slot). Don't use *Install to inactive slot (After OTA)* on the **LKM** tab: that is for LKM root, while BakaPong has root built into the kernel. The flash log shows `Target slot:` so you can check.
3. Reboot.

If you already rebooted without root, flash the zip from recovery instead. Only do this with the zip for the LineageOS version you are updating to: after a major LineageOS upgrade (23.2 to 24), switch to the 24 zip.

## Build it yourself

1. Fork this repo.
2. Go to **Actions** → **Test All Builds** (or **Build BakaPong Kernel** for custom inputs) → **Run workflow**.
3. Download the zip from the finished run. **Test All Builds** makes all three zips above.

Components follow their stable releases: BakaSU, AmneziaWG and Droidspaces-OSS are built from their latest release (looked up at build time and listed in the run summary), while SUSFS and AnyKernel3, which publish no current releases, come from their branch. The `bakasu_ref` input picks another BakaSU version (a tag, a commit, or `main` to test unreleased changes); `amneziawg_ref` does the same for AmneziaWG.

`amneziawg_support` (off by default) builds AmneziaWG in, from [amneziawg-linux-kernel-module](https://github.com/amnezia-vpn/amneziawg-linux-kernel-module); `amneziawg_ref` picks its version (empty = the latest version tag). `Scripts/add_amneziawg.sh` adds it as `drivers/net/amneziawg` and renames its `wg_*` symbols to `awg_*`, so it links next to the kernel's own WireGuard.

`droidspaces_support` (off by default) enables Droidspaces on kernels 5.4+: `Scripts/add_droidspaces.sh` applies the SYSVIPC/POSIX-MQUEUE kABI fixes from the latest Droidspaces-OSS release, plus a 5.10 fix that keeps stock anonymous device numbering (from [MiguVT/NP2_Kernel](https://github.com/MiguVT/NP2_Kernel)), following [Droidspaces-OSS](https://github.com/ravindu644/Droidspaces-OSS/blob/main/Documentation/Kernel-Configuration.md), `Scripts/build_kernel.sh` merges the container config options *last* so they win over the vendor fragments, and the build fails fast if a required option does not survive `olddefconfig`. `droidspaces_sysvipc_patch` selects the SYSVIPC kABI patch used on kernels below 6.12: if applying it fails in CI or the phone bootloops after flashing, try another variant from `.../kernel-patches/GKI/below-kernel-6.12/`. `droidspaces_resource_limits` (off by default, kABI-unsafe) adds the `--cpus` / `--pids-limit` cgroup options: enabling them can make prebuilt vendor modules reject the kernel, so only turn it on if you need CPU/process limits. Set `droidspaces_support=false` for kernels below 5.4 (the GKI procedure does not support them).

## Credits

- [MiguVT](https://github.com/MiguVT/NP2_Kernel): original NP² Kernel workflow this project is based on
- [BakaSU maintainers & contributors](https://github.com/Baka-SU/BakaSU)
- [simonpunk](https://gitlab.com/simonpunk/susfs4ksu) (SUSFS)
- [osm0sis](https://github.com/osm0sis) (AnyKernel3)
- [vc-teahouse & contributors](https://github.com/vc-teahouse/Baseband-guard) (BaseBandGuard)
- [Amnezia](https://github.com/amnezia-vpn/amneziawg-linux-kernel-module) (AmneziaWG)
- [ravindu644](https://github.com/ravindu644/DroidSpaces) & [Droidspaces-OSS](https://github.com/ravindu644/Droidspaces-OSS) (Droidspaces kernel procedure & kABI patches)

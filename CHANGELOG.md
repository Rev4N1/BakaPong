# Changelog

## v1.7.0 - LineageOS 24 (Dec.27 2026)

## New
- LineageOS 24 (Android 17, kernel 5.10.276) builds: `BakaPong-LineageOS-24` (base), `-24-AWG` (AmneziaWG) and `-24-DS` (Droidspaces). LineageOS 23.2 keeps a base build, `BakaPong-LineageOS-23.2`. The `-AWG-DS` combo is no longer built
- SUSFS applies to 5.10.276: `Scripts/susfs_compat.py` moves the `vfs_statx` error check that kernel added out of the SUSFS patch's way and back

## Changes
- BakaSU, AmneziaWG and Droidspaces-OSS now come from their latest stable release instead of `main` or a pinned commit; the run summary lists the versions used. Currently BakaSU v1.0.0, AmneziaWG v3.1.20261113-02 and Droidspaces-OSS v7.6.0
- SUSFS v2.4.0 at `8773d30` (latest `gki-android13-5.10`): syncs with upstream KernelSU and updates the symbol list
- Droidspaces on 5.10: mqueue and devtmpfs get anonymous device numbers above the boot-time range, so other pseudo filesystems keep their stock numbering (from [MiguVT/NP2_Kernel](https://github.com/MiguVT/NP2_Kernel))

## v1.6.0 - Keep root after OTA (Dec.10 2026)

## New
- Keep root after a LineageOS OTA: flash the zip to the inactive slot from the BakaSU Manager before rebooting (see the README). The flash log now prints the target slot

## Changes
- BakaSU `dca70ae` (latest `main`, version code 35307): busybox unzip fallback for AnyKernel3 flashing, keeps the SUSFS link, kernel cleanups
- SUSFS v2.4.0 at `787b6b6` (latest `gki-android13-5.10`): fixes a cred leak in sucompat, symbol and SELinux hiding fixes
- AmneziaWG v3.1.20261113-02 and Droidspaces-OSS `cdadb9e`: still the latest

## v1.5.0 - Android 17 (Nov.23 2026)

## Changes
- The zips install on Android 17: AnyKernel3 `supported.versions` is now `13 - 17` (thanks @s18445, #2)
- BakaSU `63ad1ea` (latest `main`, version code 35282)
- SUSFS v2.4.0 (`gki-android13-5.10` at `d480b31`), AmneziaWG v3.1.20261113-02 and Droidspaces-OSS `cdadb9e`: all still the latest

## v1.4.0 - Droidspaces (Nov.20 2026)

## New
- [Droidspaces](https://github.com/ravindu644/DroidSpaces) support (Linux distro containers), using the GKI procedure from [Droidspaces-OSS](https://github.com/ravindu644/Droidspaces-OSS) with its SYSVIPC/POSIX-MQUEUE kABI patches pinned to `cdadb9e` (thanks @s18445, #1)
- Four zips per release: `BakaPong-LineageOS` (base), `-AWG` (AmneziaWG), `-DS` (Droidspaces) and `-AWG-DS` (both). The plain `BakaPong-LineageOS.zip` no longer includes AmneziaWG
- `droidspaces_support` (default off), `droidspaces_sysvipc_patch` and `droidspaces_resource_limits` (default off, kABI-unsafe) workflow inputs

## Changes
- AmneziaWG v3.1.20261113-02 (rejects negative junk tag sizes, bounds aggregate junk spec size)
- BakaSU `7b65bde` (version code 35262), SUSFS v2.4.0
- actions/checkout v7

## v1.3.0 - Latest BakaSU (Nov.11 2026)

## Changes
- BakaSU is no longer pinned: builds use the latest `main` (tested with `548d1dd` and SUSFS v2.4.0). Set `bakasu_ref` to pin a version
- Merged upstream MiguVT/NP2_Kernel (arter97 removal, BakaSU renames)

## v1.2.0 - AmneziaWG (Oct.27 2026)

## New
- [AmneziaWG](https://github.com/amnezia-vpn/amneziawg-linux-kernel-module) built into the kernel (`CONFIG_AMNEZIAWG=y`), next to WireGuard. The AmneziaWG app can then use its kernel backend (*Settings → Use kernel module*, needs root)
- `amneziawg_support` (default on) and `amneziawg_ref` workflow inputs

## v1.1.0 - BakaSU update (Oct.27 2026)

## Changes
- BakaSU bumped to `d5e9e02` (v4.2.0-rc3+), which builds with SUSFS again; fixes the manager asking for a kernel update
- Releases now include the matching BakaSU Manager APK (arm64-v8a)

## Fixed
- `.config` debug artifact was always empty (hidden files are skipped by default)
- Node 20 deprecation warning: `actions/upload-artifact@v7`
- Runner pinned to `ubuntu-24.04` ahead of the `ubuntu-latest` move to 26.04

## v1.0.0 - BakaPong (Oct.18 2026)

## Changes
- Renamed the project to BakaPong; zips are now `BakaPong-<type>.zip`
- Switched root to [BakaSU](https://github.com/Baka-SU/BakaSU) (ReSukiSU was renamed upstream)
- BakaSU defaults to commit `5b76b88`, the last one that builds with SUSFS (BakaSU `main` blocks SUSFS builds for now)
- LineageOS only: dropped the NothingOSS and arter97 builds

## Fixed
- Workflow rejected by GitHub (`uses:` can't take an expression); artifact uploads now use `actions/upload-artifact@v5`
- Builds work on forks: token permissions reduced to `contents: read`
- A bad `bakasu_ref` now fails the build instead of silently using `main`

## New
- `bakasu_ref` input to choose a BakaSU tag or commit (`main` = latest)

## v3.0.5 - The architecture update (Jul.1 2026)

## New
- Better build all system on the workflow
- Improvements on anykernel3 script

## Changes
- Removed KPM Support (Dropped by BakaSU and the patching was tricky)

> Updates not listed here are because there wasn't changes on the workflow, only updated upstream.

## v3.0.4 - The BakaSU Improvement (May.1 2026)

### New
- Fully support KPM
- Made the workflow be able to build any GKI-based kernel, feel free to fork it for your own device/kernel. (Supports custom patches too in case your kernel requires themeeeeee, just put them in the `patches/your_device` folder and pass it to the workflow input)
- Added BaseBandGuard support, allowing to have root while preventing apps and modules touch critical files (Think it like an AppArmor for android).

### Fixed
- Root detection on some banking apps (e.g. Revolut) due to some manual hooks and configs.
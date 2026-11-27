# Firmware build and recovery

The build runs on Linux amd64 in the ESPHome 2025.9.3 image. The launcher pins its platform manifest and checks the immutable image ID for a locally restored copy. Both container backends mount source at `/config` and toolchain state at `/cache`. The fixed `SOURCE_DATE_EPOCH`, Python hash seed, and ESP-IDF reproducible-build setting keep compilation timestamps and generated inputs stable.

## Component provenance

The local `esphome/components/wavin_ahc9000` directory comes from heinekmadsen’s v3 project, tag `v0.1`, commit `b63b0d23ff09cf40371a77f5f80091ddac63649d`. The project applies its CC BY-NC-SA assumption to this prior art where upstream provides no license. The local change to `climate.py` validates physical output assignments. Board configuration, local room definitions, and build tooling live outside the component. [Upstream source at the vendored revision](https://github.com/heinekmadsen/esphome_wavinahc9000v3/tree/b63b0d23ff09cf40371a77f5f80091ddac63649d/esphome/components/wavin_ahc9000)

## Restore the release

Extract the archived source into an empty directory. The accompanying release files live outside Git. Verify their checksums in the release directory first. The factory image and verification inputs use a test key. Build with your own room map and key before installation.

```sh
(cd release && sha256sum -c SHA256SUMS)
mkdir bridge
tar -xf release/source.tar -C bridge
docker load -i release/esphome-image.tar
mkdir -p bridge/.build-tools/cache
tar --zstd -xf release/build-cache.tar.zst -C bridge/.build-tools/cache
cd bridge
```

Create the two local YAML files as described in the README. For an exact verification build, copy `../release/test-inputs/*.yaml` into the source directory instead.

```sh
WAVIN_OFFLINE=1 just check
WAVIN_OFFLINE=1 just build
sha256sum .esphome/build/wavin-bridge/.pioenvs/wavin-bridge/firmware.factory.bin
```

Docker runs with networking disabled when `WAVIN_OFFLINE=1`. On a Linux host with Bubblewrap, an unpacked copy of the same image can also run the recipes. Export the saved Docker archive with crane, create the cache mount point and use the root filesystem by absolute path.

```sh
mkdir -p .build-tools/rootfs
../release/crane export - - < ../release/esphome-image.tar | tar -xf - -C .build-tools/rootfs
mkdir -p .build-tools/rootfs/cache
export WAVIN_ROOTFS="$PWD/.build-tools/rootfs"
WAVIN_OFFLINE=1 just build
```

The cache contains third-party packages and the ESP-IDF Python environment with paths under `/cache`. Restore it intact. For subsequent USB installation run `just upload /dev/ttyUSB0` from the directory where the firmware was built.

## Build manifest

The release includes `manifests/versions.txt`, SHA-256 lists for resolved package files and original downloads, and an aggregate checksum for each release file. The IDF dependency lock pins Espressif mDNS 1.8.2. ESPHome clears that lock during first-time code generation, so the build recipe installs it between generation and compilation. The restored cache supplies the matching managed component source.

The archived `just` executable is version 1.43.0 for Linux amd64. From the extracted source directory, use `../release/just` anywhere these instructions use `just` if needed. Preserve the entire release directory for recovery.

## Verified build

On 2026-11-25 the example room map and archived test key produced identical 570,016-byte factory images from an online build and a fresh build in a separate directory using the restored cache and an isolated network namespace. Both used the pinned image through Bubblewrap. The board has yet to be flashed or tested on the Wavin bus.

| Artifact | SHA-256 |
| --- | --- |
| Example factory firmware | `7b857fd10729e9e6f706eaaab03fc042042582705a2c1259f62b49861f4bd394` |
| ESPHome image archive | `3473a5a44327c4db04349c7136cd3ea4285325987315dbe92430b01403cd7a77` |
| Toolchain and source cache | `444f3321d65f54e13651eeafecd49bdf5350d62cdcbb3238475462e32dff25df` |

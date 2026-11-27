# Firmware build and recovery

The build runs on Linux amd64 in the ESPHome 2025.9.3 image. The launcher pins its platform manifest and checks the immutable image ID for a locally restored copy. Rootless Podman mounts source at `/config` and toolchain state at `/cache`. The fixed `SOURCE_DATE_EPOCH`, Python hash seed, and ESP-IDF reproducible-build setting keep compilation timestamps and generated inputs stable.

## Component provenance

The local `esphome/components/wavin_ahc9000` directory comes from heinekmadsen’s v3 project, tag `v0.1`, commit `b63b0d23ff09cf40371a77f5f80091ddac63649d`. The project applies its CC BY-NC-SA assumption to this prior art where upstream provides no license. The local change to `climate.py` validates physical output assignments. Board configuration, local room definitions, and build tooling live outside the component. [Upstream source at the vendored revision](https://github.com/heinekmadsen/esphome_wavinahc9000v3/tree/b63b0d23ff09cf40371a77f5f80091ddac63649d/esphome/components/wavin_ahc9000)

## Restore the release

Run `just restore` from the current checkout with the release files in `release/`. The recipe verifies their checksums, loads the image into your Podman store, and extracts the toolchain into `.build-tools/cache`. To restore a clean cache alongside an existing one, set `WAVIN_CACHE` to a fresh path for restore and subsequent builds.

Run `just init`, configure your rooms, then run `just check` and `just build`. For an exact comparison to the archived firmware, use the YAML files from `release/test-inputs/` in a separate checkout. Compare the SHA-256 of `.esphome/build/wavin-bridge/.pioenvs/wavin-bridge/firmware.factory.bin` to the recorded example below. Use a private key for installation.

## Online bootstrap

For a checkout without release archives, `WAVIN_OFFLINE=0 just build` explicitly allows Podman to fetch the pinned image and ESPHome to populate the toolchain cache. Run `just init` first. The verified archive is the reference for the exact historical dependency set.

## Build manifest

The release includes `manifests/versions.txt`, SHA-256 lists for resolved package files and original downloads, and an aggregate checksum for each release file. The IDF dependency lock pins Espressif mDNS 1.8.2. ESPHome clears that lock during first-time code generation, so the build recipe installs it between generation and compilation. The restored cache supplies the matching managed component source.

The archived `just` executable is version 1.43.0 for Linux amd64. It can be installed on your PATH. Preserve the entire release directory for recovery.

## Verified build

On 2026-11-25 the example room map and archived test key produced identical 570,016-byte factory images from an online build and a fresh build in a separate directory using the restored cache and an isolated network namespace. Both used the pinned image through Bubblewrap. The board has yet to be flashed or tested on the Wavin bus.

| Artifact | SHA-256 |
| --- | --- |
| Example factory firmware | `7b857fd10729e9e6f706eaaab03fc042042582705a2c1259f62b49861f4bd394` |
| ESPHome image archive | `3473a5a44327c4db04349c7136cd3ea4285325987315dbe92430b01403cd7a77` |
| Toolchain and source cache | `444f3321d65f54e13651eeafecd49bdf5350d62cdcbb3238475462e32dff25df` |

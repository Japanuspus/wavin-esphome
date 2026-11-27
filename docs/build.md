# Building after a configuration change

Run `just bootstrap` once on a Linux x86-64 host. It fetches the pinned ESPHome 2025.9.3 image and populates the ESP-IDF and PlatformIO toolchain cache. Rootless Podman mounts the project at `/config` and the cache at `/cache`. The Wavin component is included in the repository. The ESP-IDF dependency lock pins Espressif mDNS 1.8.2.

After editing `rooms.yaml` or `wavin.yaml`, run `just check` and `just build`. Both use the local image and cached toolchain with networking disabled. Keep the Podman image and `.build-tools/cache/` for future builds. If either is missing or a configuration change introduces a dependency that is absent from the cache, run `just bootstrap` again while online. Fetching missing packages depends on upstream availability.

## Component provenance

The local `esphome/components/wavin_ahc9000` directory comes from heinekmadsen’s v3 project, tag `v0.1`, commit `b63b0d23ff09cf40371a77f5f80091ddac63649d`. The project applies its CC BY-NC-SA assumption to this prior art where upstream provides no license. The local change to `climate.py` validates physical output assignments. Board configuration, local room definitions, and build tooling live outside the component. [Upstream source at the vendored revision](https://github.com/heinekmadsen/esphome_wavinahc9000v3/tree/b63b0d23ff09cf40371a77f5f80091ddac63649d/esphome/components/wavin_ahc9000)

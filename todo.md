## TODO

- Test USB upload on the ESPlan v2.1 using the installation room map and a private API key. Verify Ethernet pairing and Wavin channel readings on hardware.

## DONE

- Implemented the [firmware build and USB upload recipes](README.md) and verified an [offline, byte-identical rebuild](docs/build.md).

### Download key reference material pdfs to reference folder
External Docs/figures linked in espplan and wavin docs. Update internal refs to point to local copies.
Also, update lists of external files to be md bullet lists.


### Implementation plan
To be delivered as `plan.md`. Should not include upload testing but anticipate that next step is upload testing.
- Target ESPHome
- Assume all prior art with missing licenses is CC BY-NC-SA
- Download or reimplement: all code outside frameworks should have local copy.
- Firmware must be build/uploaded with no coordination with home assistant except key/secrets as needed
  - Any config must be input directly based on known hardware config
  - Verify that this is possible: by knowing what actuators are on which phyiscal output channels and which thermostats/sensors are controlling those, it is possible to construct a working config/naming setup?
  - plan should include example of how config should be input.
- support for floor temp sensor not needed

Completed in [the reference archive](reference/SOURCES.md) and [the implementation plan](plan.md).

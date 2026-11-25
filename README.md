# Wavin AHC 9000 bridge

Home Assistant integration for a Wavin AHC 9000 (Jablotron AC-116) using a LaskaKit ESPlan v2.1 RS485-to-Ethernet board. 

When installed, the board is powered by the RS485 port on the Wavin and communicates with Home Assistant via wired ethernet.
This repo provides a justfile for building and flashing an implementation to the ESPlan board:

## Installing firmware to ESPlan board

Connect board to local computer via USB, then connect and upload as follows:

```
just <TODO>
just <TODO>
```

## Connecting ESPlan board to the Wavin system

The ESPlan board is connected to either of the RJ45 connectors on the Wavin via a modified ethernet patch cable.
The cable should be cut and connected to the ESPlan screw terminals as follows:

<TODO>


## Integrating with Home Assistant

<TODO>



## Documentation
- `docs`: Implementation documentation 
- `reference`: Reference material on hardware and prior art

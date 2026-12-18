# CMOS Design — Transistor-Level Circuit Design, Characterization and Physical Verification

Two circuits in 45 nm CMOS demonstrate a progression from a ten-transistor combinational cell with a physically verified layout to a hierarchical four-register generator characterized for sequential timing and output swing.

| Case study | Architecture | Key results from the reports |
| --- | --- | --- |
| [CMOS 2-to-1 multiplexer](projects/cmos-multiplexer/README.md) | Static CMOS compound gate, restoring inverting output | 20.50 ps mean reported propagation delay · 635.6 nW average supply power · 13.03 aJ PDP · PVS DRC 0 violations in 562 checks · LVS MATCH |
| [PRBS-4 generator](projects/prbs-generator/README.md) | Four positive-edge transmission-gate DFFs, XOR feedback from Q2 and Q3 | 15-bit sequence at 500 MHz · 2.94 GHz reported full-swing point · ~3.33 GHz reported functional point · 4.80 GHz nominal timing estimate |

## Design objectives

Verify selected-data polarity and nominal switching performance before carrying the multiplexer through custom layout and physical verification. For the PRBS generator, verify the sequence at nominal clock rate, characterize the feedback timing budget and use the clock sweep to assess how the loaded output behaves at higher rates.

**Technology and tools** · gpdk045, 1 V nominal supply, Cadence Virtuoso and ADE, Spectre for the PRBS transient, Layout XL and PVS for the multiplexer.

![Reconstructed workflow from schematic to layout or timing characterization](assets/diagrams/methodology.svg)

![Reconstructed multiplexer layout showing gate ordering and diffusion rows](assets/diagrams/mux-layout.svg)

Additional drawings show the [mux transistor schematic](assets/diagrams/mux-networks.svg) and [PRBS schematic hierarchy](assets/diagrams/prbs-architecture.svg). The illustrations are reconstructed from the documented circuits.

## Engineering capability matrix

| Activity | Multiplexer | PRBS-4 |
| --- | --- | --- |
| Transistor-level schematic | Complementary pull-up/pull-down and select inverter | Transmission-gate DFFs and NAND-based XOR |
| Schematic transient and functional check | All eight input combinations at 1 fF | 15-bit output cycle at 10 fF |
| Timing characterization | Selected data path delay and output slew | Loaded clock-to-Q, XOR delay and standalone setup |
| Power characterization | Average supply power and PDP | Unreported |
| Operating limit analysis | Single documented stimulus and load | Clock-period sweep and nominal critical-path calculation |
| Layout and physical verification | Custom layout, PVS DRC and LVS | Unreported |
| Parasitic extraction and post-layout simulation | Unverified | Unverified |

The multiplexer report uses mixed propagation marker definitions. The PRBS sweep's full-swing label uses an isolated-high criterion of at least 0.90 V. Read the [measurement methodology](docs/measurement-methodology.md) and [source limitations](docs/limitations.md) before comparing these values with other designs.

## Repository guide

- [Design methodology](docs/design-methodology.md) describes the shared schematic and verification workflow.
- [Multiplexer case study](projects/cmos-multiplexer/README.md) covers topology, timing, power, Euler ordering, layout and PVS results.
- [PRBS case study](projects/prbs-generator/README.md) covers the register architecture, functional evidence and timing budget. The [clock sweep CSV](projects/prbs-generator/frequency-sweep/clock-sweep.csv) records the plotted periods and source-supported observations.

## Reproduce the functional model

Use Python 3.9+ with the standard library, from the repository root.

```sh
python scripts/prbs_reference.py --seed 1111
python scripts/prbs_reference.py --seed 0000
python scripts/verify_prbs.py
```


### Post-Layout Parasitic Extraction (PEX)

Performed RC parasitic extraction on the AOI 2-to-1 MUX layout using Cadence Quantus (QRC/PVS), generating the `av_extracted` cell view. Reused the pre-layout transient testbench to evaluate post-layout behavior in Cadence ADE Explorer.

**Pre-layout vs. Post-layout Results**

| Metric | Pre-layout | Post-layout | Change |
|---|---:|---:|---:|
| Average propagation delay | 20.20 ps | 30.96 ps | +53.27% |
| Dynamic power | 858.7 nW | 1.261 µW | +46.85% |

**Key Observations**
- Extracted parasitic resistance and capacitance increase the effective RC delay.
- Post-layout simulation reveals the impact of physical interconnect parasitics on circuit performance.
- The extracted view enables a more realistic evaluation than schematic-level simulation.

**Individual Contribution:** Performed Quantus RC extraction, generated the `av_extracted` view, and conducted post-layout transient simulation.


The model advances the documented register recurrence and checks every seed. Circuit measurements remain dependent on the reported EDA runs, PDK and testbenches. The repository documents the available evidence and provides schematic illustrations and a supplementary functional model.

## Attribution

Both designs and their EDA measurements originate in collaborative academic engineering work. Contributions are attributed collectively to the original teams. This portfolio documents and cross-checks the supplied work without assigning individual circuit-design or verification tasks to specific contributors.

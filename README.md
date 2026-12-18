# CMOS Design — Transistor-Level Circuit Design, Characterization and Physical Verification

This repository documents two 45 nm CMOS case studies: a ten-transistor combinational multiplexer carried through custom layout and physical verification, and a hierarchical four-register PRBS-4 generator characterized for sequential timing and output swing. It also includes an additional, individually performed RC parasitic-extraction and post-layout simulation study of the AOI multiplexer.

| Case study | Architecture | Key results reported in the case-study reports |
| --- | --- | --- |
| [CMOS 2-to-1 multiplexer](projects/cmos-multiplexer/README.md) | Static CMOS compound gate with a restoring inverting output | 20.50 ps mean reported propagation delay · 635.6 nW average supply power · 13.03 aJ PDP · PVS DRC: 0 violations across 562 checks · LVS MATCH |
| [PRBS-4 generator](projects/prbs-generator/README.md) | Four positive-edge transmission-gate DFFs with XOR feedback from Q2 and Q3 | 15-bit sequence at 500 MHz · 2.94 GHz at the reported isolated-high criterion (≥0.90 V) · approximately 3.33 GHz reported functional point · 4.80 GHz nominal timing estimate

## Design objectives

For the multiplexer, the objective was to verify selected-data polarity and nominal switching performance, then carry the AOI implementation through custom layout, physical verification, parasitic extraction, and post-layout transient simulation.

For the PRBS-4 generator, the objective was to verify the expected sequence at its nominal clock rate, characterize the feedback timing budget, and use a clock-period sweep to assess loaded output behavior at higher operating rates.

**Technology and tools:** gpdk045, 1 V nominal supply, Cadence Virtuoso, ADE/ADE Explorer, Spectre, Layout XL, Cadence PVS (DRC/LVS), and Cadence Quantus (RC parasitic extraction). ADE Explorer and Spectre were used for the documented MUX post-layout transient simulation; ADE/Spectre was also used for PRBS-4 transient characterization.

## Design illustrations

![Reconstructed workflow from schematic to layout and timing characterization](assets/diagrams/methodology.svg)

![Reconstructed multiplexer layout showing gate ordering and diffusion rows](assets/diagrams/mux-layout.svg)

Additional drawings show the [multiplexer transistor networks](assets/diagrams/mux-networks.svg) and [PRBS schematic hierarchy](assets/diagrams/prbs-architecture.svg).

These illustrations are reconstructed from the documented circuits. They are intended to explain the design and are not exported Cadence design databases.

## Engineering capability matrix

| Activity | Multiplexer | PRBS-4 |
| --- | --- | --- |
| Transistor-level schematic | Complementary pull-up/pull-down networks and select inverter | Transmission-gate DFFs and NAND-based XOR |
| Schematic transient and functional check | All eight input combinations with a 1 fF load | 15-bit output cycle with a 10 fF load |
| Timing characterization | Selected-data path delay and output slew | Loaded clock-to-Q, XOR delay, and standalone setup time |
| Power characterization | Average supply power and PDP | Not reported |
| Operating-limit analysis | Documented stimulus and load condition | Clock-period sweep and nominal critical-path calculation |
| Layout and physical verification | Custom layout, PVS DRC, and LVS | Not reported |
| Parasitic extraction and post-layout simulation | Quantus RC extraction, `av_extracted` view generation, and post-layout transient simulation | Not reported |

The multiplexer report uses mixed propagation-marker definitions. For the PRBS-4 frequency sweep, the reported 2.94 GHz point satisfies an isolated-high output criterion of at least 0.90 V. This criterion should not be interpreted as a general guarantee of full-swing operation under all conditions.

Refer to the [measurement methodology](docs/measurement-methodology.md) and [source limitations](docs/limitations.md) before comparing the reported values with other designs.

## AOI multiplexer: RC extraction and post-layout simulation

**Individual contribution:** I independently performed RC parasitic extraction on the AOI 2-to-1 multiplexer layout using Cadence Quantus, generated the `av_extracted` cell view, and conducted post-layout transient simulation in Cadence ADE Explorer.

The pre-layout transient testbench and measurement expressions were reused for the post-layout run to provide a corresponding basis for comparison.

### Extracted layout view

![AOI multiplexer av_extracted view](assets/images/av_extracted.png)

*Quantus RC-extracted cell view generated from the AOI multiplexer layout.*

### Post-layout transient simulation

![AOI multiplexer post-layout transient waveform](assets/images/post-layout-waveform.png)

*Post-layout transient simulation performed using the extracted view in Cadence ADE Explorer.*

### Pre-layout versus post-layout results

| Metric | Pre-layout (`schematic`) | Post-layout (`av_extracted`) | Change |
| --- | ---: | ---: | ---: |
| Average propagation delay | 20.20 ps | 30.96 ps | +53.27% |
| Dynamic power | 858.7 nW | 1.261 µW | +46.85% |

**Key observations**

- The extracted view includes layout-related parasitic resistance and capacitance, introducing additional RC effects compared with the schematic-only simulation.
- Under the reported test conditions, average propagation delay increased by 53.27% after parasitic extraction.
- The reported dynamic power increased by 46.85% in the post-layout run. This is an observation from the documented comparison, rather than a general conclusion applicable to every operating condition.

**Measurement note:** The pre-layout values in this PEX comparison (20.20 ps average propagation delay and 858.7 nW dynamic power) come from a separate report-specific transient run. They are not the same measurement set as the multiplexer case-study summary above (20.50 ps mean propagation delay, 635.6 nW average supply power, and 13.03 aJ PDP).

In particular, average supply power and dynamic power are distinct reported quantities. The values should only be compared within their respective measurement contexts. Refer to the [measurement methodology](docs/measurement-methodology.md) and [source limitations](docs/limitations.md) for further details.

## Repository guide

- [Design methodology](docs/design-methodology.md) describes the schematic design and verification workflow.
- [Measurement methodology](docs/measurement-methodology.md) explains the reported measurement definitions and comparison caveats.
- [Source limitations](docs/limitations.md) records the boundaries of the available source material and reproducibility evidence.
- [Multiplexer case study](projects/cmos-multiplexer/README.md) covers topology, timing, power, Euler ordering, layout, PVS verification, and the reported results.
- [PRBS-4 case study](projects/prbs-generator/README.md) covers the register architecture, functional evidence, and timing budget.
- The [clock-sweep CSV](projects/prbs-generator/frequency-sweep/clock-sweep.csv) records the plotted periods and source-supported observations.

## Reproduce the functional model

The supplemental PRBS reference model requires Python 3.9 or later and uses only the Python standard library.

Run the following commands from the repository root:

```sh
python scripts/prbs_reference.py --seed 1111
python scripts/prbs_reference.py --seed 0000
python scripts/verify_prbs.py
```

The model advances the documented register recurrence and checks every seed. It serves as a functional reference model; it does not reproduce transistor-level behavior or rerun the Cadence measurements.

The circuit-level measurements remain dependent on the documented EDA runs, PDK, and simulation testbenches.

## Reproducibility and source limitations

This repository documents the available reports, reconstructed circuit illustrations, and a supplementary functional model.

It does not distribute the gpdk045 PDK, foundry or technology files, Cadence design databases, physical verification rule decks, or proprietary extracted-design databases.

The reported analog and physical-design measurements should be interpreted as results from the documented EDA runs, not as independently reproducible results from the Python reference model.

The documented PEX comparison represents the reported extraction and simulation setup. It should not be interpreted as complete process-voltage-temperature (PVT) characterization, exhaustive corner coverage, or production-level physical sign-off.

The PRBS-4 sweep's reported 2.94 GHz point uses an isolated-high criterion of at least 0.90 V. This criterion should not be interpreted as a general guarantee of rail-to-rail operation.

## Attribution

The original multiplexer and PRBS-4 designs, together with their baseline EDA measurements, originate from collaborative academic engineering work. Contributions to the original circuit-design, layout, and PRBS activities are attributed collectively to the original teams; this repository does not reassign those tasks to individual contributors.

The individually performed AOI multiplexer RC extraction and post-layout transient simulation are documented separately in the section above.

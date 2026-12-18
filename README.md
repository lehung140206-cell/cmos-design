# CMOS Design — Transistor-Level Circuit Design, Characterization and Physical Verification

This repository documents two 45 nm CMOS case studies: a ten-transistor combinational multiplexer carried through custom layout and physical verification, and a hierarchical four-register PRBS-4 generator characterized for sequential timing and output swing. It also documents an additional, individually performed RC parasitic-extraction and post-layout simulation exercise for the AOI multiplexer.

| Case study | Architecture | Key results reported in the case-study reports |
| --- | --- | --- |
| [CMOS 2-to-1 multiplexer](projects/cmos-multiplexer/README.md) | Static CMOS compound gate with a restoring inverting output | 20.50 ps mean reported propagation delay · 635.6 nW average supply power · 13.03 aJ PDP · PVS DRC: 0 violations across 562 checks · LVS MATCH |
| [PRBS-4 generator](projects/prbs-generator/README.md) | Four positive-edge transmission-gate DFFs with XOR feedback from Q2 and Q3 | 15-bit sequence at 500 MHz · 2.94 GHz reported full-swing point · approximately 3.33 GHz reported functional point · 4.80 GHz nominal timing estimate |

## Design objectives

For the multiplexer, verify selected-data polarity and nominal switching performance, then carry the AOI implementation through custom layout, physical verification, parasitic extraction, and post-layout transient simulation. For the PRBS-4 generator, verify the sequence at its nominal clock rate, characterize the feedback timing budget, and use a clock-period sweep to assess the loaded output at higher operating rates.

**Technology and tools:** gpdk045, 1 V nominal supply, Cadence Virtuoso, ADE/ADE Explorer, Spectre, Layout XL, PVS, and Cadence Quantus (QRC/PVS RC extraction) for the documented multiplexer workflows; ADE/Spectre transient simulation for the PRBS-4 generator.

## Design illustrations

![Reconstructed workflow from schematic to layout and timing characterization](assets/diagrams/methodology.svg)

![Reconstructed multiplexer layout showing gate ordering and diffusion rows](assets/diagrams/mux-layout.svg)

Additional drawings show the [multiplexer transistor networks](assets/diagrams/mux-networks.svg) and [PRBS schematic hierarchy](assets/diagrams/prbs-architecture.svg). These illustrations are reconstructed from the documented circuits; they are not exported Cadence design databases.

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

The multiplexer report uses mixed propagation-marker definitions. The PRBS-4 sweep's full-swing label uses an isolated-high criterion of at least 0.90 V. See the [measurement methodology](docs/measurement-methodology.md) and [source limitations](docs/limitations.md) before comparing the reported values with other designs.

## AOI multiplexer post-layout parasitic extraction

**Individual contribution:** I independently performed RC parasitic extraction on the AOI 2-to-1 multiplexer layout using Cadence Quantus (QRC/PVS), generated the `av_extracted` cell view, and ran post-layout transient simulation in Cadence ADE Explorer. The pre-layout transient testbench and measurement expressions were reused for the post-layout run.

### Pre-layout versus post-layout results

| Metric | Pre-layout (`schematic`) | Post-layout (`av_extracted`) | Change |
| --- | ---: | ---: | ---: |
| Average propagation delay | 20.20 ps | 30.96 ps | +53.27% |
| Dynamic power | 858.7 nW | 1.261 µW | +46.85% |

**Key observations**

- The extracted interconnect and device parasitics increase the effective resistance-capacitance (RC) effects seen by the circuit.
- In this reported comparison, average propagation delay increased by 53.27% after extraction.
- Dynamic power increased by 46.85% in the post-layout run, reflecting the different effective capacitance and transient behavior of the extracted circuit.

**Measurement note:** The pre-layout values in this PEX comparison (20.20 ps and 858.7 nW dynamic power) are from a separate report-specific transient run. They are not the same measurement set as the multiplexer case-study summary above (20.50 ps, 635.6 nW average supply power, and 13.03 aJ PDP). In particular, average supply power and dynamic power are distinct reported quantities. Use each result only with its stated measurement context; see the [measurement methodology](docs/measurement-methodology.md) and [source limitations](docs/limitations.md).

## Repository guide

- [Design methodology](docs/design-methodology.md) describes the schematic and verification workflow.
- [Measurement methodology](docs/measurement-methodology.md) explains the reported measurement definitions and comparison caveats.
- [Source limitations](docs/limitations.md) records the boundaries of the available source material and reproducibility evidence.
- [Multiplexer case study](projects/cmos-multiplexer/README.md) covers topology, timing, power, Euler ordering, layout, PVS verification, and the reported results.
- [PRBS-4 case study](projects/prbs-generator/README.md) covers the register architecture, functional evidence, and timing budget. The [clock-sweep CSV](projects/prbs-generator/frequency-sweep/clock-sweep.csv) records the plotted periods and source-supported observations.

## Reproduce the functional model

The supplemental PRBS reference model requires Python 3.9 or later and uses the standard library. Run these commands from the repository root:

```sh
python scripts/prbs_reference.py --seed 1111
python scripts/prbs_reference.py --seed 0000
python scripts/verify_prbs.py
```

The model advances the documented register recurrence and checks every seed. It is a functional reference model; it does not reproduce transistor-level behavior or rerun the Cadence measurements. Circuit measurements remain dependent on the documented EDA runs, PDK, and testbenches.

## Reproducibility and source limitations

This portfolio documents the available reports, reconstructed circuit illustrations, and a supplementary functional model. It does not distribute the gpdk045 PDK, foundry or technology files, Cadence databases, rule decks, or proprietary extracted-design databases. The reported analog and physical-design measurements should be interpreted as results from the documented runs, not as independently reproducible results from the Python model.

## Attribution

The original multiplexer and PRBS-4 designs, together with their baseline EDA measurements, originate from collaborative academic engineering work. Contributions to the original circuit-design, layout, and PRBS activities are attributed collectively to the original teams; this repository does not reassign those tasks to individual contributors.

**Individual contribution — AOI multiplexer PEX:** I independently performed the Quantus RC extraction, generated the `av_extracted` cell view, reused the pre-layout transient testbench in ADE Explorer, and conducted the corresponding post-layout transient simulation. The PEX comparison and its measurements are documented in the section above.

### Extracted Layout View

![AOI multiplexer av_extracted view](assets/images/av-extracted.png)

*Quantus RC-extracted cell view generated from the AOI multiplexer layout.*

### Post-Layout Transient Simulation

![AOI multiplexer post-layout transient waveform](assets/images/post-layout-waveform.png)

*Post-layout transient simulation performed using the extracted view in Cadence ADE Explorer.*

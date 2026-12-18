# CMOS 2-to-1 multiplexer

A ten-transistor restoring compound gate selects and inverts one of two inputs. The documented flow extends from a transistor schematic and capacitive-load characterization to a custom Virtuoso Layout XL cell checked in PVS.

![Reconstructed multiplexer architecture](../../assets/diagrams/mux-architecture.svg)

## Circuit and truth table

`Y = NOT((S AND D1) OR (S_bar AND D0))`, where a two-transistor CMOS inverter generates S_bar internally. The symbol exposes S, D0, D1, Y, VDD and GND.

| S | D0 | D1 | Y |
| ---: | ---: | ---: | ---: |
| 0 | 0 | 0 | 1 |
| 0 | 0 | 1 | 1 |
| 0 | 1 | 0 | 0 |
| 0 | 1 | 1 | 0 |
| 1 | 0 | 0 | 1 |
| 1 | 0 | 1 | 0 |
| 1 | 1 | 0 | 1 |
| 1 | 1 | 1 | 0 |

![Reconstructed pull-up and pull-down networks](../../assets/diagrams/mux-networks.svg)

The NMOS pull-down has two parallel series branches gated by (S_bar, D0) and (D1, S). Its dual PMOS pull-up has a VDD-side parallel pair (S, D1) in series with a Y-side parallel pair (S_bar, D0). When S is high, the S NMOS and S_bar PMOS conduct and D1 controls Y as an inverter. When S is low, the complementary pair conducts and D0 controls Y. This topology restores the output to the rails and permits diffusion sharing. It requires select inversion and produces inverted data. An extra output inverter would restore true polarity at the cost of an additional stage. A transmission-gate selector is an alternative architecture and was not implemented.

The 45 nm gpdk045 schematic uses pmos1v_lvt and nmos1v_lvt cells with g45p1lvt and g45n1lvt models. Each of the eight compound-gate devices is 120 nm wide. Both select inverter devices are 240 nm wide. All have L = 45 nm and multiplicity one.

## Transient verification

The testbench uses a 1 V supply, 1 fF load and three independent 0–1 V pulses with 1 ps rise and fall. The ADE Maestro settings are TTNT, 25 °C and gpdk045.scs, with a 20 ns transient window.

| Input | High width | Period |
| --- | ---: | ---: |
| S | 4 ns | 8 ns |
| D0 | 2 ns | 4 ns |
| D1 | 1 ns | 2 ns |

The settled (S, D0, D1) tuples in the first 8 ns are 111, 110, 101, 100, 011, 010, 001, 000. The plotted Y follows 0, 1, 0, 1, 0, 0, 1, 1 in those intervals and the stimulus then repeats. This verifies the inversion and both select branches at near-rail levels. The DC discussion in the report is a circuit argument. The supplied simulation evidence is transient.

## Timing and power

| Source measurement | Reported marker voltages | Result |
| --- | --- | ---: |
| Y rise | 100.42 → 909.42 mV | 60.19 ps |
| Y fall | 1.01 V → 102.12 mV | 42.57 ps |
| D1 → Y rising delay | 100.42 → 497.60 mV | 22.65 ps |
| D1 → Y falling delay | 897.83 → 501.23 mV | 17.75 ps |
| D1 mean | Mean of both edges | 20.20 ps |
| D0 → Y rising delay | 102.15 → 500.26 mV | 26.00 ps |
| D0 → Y falling delay | 897.23 → 493.30 mV | 15.60 ps |
| D0 mean | Mean of both edges | 20.80 ps |
| Overall mean | Mean of both paths | 20.50 ps |
| Average supply power | Magnitude at 1 V | 635.6 nW |
| Power-delay product | Average power × overall mean delay | 13.03 aJ |

Slew measures the time Y spends crossing a voltage band. Propagation delay measures the offset between a sensitized input edge and its corresponding output edge. Y rises on a falling selected-data edge. The prose specifies 10–90% slew and 50%–50% propagation. The table lists a 1.01 V fall-start marker and 10%/90%-like input markers in the delay rows. The transient plot gives an undefined scalar E12 of 65.0924 ps with no mapping to the timing table. These values retain the report's definitions and should be compared only with measurements using matching thresholds.

The ADE calculator applied `average(IT("/V0/PLUS")*1)` and returned −635.6 nW by its current direction convention. The report uses its magnitude. Independently, 635.6 nW × 20.50 ps = 13,029.8 zJ = 13.0298 aJ = 0.0130298 fJ. This PDP is an energy-dimensioned figure of merit under the stated stimulus. Energy per switching event would require integration over a defined event.

## Layout and verification

![Reconstructed layout and diffusion sharing](../../assets/diagrams/mux-layout.svg)

An Euler graph treats electrical nodes as vertices and transistor gate labels as edges. The report lists S, S_bar, D0, D1 for both networks. Its stick diagram uses the cyclic rotation D1, S, S_bar, D0. In stick order the PMOS diffusion walk is P → VDD → P → Y → P and the NMOS walk is GND → N1 → Y → N0 → GND, where P is the shared PMOS node and N0 and N1 are branch nodes. Shared junctions between neighboring gates avoid unnecessary diffusion breaks. Repeated nets on distinct segments need explicit ties.

The annotated Layout XL view reads inverter first, then compound-gate columns S, D1, net2 (S_bar), D0. The prose lists S, net2, D1, D0. The annotated order also supports the same vertex walks, with the first two edges swapped. PMOS devices sit in the upper N-well tied to VDD. NMOS devices sit in the lower P-substrate tied to VSS. Gate columns cross the active rows. Routing links net2 to the complementary-select gates and joins the pull-up and pull-down at Y. The source specifies Metal2 I/O pins and Metal3 supply pins.

| Cadence PVS check | Result in the report |
| --- | --- |
| DRC | 562 rule checks, 0 violations |
| LVS | MATCH, empty ERC results, clean device/net extraction |

The LVS extraction result supports a device and connectivity comparison. Layout dimensions and cell area are not reported.

A separate, individually performed Quantus RC extraction and post-layout transient simulation of the AOI multiplexer is documented in the [root README](../../README.md). The underlying extracted database, extraction setup, and raw waveform data are not included, so the PEX comparison cannot be independently reproduced from this repository.

The available evidence does not establish complete PVT coverage or production-level physical sign-off.

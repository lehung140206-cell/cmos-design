# PRBS-4 generator

Four rising-edge D flip-flops and one XOR form a Fibonacci linear feedback shift register (LFSR). The design uses a hierarchical schematic in gpdk045, with transient functional verification, a feedback-path timing estimate and a period sweep.

## Architecture and reference sequence

![Reconstructed PRBS system](../../assets/diagrams/prbs-architecture.svg)

The integrated schematic wires Q0 to D1, Q1 to D2 and Q2 to D3. Q2 and Q3 feed an XOR that drives D0, and OUTPUT is Q3.

```text
(Q0, Q1, Q2, Q3)[k+1] = (Q2 XOR Q3, Q0, Q1, Q2)[k]
y[k] = Q3[k]
y[k+4] = y[k+1] XOR y[k]
```

The characteristic polynomial in this convention is x⁴ + x + 1. Its reciprocal, x⁴ + x³ + 1, expresses the delay-polynomial convention. Starting at `1111` and reading Q3 before the first update yields `111100010011010`. A 15-clock cycle visits all nonzero states, with eight ones, seven zeros and eight cyclic transitions. Every nonzero seed gives a rotation. Because XOR(0, 0) = 0, `0000` is an absorbing state.

## Hierarchical implementation

Each DFF uses master and slave transmission-gate latches, with four complementary CMOS transmission gates, four latch inverters and one clock inverter. The pass devices shown are 120 nm wide and 45 nm long, using nmos1v_lvt and pmos1v_lvt in a 1 V gpdk045 design. The report identifies a 240 nm PMOS in the output inverter. The DFF symbol exposes D, CLK, Q, VDD and GND.

| Clock condition | Master latch | Slave latch |
| --- | --- | --- |
| Low | Input path samples D | Feedback loop holds Q |
| Rising edge | Input path opens electrically and feedback latches D | Forward path conducts and transfers the sampled value |
| High | Feedback maintains the sampled level | Q remains driven from the isolated master |

NMOS and PMOS pass devices in parallel convey both levels under complementary clock control. Two forward inversions preserve D polarity. The feedback XOR uses five NAND2 instances. Two first-stage gates both compute NAND(Q2, Q3), with inputs swapped on the duplicate. Two subsequent NAND2 gates each take one first-stage result and one direct tap. The final NAND2 produces XOR.

![Reconstructed five-NAND feedback XOR](../../assets/diagrams/prbs-feedback.svg)

## Functional transient

The report specifies Spectre, TTNN, 25 °C and 40 ns. OUTPUT (/net4) drives 10 fF. The clock (/net3) swings 0–1 V with a 2 ns period, 20 ps rise and fall and 980 ps pulse width. ADE Explorer initial conditions set Q0–Q3 to 1 V. This is simulator initialization. The implemented schematic exposes no hardware seed input or reset.

Clock markers at 2.01 and 4.01 ns confirm 500 MHz. Sampling the visible output at approximately 0.5, 2.5, …, 28.5 ns gives `111000100110101`, a one-bit rotation of the seed-first sequence. The large fall near 6.13 ns repeats near 36.13 ns, consistent with a 30 ns period. The prose describes a 1 ns clock delay and repeat from 31 ns, while the waveform starts high and shows a different phase. The register-state sequence in the Python model follows the schematic. Only OUTPUT and clock provide the full functional waveform evidence.

## Feedback timing and setup

![Reconstructed rising-edge feedback timing path](../../assets/diagrams/prbs-timing.svg)

The measured feedback path launches from loaded Q3, passes through XOR and ends at the D0 capture register. For ideal shared-clock timing, `Tclk_min >= Tclk_to_Q + Tcombinational + Tsetup`.

| Term | Measurement | Value |
| --- | --- | ---: |
| Loaded clock-to-Q | CLK 6.01000 ns → falling Q3 6.12867 ns, 0.5 V crossings | 118.67 ps |
| XOR propagation | Falling Q3 14.12867 ns → falling D0 14.18852 ns, 0.5 V crossings | 59.85 ps |
| DFF setup allowance | CLK 1.010 ns minus D 0.980 ns at 0.5 V | 30.00 ps |
| Nominal period estimate | Sum of three terms | 208.52 ps |
| Nominal frequency estimate | Reciprocal of period | 4.80 GHz |

The dedicated DFF testbench shifted the rising data arrival toward a fixed rising clock. At a D source delay of 500 ps the nominal clock-to-Q is 21.70 ps. The source applies a 10% degradation criterion, giving a limit of 23.87 ps. With a 20 ps rising data ramp the 0.5 V crossing is 10 ps after the programmed delay.

| D delay | Lead before CLK at 0.5 V | Clock-to-Q | Result |
| ---: | ---: | ---: | --- |
| 500 ps | 500 ps | 21.70 ps | Nominal baseline |
| 960 ps | 40 ps | Unreported | Plotted sweep case |
| 970 ps | 30 ps | 21.98 ps | Below criterion |
| 980 ps | 20 ps | 25.25 ps | Above criterion |
| 985 ps | 15 ps | No valid crossing shown | Capture failure in the observed window |

The 30 ps allowance is a sampled passing point. The 10% boundary is bracketed by 20 and 30 ps data leads. The standalone result and loaded clock-to-Q use different edge directions and loads. The path estimate combines measurements from different cycles and a separate setup testbench. Hold, reverse-edge sensitivity, full slew/load characterization, skew, jitter and multi-corner timing are outside that estimate.

## Clock-period sweep

The sweep scales each rise and fall to 0.05 × Tclk and pulse width to 0.45 × Tclk. The [sweep CSV](frequency-sweep/clock-sweep.csv) lists all labeled periods and converts them to frequencies. No intermediate peak data are interpolated.

![Reported isolated-high peaks](../../assets/diagrams/prbs-sweep.svg)

| Criterion or observation | Period | Frequency | Evidence |
| --- | ---: | ---: | --- |
| Full swing by report's ≥0.90 V isolated-high criterion | 340 ps | 2.94 GHz | Approx. 0.95 V |
| Intermediate case | 320 ps | 3.125 GHz | Rounded highs, no numerical peak marker |
| Functional by report's >0.50 V and bit-order criterion | ~300 ps | ~3.33 GHz | Approx. 0.85 V isolated high |
| Example of failed isolated highs | 250 ps | 4.00 GHz | Isolated highs fall short of 0.5 V |
| Timing estimate | 208.52 ps | 4.80 GHz | Calculated from path delay and setup |

The report generalizes that peaks stay below 0.5 V at or below 250 ps. The 220 ps trace shows irregular excursions above 0.5 V, with severe pattern degradation. At higher clock rates the loaded output has less time to charge during a one-cycle high. Feedback settling and setup margin also constrain correct capture. The nominal delay sum based on 0.5 V crossings does not predict rail swing or guarantee a valid sequence. Separating the output drive from the internal tap or resizing the output stage could improve swing, with area and power costs. The supplied evidence covers schematic-level behavior. Physical implementation and post-layout performance are unverified.

[Reference model](../../scripts/prbs_reference.py) · [Verification script](../../scripts/verify_prbs.py) · [Evidence limitations](../../docs/limitations.md)

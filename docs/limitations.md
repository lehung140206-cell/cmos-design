# Evidence and limitations

The source audit located one multiplexer report and one PRBS draft report. Separate instruction documents were unavailable. The case studies use only the selected compound-gate and PRBS sections. The mux evidence spans report pages 19–27. The PRBS evidence spans its architecture, hierarchy, functional results, timing and sweep sections. Source measurements and calculator results are identified in the case studies, with independent arithmetic, reconstructed diagrams and the supplementary Python recurrence distinguished in context.

| Evidence issue | Treatment in this portfolio |
| --- | --- |
| Mux prose gives 50%–50% propagation, but table input markers are near 10% or 90%. The fall row starts at 1.01 V although its nominal band is 90%–10% at 1 V. | Preserved the table and marker values. The available overview waveform provides no traceable timing cursors for its table rows. Its E12 scalar of 65.0924 ps has no documented mapping. |
| Mux calculator result is negative. | Used the magnitude as the report does. The power average depends on the stimulus and window. |
| Mux Euler text, stick diagram and Layout XL prose show different gate orders. | Documented the Euler sequence, the cyclically shifted stick order and the annotated layout order. The Layout XL prose misorders D1 and the complemented-select column relative to the annotated view. |
| PRBS run description says 1 ns clock source delay and repetition from 31 ns. The plot starts with clock high and the shown rising crossings occur near 2.01, 4.01 and 6.01 ns. | Confirmed the 2 ns period and compared the seed-first model with the phase-shifted bit pattern visible in the plot. Initialization is simulator-defined. |
| PRBS setup prose describes a decrease in clock-to-Q, but uses a 1.10 multiplier and shows increased delays. | Used the 10% increase criterion and the passing 30 ps sampled allowance. The markers bracket the boundary and do not locate it exactly. |
| PRBS fine-sweep caption gives the upper period as 360 ns, while the plot labels 360 ps. The prose generalizes failure at all periods ≤250 ps. | Used the plotted period label. The 220 ps trace has irregular excursions including above 0.5 V, so the blanket peak claim is not supported. |
| PRBS estimate of 4.80 GHz exceeds the reported functional and swing points. | Kept the estimate distinct from observed limits. It combines nominal crossings from selected events and a standalone DFF test, whereas the sweep assesses recurrent behavior under a period-scaled clock. |

No raw waveforms, testbench decks, PDK, Cadence databases, extraction models or GDSII were supplied. The available verification is limited to documented simulation, multiplexer layout and PVS results. Mux layout dimensions, RC extraction and post-layout performance, as well as PRBS physical implementation, hold characterization and full PVT coverage, remain unverified.

The reports contain figures with embedded academic identifiers and, in physical-verification windows, local paths. Original engineering figures were extracted to a private review collection. The repository uses original explanatory SVGs and a sweep plot based on reported values. Original artwork or EDA captures require contributor and applicable rights-holder review before redistribution. The review includes the unmarked illustrations with uncertain provenance.

[Multiplexer evidence](../projects/cmos-multiplexer/README.md) · [PRBS evidence](../projects/prbs-generator/README.md)

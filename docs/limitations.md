## Evidence and limitations

The source audit identified one multiplexer report and one draft PRBS report. Separate instruction documents were not available. This portfolio uses only the relevant compound-gate multiplexer and PRBS-4 sections of those reports. The multiplexer evidence spans report pages 19–27, while the PRBS evidence covers its architecture, hierarchy, functional results, timing analysis, and frequency-sweep sections.

Reported measurements and calculator outputs are identified in the respective case studies. Independent arithmetic checks, reconstructed illustrations, and the supplementary Python recurrence model are distinguished from results directly reported in the source material.

| Evidence issue | Treatment in this portfolio |
| --- | --- |
| The multiplexer report describes propagation measurements using 50%–50% thresholds, whereas the table's input markers are near 10% or 90%. The falling-transition row starts at 1.01 V, although the nominal threshold band is 90%–10% of a 1 V supply. | The reported table values and marker positions are preserved. The available overview waveform does not provide traceable timing cursors corresponding to the tabulated measurements. The reported E12 scalar of 65.0924 ps has no documented mapping to a specific measurement. |
| The multiplexer calculator result is negative. | The magnitude is retained, consistent with the report's treatment. The reported average power remains dependent on the applied stimulus and averaging window. |
| The multiplexer Euler text, stick diagram, and Layout XL description show different gate orders. | The Euler sequence, cyclically shifted stick-diagram order, and annotated layout order are documented separately. The Layout XL prose appears to reverse the relative ordering of D1 and the complemented-select column compared with the annotated view. |
| The PRBS run description specifies a 1 ns clock-source delay and repetition from 31 ns. However, the plotted clock begins high, with the shown rising crossings occurring near 2.01 ns, 4.01 ns, and 6.01 ns. | The 2 ns clock period is used. The seed-first reference model is compared with the phase-shifted bit pattern visible in the reported waveform. The initial simulator state and resulting waveform phase are treated as simulator-defined. |
| The PRBS setup-time discussion describes a decrease in clock-to-Q delay, but applies a 1.10 multiplier and reports increased delays. | The 10% increase criterion is used, together with the reported passing 30 ps sampled allowance. The measurement markers bracket the transition boundary but do not establish its exact location. |
| The PRBS fine-sweep caption states an upper period of 360 ns, whereas the plot labels the value as 360 ps. The prose also generalizes failure to all periods at or below 250 ps. | The plotted period label is used. The 220 ps waveform contains irregular excursions, including values above 0.5 V; therefore, the blanket claim about the peak output level is not supported by the available plot. |
| The PRBS nominal timing estimate of 4.80 GHz exceeds the reported functional and output-swing points. | The 4.80 GHz value is retained as a nominal timing estimate, not an experimentally demonstrated operating frequency. It combines nominal crossings from selected events with a standalone DFF test, whereas the frequency sweep evaluates recurrent operation under a period-scaled clock. |

### Reproducibility boundaries

The supplied source material did not include raw waveform data files, complete simulation or testbench decks, the gpdk045 PDK, technology files, extraction models, Cadence design databases, or GDSII data.

The repository includes selected screenshots from the individually performed multiplexer PEX exercise, including the `av_extracted` view and post-layout transient waveform. These screenshots document the extraction and simulation workflow but do not replace the underlying extracted database, extraction setup, or machine-readable waveform data.

The available physical-design evidence includes the documented multiplexer layout and PVS verification results. A separate, individually performed Quantus RC extraction and post-layout transient comparison for the AOI multiplexer is documented in the root README. Since the extracted database, extraction setup, and raw waveform data are not included, the PEX comparison cannot be independently reproduced from this repository alone.

Multiplexer layout dimensions and cell area are not reported, and complete physical sign-off is not established. For the PRBS-4 generator, physical implementation, parasitic extraction, post-layout verification, and hold-time characterization are not reported. Full process-voltage-temperature (PVT) characterization and exhaustive corner coverage are not established for either design.

### Figure provenance and redistribution

The source reports contain figures with embedded academic identifiers and, in some physical-verification windows, local filesystem paths. The original report figures are not redistributed as-is. The repository uses reconstructed explanatory SVGs, a frequency-sweep plot based on reported values, and selected EDA screenshots documenting the individual PEX exercise.

Before keeping EDA screenshots public, contributor permissions and applicable reuse rights should be checked. Screenshots should also be reviewed for academic identifiers, local paths, and other potentially sensitive information. Reconstructed illustrations with uncertain provenance should not be redistributed unless their origin and applicable reuse rights can be established.

### Figure provenance and redistribution

The source reports contain figures with embedded academic identifiers and, in some physical-verification windows, local filesystem paths. These original report figures are not redistributed as-is. The repository primarily uses reconstructed explanatory SVGs and a frequency-sweep plot based on reported values.

The selected EDA screenshots included to document the individual PEX exercise should be retained in the public repository only after checking contributor permissions and reviewing them for academic identifiers, local paths, and other potentially sensitive information. Unmarked illustrations with uncertain provenance should not be redistributed unless their origin and applicable reuse rights can be established.

[Multiplexer evidence](../projects/cmos-multiplexer/README.md) · [PRBS-4 evidence](../projects/prbs-generator/README.md)

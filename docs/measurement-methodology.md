# Measurement methodology

![Reconstructed threshold-crossing conventions](../assets/diagrams/measurement.svg)

For a repeatable mux delay measurement, keep S fixed, switch the selected data input, and compare the input's 0.5 V crossing with the corresponding opposite-polarity Y crossing at 0.5 V. A 1 V output slew convention uses 0.1 and 0.9 V crossings in the appropriate order. The original mux table used different marker voltages for several rows. Its values are reproduced as reported. The arithmetic check averages the two edges for each path and then gives equal weight to both paths.

For power, take the magnitude of the reported average supply current times 1 V under the stated switching pattern. Averaging depends on the stimulus and observation window. The calculator capture shows the signed result and expression but does not identify a dedicated integration subwindow. PDP multiplies this average power by the mean propagation delay. The unit conversion is 1 nW × 1 ps = 1 zJ.

For the PRBS timing estimate, use rising CLK to falling loaded Q3 and falling Q3 to falling D0 at 0.5 V. The standalone DFF setup sweep brackets the point at which clock-to-Q exceeds its early-arrival value by 10%. The result uses the conservative sampled allowance of 30 ps. Adding the three terms estimates a period, and `frequency_GHz = 1000 / period_ps` converts both that value and the sweep settings. At each clock setting, bit order and high-voltage amplitude are separate criteria. A threshold crossing alone cannot establish either the whole bit sequence or rail swing.

The feedback timing calculation represents a nominal circuit estimate. It does not cover the range of transition polarities, clock uncertainty, arrival times and PVT corners needed for static timing sign-off.

[Evidence limitations](limitations.md)

# Design methodology

Start with observable behavior and interfaces. For the multiplexer, specify the inverted truth table and implement the pull-down condition in NMOS, then derive the dual PMOS network. Generate the complemented select locally. For the generator, specify a simultaneous rising-edge state update, then build the register chain from a reusable transmission-gate DFF and close the feedback loop through a NAND-based XOR.

Use symbol instances and separate testbenches to establish supply, stimulus and loading. The transient checks compare settled mux levels with the truth table and PRBS output samples with the LFSR recurrence, accounting for initial-state phase. Characterization then measures mux edge timing and supply power, or sequential feedback timing and degraded swing versus clock period.

The mux layout extends the schematic through device ordering, diffusion sharing, aligned gates, body contacts and routing. DRC tests mask geometry against the available rule deck. LVS compares layout-derived devices and nets against schematic connectivity. These checks establish different properties from transient simulation. The PRBS evidence covers schematic hierarchy and operating limits under the reported stimulus.

The illustrations explain connectivity and measurement conventions. The numerical tables identify source observations, and calculations are derived explicitly. The Python model uses the integrated PRBS schematic as its connectivity reference and checks the state and bit periods independently of device timing.

[Portfolio capability matrix](../README.md#engineering-capability-matrix) · [Measurement methodology](measurement-methodology.md)

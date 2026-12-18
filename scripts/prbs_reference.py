"""Functional model of the Fibonacci LFSR, in Q0 Q1 Q2 Q3 order."""

import argparse


def parse_seed(seed: str) -> tuple[int, ...]:
    """Convert a four-character binary string to a register state."""
    if len(seed) != 4 or any(bit not in "01" for bit in seed):
        raise ValueError("seed must contain exactly four binary digits")
    return tuple(int(bit) for bit in seed)


def next_state(state: tuple[int, ...]) -> tuple[int, ...]:
    """Apply one rising clock edge to all four registers simultaneously."""
    q0, q1, q2, q3 = state
    return q2 ^ q3, q0, q1, q2


def cycle(seed: tuple[int, ...]) -> tuple[tuple[int, ...], ...]:
    """Collect each state until returning to the seed.

    The transition is invertible. The new Q3 gives the old Q2 and
    new Q0 XOR new Q3 gives the old Q3, so every seed starts on a cycle.
    """
    states = [seed]
    state = next_state(seed)
    while state != seed:
        states.append(state)
        state = next_state(state)
    return tuple(states)


def output_bits(states: tuple[tuple[int, ...], ...]) -> str:
    """Read Q3 from each state, including the initial state."""
    return "".join(str(state[3]) for state in states)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", default="1111", help="four bits, Q0 through Q3")
    args = parser.parse_args()
    try:
        seed = parse_seed(args.seed)
    except ValueError as error:
        parser.error(str(error))

    states = cycle(seed)
    bits = output_bits(states)
    print("Step  Q0Q1Q2Q3  Output")
    for step, (state, bit) in enumerate(zip(states, bits)):
        print(f"{step:>4}  {''.join(map(str, state)):>8}  {bit:>6}")
    print(f"Period: {len(states)} clocks | Ones: {bits.count('1')} | Zeros: {bits.count('0')}")
    print(f"Maximum-length: {'yes' if len(states) == 15 else 'no'}")
    print(f"All-zero lock-up: {'yes' if not any(seed) else 'no'}")


if __name__ == "__main__":
    main()

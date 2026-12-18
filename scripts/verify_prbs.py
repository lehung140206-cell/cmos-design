"""Verify the reference model against the documented circuit and sequence."""

from itertools import product

from prbs_reference import cycle, next_state, output_bits, parse_seed


def main() -> None:
    expected_bits = "111100010011010"
    expected_states = (
        "1111", "0111", "0011", "0001", "1000", "0100", "0010", "1001",
        "1100", "0110", "1011", "0101", "1010", "1101", "1110",
    )
    assert cycle(parse_seed("1111")) == tuple(map(parse_seed, expected_states))

    zero = parse_seed("0000")
    assert next_state(zero) == zero
    assert cycle(zero) == (zero,)
    assert output_bits(cycle(zero)) == "0"

    all_states = set(product((0, 1), repeat=4))
    nonzero_states = all_states - {zero}
    for seed in nonzero_states:
        states = cycle(seed)
        bits = output_bits(states)
        assert len(states) == 15 and set(states) == nonzero_states
        assert next_state(states[-1]) == seed
        assert bits in expected_bits * 2
        assert (bits.count("1"), bits.count("0")) == (8, 7)
        assert sum(bit != bits[i - 1] for i, bit in enumerate(bits)) == 8
        assert all(bits != bits[shift:] + bits[:shift] for shift in range(1, 15))

    for invalid_seed in ("", "1", "11111", "0102"):
        try:
            parse_seed(invalid_seed)
        except ValueError:
            continue
        raise AssertionError(f"Accepted invalid seed {invalid_seed!r}")

    print("PASS: 15 nonzero seeds, 15-state cycles, output balance and rotations, zero lock-up, and seed validation")


if __name__ == "__main__":
    main()

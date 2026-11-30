"""Last nonholomorphic elliptic shear pole, directly from the first physical row."""
from curve_double_resonant_shape import rows


def main():
    bands = rows("D")["D"]
    value = bands[(0, 2)]
    ring = value.context()
    l = ring.gens()[ring.names().index("l")]
    assert value == -l*l/2
    print("physical D [a^2] = -l^2/2")


if __name__ == "__main__":
    main()

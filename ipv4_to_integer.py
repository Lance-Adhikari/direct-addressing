"""Convert a valid dotted-decimal IPv4 address to an integer."""


def ip_to_integer(ip):
    """Assume four decimal octets, each between 0 and 255."""
    parts = ip.split(".")
    a = int(parts[0])
    b = int(parts[1])
    c = int(parts[2])
    d = int(parts[3])

    # Each octet occupies eight bits in the resulting 32-bit value.
    result = a * 2**24 + b * 2**16 + c * 2**8 + d
    return result


def main():
    for ip in ["0.0.0.1", "0.0.1.0", "1.2.3.4",
               "192.168.1.25", "255.255.255.255"]:
        print(ip_to_integer(ip))


if __name__ == "__main__":
    main()

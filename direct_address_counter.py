"""Use an IP address's integer value directly as a counter index."""

from ipv4_to_integer import ip_to_integer


def main():
    # This small universe supports only addresses 0.0.0.0 through 0.0.0.9.
    counts = [0] * 10
    requests = ["0.0.0.2", "0.0.0.5", "0.0.0.2",
                "0.0.0.7", "0.0.0.5", "0.0.0.2"]

    for ip in requests:
        index = ip_to_integer(ip)
        counts[index] = counts[index] + 1

    print("Array:", counts)
    index = ip_to_integer("0.0.0.2")
    print("Request count:", counts[index])
    print("Accessed:", counts[index] > 0)

    # Simulate one counted request expiring; no time window is implemented here.
    counts[index] = counts[index] - 1
    print("Updated count:", counts[index])
    print("Updated array:", counts)


if __name__ == "__main__":
    main()

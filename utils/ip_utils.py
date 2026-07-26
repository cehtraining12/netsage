import ipaddress


def get_network(ip, mask):

    network = ipaddress.ip_network(
        f"{ip}/{mask}",
        strict=False
    )

    return network


def same_network(
    ip1,
    mask1,
    ip2,
    mask2
):

    network1 = get_network(
        ip1,
        mask1
    )

    network2 = get_network(
        ip2,
        mask2
    )

    return network1 == network2
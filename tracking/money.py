"""Money is kept in whole fils (1 BHD = 1000 fils), never in floats, and shown with 3 decimals."""


def bhd(fils: int) -> str:
    """1250 -> "1.250 BHD"."""
    return f"{fils // 1000}.{fils % 1000:03d} BHD"

from enum import Enum


class MarketTypeEnum(str, Enum):
    spot_swap = 'spot-swap'
    swap = 'swap'
    spot = 'spot'

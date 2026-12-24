"""TP904 has 2 probes. Its alarm setting mechanism differs from the TP902."""

from .tp90xbase import (
    TP90xBase,
    Temperature,
    TemperatureBroadcast,
    _decode_temp_bcd,
    _parse_units,
    _verify_checksum,
)


class TP904(TP90xBase):
    """ThermoPro TP904 protocol model."""

    NUM_PROBES = 2

    @classmethod
    def model_name(cls):
        """Model Name - TP904"""
        return "TP904"

    def _parse_packet(self, cmd, data):
        """Accept six wire slots with two physical probes."""
        if cmd == self.RX_TEMP_BROADCAST and len(data) >= 2 and data[1] == 0x0F:
            if not _verify_checksum(data):
                return None

            temperatures = [
                Temperature(
                    i + 1,
                    _decode_temp_bcd(data[5 + 2 * i:7 + 2 * i])
                )
                for i in range(self.NUM_PROBES)
            ]

            return TemperatureBroadcast(
                data[2], _parse_units(data[3]), data[4], temperatures
            )

        return super()._parse_packet(cmd, data)

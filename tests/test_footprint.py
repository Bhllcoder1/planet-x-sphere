"""c_sunucu: footprint ve kesit sınır kontrolleri."""
import io
import sys
import unittest
from pathlib import Path

import numpy as np
from astropy.io import fits

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "c_sunucu" / "api"))
import main  # noqa: E402


class FootprintTest(unittest.TestCase):
    WCS = {"ra": 100.0, "dec": 66.0, "naxis1": 2040, "naxis2": 2040, "cdelt1": 0.00167, "cdelt2": 0.00167}

    def test_yuksek_deklinasyonda_ra_farki_kucultulur(self):
        # 66 derecede 3 derecelik RA farkı gökte yaklaşık 1,2 derecedir.
        self.assertTrue(main._coord_in_footprint(103.0, 66.0, self.WCS, margin=1.0))
        self.assertFalse(main._coord_in_footprint(105.0, 66.0, self.WCS, margin=1.0))

    def test_ekvatorda_davranis_ayni(self):
        wcs = {**self.WCS, "dec": 0.0}
        self.assertTrue(main._coord_in_footprint(101.0, 0.0, wcs, margin=1.0))
        self.assertFalse(main._coord_in_footprint(103.0, 0.0, wcs, margin=1.0))


if __name__ == "__main__":
    unittest.main()

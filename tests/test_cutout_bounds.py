"""c_sunucu: footprint ve kesit sınır kontrolleri."""
import io
import sys
import unittest
from pathlib import Path

import numpy as np
from astropy.io import fits

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "c_sunucu" / "api"))
import main  # noqa: E402


def _fits(boyut=200):
    h = fits.Header()
    h["CTYPE1"], h["CTYPE2"] = "RA---TAN", "DEC--TAN"
    h["CRVAL1"], h["CRVAL2"] = 100.0, 0.0
    h["CRPIX1"] = h["CRPIX2"] = boyut / 2
    h["CDELT1"], h["CDELT2"] = -0.00167, 0.00167
    veri = np.ones((boyut, boyut), dtype="float32")
    tampon = io.BytesIO()
    fits.HDUList([fits.PrimaryHDU(), fits.ImageHDU(veri, header=h, name="IMAGE")]).writeto(tampon)
    return tampon.getvalue()


class KesitSinirTest(unittest.TestCase):
    def test_goruntu_disindaki_hedef_kesit_dondurmez(self):
        for ra, dec in ((100.35, 0.0), (99.65, 0.0), (100.0, 0.35), (100.0, -0.35)):
            with self.subTest(ra=ra, dec=dec):
                self.assertIsNone(main._extract_cutout(_fits(), ra, dec))

    def test_goruntu_icindeki_hedef_kesit_dondurur(self):
        self.assertIsNotNone(main._extract_cutout(_fits(), 100.0, 0.0))


if __name__ == "__main__":
    unittest.main()

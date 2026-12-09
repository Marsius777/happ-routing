#!/usr/bin/env python3
"""Generate the optional QR for the Happ deeplink."""
import sys
from pathlib import Path

import qrcode
from qrcode.exceptions import DataOverflowError


def main() -> None:
    deeplink = Path("HAPP/ROUTING.DEEPLINK").read_text(encoding="utf-8").strip()
    output = Path("HAPP/ROUTING.QR.png")
    qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_L)
    qr.add_data(deeplink)
    try:
        qr.make(fit=True)
    except (DataOverflowError, ValueError) as exc:
        # Older python-qrcode versions report overflow as this specific ValueError.
        if isinstance(exc, ValueError) and str(exc) != "Invalid version (was 41, expected 1 to 40)":
            raise
        output.unlink(missing_ok=True)
        print("Warning: Happ deeplink is too large for a QR code; use ROUTING.DEEPLINK.",
              file=sys.stderr)
        return
    qr.make_image().save(output)
    print(f"OK: {output} (QR version {qr.version})")


if __name__ == "__main__":
    main()

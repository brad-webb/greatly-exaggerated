"""Read one unencrypted export into the shared vault model."""

from __future__ import annotations

from greatly_exaggerated.importers.apple import load_apple, load_safari
from greatly_exaggerated.importers.bitwarden import load_bitwarden
from greatly_exaggerated.importers.chromium import load_brave, load_chrome, load_edge, load_google, load_opera, load_vivaldi
from greatly_exaggerated.importers.dashlane import load_dashlane
from greatly_exaggerated.importers.enpass import load_enpass
from greatly_exaggerated.importers.firefox import load_firefox
from greatly_exaggerated.importers.keeper import load_keeper
from greatly_exaggerated.importers.keepass import load_keepass
from greatly_exaggerated.importers.lastpass import load_lastpass
from greatly_exaggerated.importers.nordpass import load_nordpass
from greatly_exaggerated.importers.onepassword import load_1password
from greatly_exaggerated.importers.proton import load_proton
from greatly_exaggerated.importers.roboform import load_roboform
from greatly_exaggerated.models import Vault

LOADERS = {
    "bitwarden": load_bitwarden,
    "1password": load_1password,
    "lastpass": load_lastpass,
    "dashlane": load_dashlane,
    "keeper": load_keeper,
    "nordpass": load_nordpass,
    "proton": load_proton,
    "keepass": load_keepass,
    "roboform": load_roboform,
    "enpass": load_enpass,
    "apple": load_apple,
    "safari": load_safari,
    "chrome": load_chrome,
    "edge": load_edge,
    "brave": load_brave,
    "opera": load_opera,
    "vivaldi": load_vivaldi,
    "google": load_google,
    "firefox": load_firefox,
}


def load_format(fmt: str, raw: bytes, label: str) -> Vault:
    loader = LOADERS.get(fmt)
    if loader is None:
        known = ", ".join(LOADERS)
        raise ExportError(f"Unknown format {fmt!r}. Choose one of: {known}.")
    return loader(raw, label)


# Imported lazily above would cycle. ExportError is used in load_format.
from greatly_exaggerated.errors import ExportError  # noqa: E402

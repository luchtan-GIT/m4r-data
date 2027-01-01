"""Rebuild the download from the repository root or this directory."""
from pathlib import Path
from zipfile import ZipFile, ZipInfo

here = Path(__file__).resolve().parent
room = here.parent / 'docs/are-you-there'
files = [here/name for name in ('README.md','listen.py','test_listen.py')]
with ZipFile(room/'robot-listener.zip','w') as archive:
    for path in files + [room/'listen.wav', here.parent/'LICENSE']:
        archive.writestr(ZipInfo(path.name), path.read_bytes())

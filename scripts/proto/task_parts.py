# r20 (2026-12-11): list the parts inside a MediaPipe .task bundle (a zip) with their sizes, and the
# size of each part after gzip level 9 (stands for a server that compresses).
# Usage: C:\Python313\python.exe -I scripts\proto\task_parts.py FILE [FILE ...]
import gzip
import os
import sys
import zipfile

for f in sys.argv[1:]:
    print(f'{f}: {os.path.getsize(f):,} bytes; gzip {len(gzip.compress(open(f, "rb").read(), 9)):,}')
    if zipfile.is_zipfile(f):
        with zipfile.ZipFile(f) as z:
            for i in z.infolist():
                data = z.read(i.filename)
                print(f'  {i.filename}: {i.file_size:,} bytes (stored as {i.compress_size:,}); gzip {len(gzip.compress(data, 9)):,}')

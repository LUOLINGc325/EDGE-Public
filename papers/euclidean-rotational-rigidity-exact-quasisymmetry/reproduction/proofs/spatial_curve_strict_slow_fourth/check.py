"""Independent cold certificate for the two strict slow shear centres."""
from pathlib import Path
from tempfile import TemporaryDirectory
import gzip
import os
import raw_fourth
import exact_reduce
import strong_recenter
import weak_recenter


def verify():
    # One reconstruction produces every coefficient used below from physical_curl_slots.
    rows=raw_fourth.build()
    previous=Path.cwd()
    with TemporaryDirectory() as temporary:
        os.chdir(temporary)
        try:
            assert not rows[0]
            for j,(k,l) in [(2,(1,0)),(4,(0,3))]:
                name=f'fourthFull_{j}_{k}_{l}.txt.gz'
                with gzip.open(name,'wt') as stream:
                    stream.write(str(rows[j-1][k,l]))
            del rows
            exact_reduce.get()
            weak_recenter.run()
            strong_recenter.run()
        finally:
            os.chdir(previous)


if __name__=='__main__':
    verify()

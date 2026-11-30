"""Cold certificate including the real and imaginary seventh-weight rows."""
from pathlib import Path
from tempfile import TemporaryDirectory
import gzip
import os
import raw_fourth
import exact_reduce
import coupled_roots
import critical_next
import coupled_next


def main():
    rows=raw_fourth.build()
    previous=Path.cwd()
    with TemporaryDirectory() as tmp:
        os.chdir(tmp)
        try:
            assert not rows[0]
            for degree,(j,k) in [(2,(1,0)),(4,(0,3))]:
                with gzip.open(f'fourthFull_{degree}_{j}_{k}.txt.gz','wt') as out:
                    out.write(str(rows[degree-1][j,k]))
            del rows
            exact_reduce.get()
            coupled_roots.check()
            critical_next.run()
            coupled_next.main()
        finally:
            os.chdir(previous)


if __name__=='__main__':main()

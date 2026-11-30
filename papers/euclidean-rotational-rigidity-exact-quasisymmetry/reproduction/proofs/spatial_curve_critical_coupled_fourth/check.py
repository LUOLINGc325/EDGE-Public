from pathlib import Path
from tempfile import TemporaryDirectory
import gzip,os,subprocess,sys
import raw_fourth,exact_reduce,coupled_roots,coupled_next,project

def verify():
    rows=raw_fourth.build()
    here=Path.cwd();src=Path(__file__).resolve().parent
    with TemporaryDirectory() as tmp:
        os.chdir(tmp)
        try:
            for j,(a,b) in [(2,(1,0)),(4,(0,3))]:
                with gzip.open(f'fourthFull_{j}_{a}_{b}.txt.gz','wt') as out:out.write(str(rows[j-1][a,b]))
            del rows
            exact_reduce.get()
            coupled_roots.check()
            coupled_next.main()
            subprocess.run([sys.executable,'-P',str(src/'critical_coefficients.py'),'coupled','5'],check=True)
            project.check()
        finally:os.chdir(here)
if __name__=='__main__':verify()

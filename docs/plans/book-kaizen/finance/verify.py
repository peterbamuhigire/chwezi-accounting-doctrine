from pathlib import Path
import sys



def finance():
    population={1:100,2:100,3:350}
    extract=[(1,100),(1,100),(3,350)]
    assert len(extract)==len(population) and sum(v for _,v in extract)==sum(population.values())
    assert set(population)-{k for k,v in extract}=={2}
    flags=['confirmed']*2+['cleared']*3+['pending']*5
    assert flags.count('confirmed')/(len(flags)-flags.count('pending'))==0.4
    assert flags.count('confirmed')/len(flags)==0.2


def payroll():
    approved={'employee':'fixture','hours':8,'period':3,'category':'regular','approved_by':'supervisor'}
    for changes,expected in (({},True),({'hours':9},False),({'category':'overtime'},False)):
        imported=approved|changes
        assert approved['approved_by']==imported['approved_by']
        assert (all(imported[k]==approved[k] for k in ('employee','period','hours','category')))==expected

for check in (finance, payroll,):
    check()
    print('PASS', check.__name__)
if '--final' in sys.argv:
    folder=Path(__file__).resolve().parent
    assert (folder/'RESULT.md').read_text(encoding='utf8').strip()
    assert (folder/'PLAN.md').read_text(encoding='utf8').splitlines()[0]=='STATUS: DONE'

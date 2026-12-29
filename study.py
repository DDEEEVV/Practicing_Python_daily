"""Calculate capitalization weights and rankings from the bank dictionary exercise."""
from pathlib import Path

ROOT = Path(__file__).resolve().parent
import ast


def analyze():
    tree=ast.parse((ROOT/'market_cap_challenge_day2.py').read_text())
    literal=next(n.value for n in tree.body if isinstance(n,ast.Assign) and getattr(n.targets[0],'id','')=='banks')
    banks=ast.literal_eval(literal)
    banks.update({'Citigroup':170,'American Express':33})
    del banks['Wachovia']
    total=sum(banks.values())
    return [[name,v,100*v/total,rank] for rank,(name,v) in
            enumerate(sorted(banks.items(),key=lambda r:-r[1]),1)]


if __name__ == "__main__":
    from report import publish
    publish(analyze())

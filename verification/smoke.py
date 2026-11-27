from pathlib import Path
import json,subprocess,sys
compiler=Path(sys.argv[1]).resolve()
workflows=json.loads((Path(__file__).resolve().parents[1]/"catalog.json").read_text())
for item in workflows:
    out=subprocess.check_output([compiler,item["slug"],"2","7"],text=True)
    assert "func.func @main(" in out and "tensor<2x7xf32>" in out and "return " in out
for args in ([],["unknown","2","7"],["logistic-loss","0","4"],["logistic-loss","2","3x"],["logistic-loss","1048576","1048576"]):
    assert subprocess.run([compiler,*args],capture_output=True).returncode!=0
print(len(workflows),"exported graphs and five invalid invocations checked.")

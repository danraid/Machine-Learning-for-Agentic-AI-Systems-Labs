"""Run each project's acceptance test and reference execution; keep observed receipts."""
import hashlib,json,pathlib,subprocess,sys,platform,os
root=pathlib.Path(__file__).resolve().parents[1]
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def main():
 manifest=json.loads((root/"projects/manifest.json").read_text())
 rows=[]
 out=root/"evidence";out.mkdir(exist_ok=True)
 for i,entry in enumerate(manifest,1):
  ident=f"{i:02}";pid=f"PROJECT-{ident}"
  if entry["id"]!=pid:raise ValueError("unexpected project inventory")
  solution=root/f"projects/{ident}/solution.py";test=root/f"tests/test_project{ident}.py";guide=root/f"projects/{ident}/README.md"
  if not all(p.is_file() for p in (solution,test,guide)):
   rows.append({"id":pid,"status":"MISSING_IMPLEMENTATION"});continue
  row={"id":pid,"solution_sha256":sha(solution),"test_sha256":sha(test),"guide_sha256":sha(guide)}
  try:
   t=subprocess.run([sys.executable,"-m","unittest","discover","-s","tests","-p",test.name,"-v"],cwd=root,capture_output=True,text=True,timeout=90)
   row.update(test_returncode=t.returncode,test_log=t.stdout+t.stderr)
   if t.returncode or "Ran 0 tests" in row["test_log"]:raise RuntimeError("test failed or empty")
   p=subprocess.run([sys.executable,"scripts/run_project.py",ident],cwd=root,capture_output=True,text=True,timeout=90)
   row.update(execution_returncode=p.returncode,execution_stderr=p.stderr)
   if p.returncode:raise RuntimeError("execution failed")
   result=json.loads(p.stdout)
   path=out/f"{pid}-receipt.json";path.write_text(json.dumps(result,indent=2,allow_nan=False)+"\n")
   row.update(status="PASS",receipt_sha256=sha(path))
  except Exception as e:row.update(status="FAIL",error=type(e).__name__)
  rows.append(row)
 report={"scope":"teaching reference projects; no scientific confirmation","python":platform.python_version(),"commit":os.getenv("GITHUB_SHA"),"requirements_sha256":sha(root/"requirements.txt"),"assigned":len(manifest),"passed":sum(r["status"]=="PASS" for r in rows),"results":rows}
 (out/"project-validation.json").write_text(json.dumps(report,indent=2)+"\n")
 print(json.dumps(report,indent=2))
 return int(report["passed"]!=report["assigned"])
if __name__=="__main__":raise SystemExit(main())

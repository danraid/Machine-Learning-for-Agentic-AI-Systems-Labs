"""Run each implemented lab independently; record results, not inferred statuses."""
import hashlib,json,pathlib,subprocess,sys,platform
root=pathlib.Path(__file__).resolve().parents[1]
def main():
 manifest=json.loads((root/"labs/manifest.json").read_text())
 rows=[]
 for lab in manifest:
  ident=lab["chapter"]; solution=root/f"labs/{ident}/solution.py"; test=root/f"tests/test_lab{ident}.py"
  if not solution.exists() or not test.exists():
   rows.append({"id":lab["id"],"status":"PLANNED" if lab["status"]=="PLANNED" else "MISSING_IMPLEMENTATION"});continue
  p=subprocess.run([sys.executable,"-m","unittest","discover","-s","tests","-p",test.name,"-v"],cwd=root,capture_output=True,text=True,timeout=60)
  rows.append({"id":lab["id"],"status":"PASS" if p.returncode==0 else "FAIL","solution_sha256":hashlib.sha256(solution.read_bytes()).hexdigest(),"test_sha256":hashlib.sha256(test.read_bytes()).hexdigest(),"returncode":p.returncode,"log":p.stdout+p.stderr})
 out=root/"evidence/lab-validation.json";out.parent.mkdir(exist_ok=True)
 out.write_text(json.dumps({"scope":"reference solutions only","python":platform.python_version(),"total":len(rows),"passed":sum(x["status"]=="PASS" for x in rows),"results":rows},indent=2)+"\n")
 print(out.read_text());return int(any(x["status"] in {"FAIL","MISSING_IMPLEMENTATION"} for x in rows))
if __name__=="__main__":raise SystemExit(main())

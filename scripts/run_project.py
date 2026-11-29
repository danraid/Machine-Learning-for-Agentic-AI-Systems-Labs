"""Run a fixed project entry point, not user-supplied code."""
import argparse,json,pathlib,runpy,sys
ROOT=pathlib.Path(__file__).resolve().parents[1]
def main():
 p=argparse.ArgumentParser();p.add_argument("project",choices=[f"{i:02}" for i in range(1,9)])
 a=p.parse_args()
 module=runpy.run_path(str(ROOT/"projects"/a.project/"solution.py"))
 result=module["run"]()
 if not isinstance(result,dict):raise ValueError("invalid receipt")
 print(json.dumps(result,indent=2,allow_nan=False))
if __name__=="__main__":main()

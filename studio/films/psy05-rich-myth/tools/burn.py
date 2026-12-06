"""Run cinematic-skill's burn_captions.py with the portrait caption patch first on the path."""
import os, runpy, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(1, '/home/user/moh4696/cinematic-skill/skills/cinematic-film/scripts')
sys.argv = ['burn_captions.py'] + sys.argv[1:]
runpy.run_path('/home/user/moh4696/cinematic-skill/skills/cinematic-film/scripts/burn_captions.py', run_name='__main__')

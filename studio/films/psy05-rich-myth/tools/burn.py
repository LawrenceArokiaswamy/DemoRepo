"""Run cinematic-skill's burn_captions.py with the portrait caption patch (tools/captions.py).
The stock script spawns fresh worker processes, which re-import the unpatched captions module,
so this runs its workers with fork instead: they inherit the patched module."""
import multiprocessing as mp, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPTS = '/home/user/moh4696/cinematic-skill/skills/cinematic-film/scripts'
sys.path[:0] = [HERE, SCRIPTS]
import captions  # noqa: F401  (patched module, now in sys.modules)
import burn_captions
_ctx = mp.get_context
burn_captions.mp.get_context = lambda method=None: _ctx("fork")
if __name__ == "__main__":
    sys.argv = ['burn_captions.py'] + sys.argv[1:]
    burn_captions.main()

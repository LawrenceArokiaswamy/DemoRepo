"""Portrait (9:16) version of cinematic-skill's captions: the stock sizes are tuned for 16:9 and come
out about 37 px tall on a 1080-wide phone frame. Loads the original module and patches it:
bigger type, 3 words per chunk, and the line raised clear of the Shorts/Reels UI at the bottom."""
import importlib.util, sys
_SRC = '/home/user/moh4696/cinematic-skill/skills/cinematic-film/scripts/captions.py'
_spec = importlib.util.spec_from_file_location('_captions_orig', _SRC)
_m = importlib.util.module_from_spec(_spec); _spec.loader.exec_module(_m)
globals().update({k: v for k, v in vars(_m).items() if not k.startswith('__')})
_m.MAX_WORDS['highlighter'] = 3
_init = _m.Captions.__init__
def _portrait_init(self, style, width, height, timing, fonts_dir=None):
    _init(self, style, width, height, timing, fonts_dir)
    if height > width:
        self.k = width / 1920.0 * 2.5          # ~93 px words on a 1080x1920 frame
        self.H = height * 0.80 / 0.897         # highlighter baseline at 80% of the height
_m.Captions.__init__ = _portrait_init
Captions = _m.Captions

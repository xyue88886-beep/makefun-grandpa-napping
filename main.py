import shutil
from pathlib import Path

src = Path(__file__).with_name('media-generation-grandpa-napping-warm-afternoon-0-182b137b-d00b-48bc-97aa-f03daecf5e70.png')
for name in ('output.png', 'entry.png', 'result.png'):
    shutil.copyfile(src, Path(__file__).with_name(name))
print('wrote output.png')

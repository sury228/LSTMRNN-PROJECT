import sys
import nltk
print('python_executable:', sys.executable)
print('python_version:', sys.version.replace('\n',' '))
print('nltk_version:', nltk.__version__)
# attempt to download gutenberg (quiet)
nltk.download('gutenberg', quiet=True)
from nltk.corpus import gutenberg
print('available fileids count:', len(gutenberg.fileids()))
print('sample fileids:', gutenberg.fileids()[:5])
try:
    data = gutenberg.raw('shakespeare-hamlet.txt')
    with open('hamlet_test.txt','w', encoding='utf-8') as f:
        f.write(data)
    print('wrote hamlet_test.txt, length:', len(data))
except Exception as e:
    print('ERROR accessing gutenberg:', type(e).__name__, e)

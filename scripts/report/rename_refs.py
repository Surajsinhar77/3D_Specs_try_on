# Usage: C:\Python313\python.exe -I rename_refs.py OLD NEW FILE [FILE ...]
# Replaces the text OLD with NEW in each FILE (UTF-8, line endings kept), and prints how many
# replacements were made per file. Used to update references after renaming a document.
import sys


def main():
    if len(sys.argv) < 4:
        print('usage: rename_refs.py OLD NEW FILE [FILE ...]')
        sys.exit(2)
    old, new = sys.argv[1], sys.argv[2]
    total = 0
    for path in sys.argv[3:]:
        with open(path, 'rb') as f:
            data = f.read()
        text = data.decode('utf-8')
        count = text.count(old)
        if count:
            with open(path, 'wb') as f:
                f.write(text.replace(old, new).encode('utf-8'))
        total += count
        print(f'{count:3d}  {path}')
    print(f'total replacements: {total}')


if __name__ == '__main__':
    main()

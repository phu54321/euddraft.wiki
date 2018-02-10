# Simple packager

import os
import zipfile


excluded_dirs = [
    '__epspy__',
    '__pycache__'
]


def package_zip(dirname):
    ofname = "../lectures/%s.zip" % dirname
    with zipfile.ZipFile(ofname, 'w', zipfile.ZIP_DEFLATED) as zipf:
        os.chdir(dirname)
        for root, dirs, files in os.walk('.'):
            if any(pattern in root for pattern in excluded_dirs):
                continue
            for file in files:
                zipf.write(os.path.join(root, file))
        os.chdir('..')


os.chdir('projects')
for dirname in os.listdir('.'):
    if os.path.isdir(dirname):
        print("Packaging %s" % dirname)
        package_zip(dirname)
os.chdir('..')

#!/bin/zsh
# Builds the site and copies it to ../vortuapp-site, the repo behind https://vortuapp.com. Commits and pushes nothing.
set -eu
here=${0:a:h:h}; target=${here:h}/vortuapp-site
[[ -d $target/.git ]] || { echo "$target is not a repo"; exit 1; }
python3 -I $here/_src/build.py
# Only what the build makes, never the sources; CNAME, .nojekyll and README.md belong to the target.
rsync -a --delete --exclude .git --exclude .gitignore --exclude _src --exclude .DS_Store --exclude CNAME --exclude .nojekyll --exclude README.md $here/ $target/
print -n vortuapp.com > $target/CNAME; touch $target/.nojekyll
git -C $target status --short | wc -l | xargs echo "changed files in $target:"

#!/bin/sh
# Deploy the working tree to the STAGING site, test.aegixlinux.org.
# Staging serves noindex headers and a block-all robots.txt (kept on the server).
# The live site is still deployed with ./deploy.sh.
rsync -vhrla \
  --exclude '.git' \
  --exclude '.git-orig' \
  --exclude '.claude' \
  --exclude 'content' \
  --exclude 'static' \
  --exclude 'tools' \
  --exclude 'robots.txt' \
  --exclude '.nvmrc' \
  --exclude '.gitignore' \
  --exclude 'CONTRIBUTING.md' \
  --exclude 'LICENSE' \
  --exclude 'README.md' \
  --exclude 'deploy.sh' \
  --exclude 'deploy-test.sh' \
  "$PWD/" vultr:/var/www/test.aegixlinux.org

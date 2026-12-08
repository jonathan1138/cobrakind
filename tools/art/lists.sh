#!/bin/bash
repo=$1
d=repos/$repo
[ -d $d ] || git clone -q --depth 1 --filter=blob:none --no-checkout https://github.com/libretro-thumbnails/$repo.git $d 2>/dev/null
git -C $d ls-tree -r HEAD -- Named_Boxarts > lists/$repo.txt 2>/dev/null
echo "$repo $(wc -l < lists/$repo.txt)"

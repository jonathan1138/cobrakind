# data/dfw.json

Built once from public datasets (Dec 2026), clipped to lon -97.95..-96.2, lat 32.28..33.5:
- Natural Earth 10m: roads (major highways), lakes (North America), rivers (North America), urban areas, populated places. Public domain. https://github.com/nvkelso/natural-earth-vector
- us-atlas 3.0.1 counties-10m (US Census cartographic boundaries), ISC licence.
- US Cities Database (kelvins), MIT: city points as the median of each city's ZIP coordinates; Dallas, Fort Worth, Arlington, Denton and Cleburne from Natural Earth.
Coordinates are rounded to 4 decimals. Fields: roads {n,t:'i'|'s',c}, rivers {n,c}, lakes {n,p}, urban {p}, counties {n,p}, cities {n,c:[lon,lat],r:0|1|2}.

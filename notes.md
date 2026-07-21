# File contains key considerations while designing the system

# 1. The shark shouldn't consider ONLY distance. For example, a fish could be right behind the shark and closest to it;
#    however, it'd be definitely for the shark to instantly u-turn. Thus, the shark should hunt in a way that prioritizes
#    a certain visual cone range that it can see rather than distance. This more akin to the true actions of a shark and
#    would make it a better predator instead of potentially just spinning in circles to try and catch targets behind the shark.


# 2. Adding new packages into the enviroment.
#    Instead of doing pip install <package>, instead use 
#    uv add <package>, as this updates pyproject.toml and
#    uv.lock and installs into .venv all in one step.
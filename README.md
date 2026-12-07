# Mods to download - the list

The mods the [Civilization 5 Vox Populi Launcher](https://github.com/Alpakinator/civ5vp-installer)
offers under **Mods to download**. Every launcher reads [`mods-catalogue.txt`](mods-catalogue.txt)
from here at start and every half hour, so a mod added here reaches every player without a new
launcher.

## Changing the list

1. Edit `mods-catalogue.txt` - on GitHub, the pencil button is enough. Its first lines say what
   each line of a mod means, and what a mod's download must be.
2. **Raise `revision`** by one. A launcher keeps the list it has until the revision is higher.
3. Commit, or open a pull request. **Check the list** runs on every change: it reads the list
   with the launcher's own code and says, mod by mod, what a launcher would get wrong. A red ✗
   beside the commit means something is; its details say what.

A mod is one block:

```
[elephant-circus]
name = Elephant Sound When Circus Built
tags = Fun, New Feature
keywords = elephant, circus, sound
by = Vern
id = 9c03c26b-fbfa-4acd-8588-159efdb858c6
download = https://github.com/Alpakinator/Elephant-Sound-When-Circus-Built
```

- `[key]` is the launcher's own name for the mod: never change it once players have the mod.
- `id` is the mod's ID from its `.modinfo`. Every download is checked against it, so a link that
  starts serving something else is refused.
- The first of `tags` is the heading: UI, Visual, Custom Civ, Extension, New Feature, Map or Fun.
- A mod kept anywhere but GitHub - Dropbox - needs `changes = ` with its CivFanatics thread, which
  the launcher opens as "What is new" beside an update. A GitHub mod's releases are used instead.

Leave `format = 1` as it is: launchers already out read format 1 only.

## Launchers before 1.2

Those read the copy on the launcher repository's `catalogue` branch. A job there copies this
file every hour, so they get the same mods.

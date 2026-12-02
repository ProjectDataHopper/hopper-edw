<!--
Copyright 2026 i-Bridge bv

Licensed under the Apache License, Version 2.0 (the "License");
you may not use this file except in compliance with the License.
You may obtain a copy of the License at

     http://www.apache.org/licenses/LICENSE-2.0

Unless required by applicable law or agreed to in writing, software
distributed under the License is distributed on an "AS IS" BASIS,
WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
See the License for the specific language governing permissions and
limitations under the License.
-->

# Privacy and a working DTAP street — As-Is

Deck 1 of 2: the as-is situation and problem statement for privacy-safe non-production data in an Enterprise Data Warehouse. It describes a DTAP street (Development, Test, Acceptance, Production) where copies of production into non-production have stopped, and what that does to the EDW. Deck 2 will brainstorm methodology and software. This deck states the problems only.

Related issue: [Conditional data masking (#250)](https://github.com/ProjectDataHopper/hopper-edw/issues/250).

## Open the deck

Open [as-is.html](as-is.html) in a browser. The same content is in [as-is.md](as-is.md).

- Arrow keys move between slides
- `n` toggles speaker notes
- `f` toggles fullscreen

Slide previews (slides 5, 9, and 13):

![What changed: refreshes have stopped](previews/preview-05-what-changed.png)

![Problem 3: data tests lose their meaning](previews/preview-09-problem3.png)

![Work in progress: conditional data masking (#250)](previews/preview-13-wip-250.png)

## Regenerate

From this directory:

```bash
python3 src/build.py
```

`src/build.py` rewrites `as-is.html` and `as-is.md` in this directory.

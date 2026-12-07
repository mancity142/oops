📖 Project Context

Welcome to QuestForge - a level-based challenge where you'll build a real, resume-worthy turn-based RPG battle engine, one concept at a time. Every level adds a genuine brick to the same project. Nothing you build is thrown away. By the final level, all the bricks combine into one polished, playable game demonstrating 15+ OOP concepts and design patterns.

Language note: This challenge is written in Python, but every concept is explained first in plain English and pseudocode, so you can follow along and implement it in Java, C#, JavaScript, C++, Go, or any language you prefer. Just keep hitting the same milestones each level.

🎯 Learning Goal

Set up a project structure that can grow cleanly for 18 more levels without needing a rewrite.

🧠 The Idea (Theory)

A good project skeleton separates **domain logic** (characters, items, combat — the actual game rules) from **infrastructure** (saving files, command-line interface, tests). If you mix these together from day one, your code becomes tangled and hard to change later.

Pseudocode for the layout decision:

```

project_root/

domain/ # pure game logic — no file I/O, no printing, no frameworks

patterns/ # reusable design-pattern implementations used by domain

infra/ # persistence, CLI, adapters — talks to the outside world

tests/ # mirrors domain/ and infra/

main entry point file

```

This separation is a preview of ideas you'll meet later: the Dependency Inversion Principle (Level 8) and the Facade pattern (Level 12) both rely on domain code never knowing *how* it gets saved or displayed.

Portability note: this folder-separation idea applies in any language — Java/C# projects call this "layers" or "packages," Node.js projects do the same with folders like `domain/`, `services/`, `infra/`.

🧩 Where This Fits in QuestForge

This is the foundation everything else sits on. Every level from here forward adds files into this exact structure.


🔨 The Build (Hands-On, Python)

Create this structure:

```

questforge/

├── domain/

│ ├── __init__.py

│ └── character.py # empty Character stub for now

├── patterns/

│ └── __init__.py

├── infra/

│ └── __init__.py

├── tests/

│ └── __init__.py

├── play.py

└── README.md
---
tags: [skill-creator, difficile]
max_turns: 25
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

on a un job e2e très lourd (25 min) qu'on veut lancer seulement quand le front change :

```yaml
e2e:
  stage: test
  rules:
    - changes: [frontend/**/*]
  script: npm run e2e
```

sur les MR ça marche bien. mais il tourne à CHAQUE pipeline planifié de nuit (schedule sur main) et aussi quand quelqu'un clique 'Run pipeline', alors que personne n'a touché au front. pourquoi ? je pensais ajouter frontend/** dans le .gitignore ou mettre allow_failure pour pas bloquer

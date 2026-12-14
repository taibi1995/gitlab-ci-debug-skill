---
tags: [skill-creator, difficile]
max_turns: 25
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

notre projet `app-web` doit télécharger un paquet npm publié dans le registre du projet `libs/design-system` (même groupe, gitlab.com). dans le job on fait :

```
npm config set //gitlab.com/api/v4/projects/1234/packages/npm/:_authToken $CI_JOB_TOKEN
npm ci
```

et ça répond 403 puis 404 Not Found. un collègue dit de créer un personal access token avec le scope api et de le mettre dans une variable NPM_TOKEN, ou de passer 'Limit access to this project' sur 'All groups and projects' dans design-system. lequel est le mieux ?

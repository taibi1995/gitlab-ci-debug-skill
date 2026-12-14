---
tags: [skill-creator, difficile]
max_turns: 25
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

j'ai un job `detect` qui écrit `DEPLOY_TARGET=prod` dans un fichier deploy.env (artifacts:reports:dotenv), et le job `deploy` doit tourner seulement si DEPLOY_TARGET vaut prod :

```yaml
detect:
  stage: build
  script:
    - ./detect.sh   # écrit DEPLOY_TARGET=prod ou DEPLOY_TARGET=none dans deploy.env
    - cat deploy.env
  artifacts:
    reports:
      dotenv: deploy.env

deploy:
  stage: deploy
  needs: [detect]
  rules:
    - if: $DEPLOY_TARGET == "prod"
  script: ./deploy.sh
```

le log de detect affiche bien DEPLOY_TARGET=prod mais deploy n'apparaît JAMAIS dans le pipeline. j'ai essayé avec des quotes différentes, avec `=~ /prod/`, rien. gitlab.com. une idée ?

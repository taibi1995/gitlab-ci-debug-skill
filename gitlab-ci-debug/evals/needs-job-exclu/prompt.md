---
tags: [skill-creator, difficile]
max_turns: 25
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

depuis qu'on a ajouté des rules sur build-image, certains pushes font un pipeline rouge sans aucun job, juste une erreur en haut. voilà la partie concernée :

```yaml
build-image:
  stage: build
  rules:
    - changes: [Dockerfile, docker/**/*]
  script:
    - docker build -t $CI_REGISTRY_IMAGE:$CI_COMMIT_SHORT_SHA .
    - docker push $CI_REGISTRY_IMAGE:$CI_COMMIT_SHORT_SHA

deploy-review:
  stage: deploy
  needs: [build-image]
  script: ./deploy-review.sh $CI_REGISTRY_IMAGE:$CI_COMMIT_SHORT_SHA
```

ça arrive quand on ne touche pas au Dockerfile. bizarrement, sur une branche toute neuve ça marche toujours. c'est quoi le problème ?

# CI/CD practice

Каждый push в `main` запускает пайплайн: тесты, проверка безопасности, сборка Docker-образа, проверка контейнера, отправка образа в registry.

## 1. Создайте пустой репозиторий

Откройте https://github.com/new, имя `cicd-practice`, без README.

## 2. Сделайте push

В Терминале, в папке проекта (замените `YOUR_NAME` на свой логин GitHub):

```bash
git init -b main
git add .
git commit -m "Add CI pipeline"
git remote add origin https://github.com/YOUR_NAME/cicd-practice.git
git push -u origin main
```

Откройте вкладку **Actions** в репозитории: пайплайн уже идёт.

## 3. Сломайте его

В `app.py` замените `"ok"` на `"broken"`, затем:

```bash
git commit -am "Break the test"
git push
```

`test` станет красным, а `build` не запустится: плохой код дальше не проходит.

## 4. Почините

Верните `"ok"`, сделайте commit и push. Всё снова зелёное.

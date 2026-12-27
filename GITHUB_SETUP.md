# Как выложить EcoCity AI на GitHub

## 1. Репозиторий

1. Распакуйте предоставленный ZIP. Откройте папку `EcoCity_AI_GitHub_ready`, внутри которой находятся README.md, EcoCity_AI.ipynb, `data`, `results`, `book`, `scripts`, `.github` и `.gitignore`.
2. Проверьте комплект: личный выполненный блокнот с реальными фото и архив `EcoCity_AI_history_data.zip` **не добавляйте**. Они хранятся отдельно. При желании укажите своё имя в README.
3. На [github.com/new](https://github.com/new) создайте репозиторий, например `EcoCity-AI`. Не добавляйте автоматически README, .gitignore или лицензию — они оформляются отдельно; в комплекте уже есть README и .gitignore.
4. Вариант без терминала: установите [GitHub Desktop](https://desktop.github.com/), клонируйте свой пустой репозиторий, скопируйте **содержимое** распакованной папки (включая `.github` и `.gitignore`) в локальный клон. Проверьте список Changes, выполните Commit to main, затем Push origin. Можно также загрузить файлы через веб-интерфейс GitHub, но проверьте, что скрытые папки сохранились. Не загружайте один ZIP вместо структуры репозитория.

### Альтернатива через Git

Откройте терминал в распакованном каталоге, замените `ВАШ_ЛОГИН` на свой GitHub username:

```bash
git init -b main
git add .
git status
git commit -m "EcoCity AI: research prototype and results"
git remote add origin https://github.com/ВАШ_ЛОГИН/EcoCity-AI.git
git push -u origin main
```

Если репозиторий уже содержит файлы, сначала клонируйте его; не делайте force push. GitHub может запросить авторизацию.

## 2. Просмотр результатов

README отображается на главной странице репозитория. `EcoCity_AI.ipynb` — читаемый исходник; численные результаты находятся в `results/`. Для полного демонстрационного запуска скачайте notebook и архив синтетики, откройте Colab. Исторические результаты уже в отчёте; повторный инференс требует разрешённого отдельного архива.

## 3. Jupyter Book через GitHub Pages (не приложение)

1. В репозитории откройте **Settings → Pages**.
2. В Build and deployment → Source выберите **GitHub Actions**. Для бесплатного личного аккаунта обычно используют публичный репозиторий; доступ к Pages зависит от плана и настроек GitHub.
3. Вкладка **Actions → Deploy EcoCity AI report → Run workflow → main**. При дальнейших push в `main` отчёт пересобирается автоматически. Если workflow с первого коммита завершился ошибкой до включения Pages, запустите его ещё раз после настройки.
4. Когда сборка и deploy завершатся успешно, ссылка появится в Settings → Pages и в результате workflow. Адрес обычно `https://ВАШ_ЛОГИН.github.io/EcoCity-AI/` для проекта с таким именем. Это статический отчёт, нейронные сети не запускаются во время сборки.

Официальная инструкция: [GitHub Pages — источник публикации](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site). Для структуры книги используется [Jupyter Book v1](https://jupyterbook.org/v1/structure/toc.html).

### Локальная проверка (по желанию)

```bash
python scripts/check_project.py
python -m pip install -r requirements-book.txt
jupyter-book build book
```

Откройте `book/_build/html/index.html` (или `book/_build/html/00_intro.html`, если используется имя стартовой главы). Установка Jupyter Book и сборка требуют доступа к пакетам Python. В предоставленном комплекте техническая проверка выполнена; реальное развёртывание будет выполнено после загрузки на GitHub.
